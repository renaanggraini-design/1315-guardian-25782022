import csv

import os

import re

import subprocess

import time

from concurrent.futures import ThreadPoolExecutor

from datetime import datetime


import yaml

from netmiko import ConnectHandler



PLAYBOOK = "deploy_golden.yaml"

INVENTORY_FILE = "inventory.yaml"

POLICY_FILE = "desired_state.yaml"

CSV_HEADERS = [

    "timestamp", "cycle", "device", "code", "item",

    "expected", "actual", "status", "action"

]



def load_policy():

    with open(POLICY_FILE, "r") as f:

        return yaml.safe_load(f)



def load_devices():

    with open(INVENTORY_FILE, "r") as f:

        inv = yaml.safe_load(f)


    global_vars = inv.get("all", {}).get("vars", {})

    devices = []

    children = inv.get("all", {}).get("children", {})


    for group_name, group_data in children.items():

        role = "router" if group_name == "routers" else "switch"

        hosts = group_data.get("hosts", {}) or {}


        for name, hvars in hosts.items():

            hvars = hvars or {}

            merged = {**global_vars, **hvars}

            devices.append({

                "name": name,

                "role": role,

                "netmiko": {

                    "device_type": "cisco_ios",

                    "host": merged["ansible_host"],

                    "username": merged["ansible_user"],

                    "password": merged["ansible_password"],

                    "secret": merged.get("ansible_become_password", merged["ansible_password"]),

                    "timeout": 10,

                }

            })


    return devices



def check_hostname(conn, dev_name, policy):

    expected = f"{dev_name}-{policy['npm_xyz']}"

    prompt = conn.find_prompt().strip()

    actual = prompt.rstrip("#>").strip()

    status = "COMPLIANT" if actual == expected else "DRIFT"


    return {

        "code": "GS-01",

        "item": "hostname",

        "expected": expected,

        "actual": actual,

        "status": status,

    }



def check_syslog(conn, policy):

    expected = f"logging host {policy['syslog_server']}"

    out = conn.send_command("show running-config | include logging host")

    if expected in out:

        actual, status = "present", "COMPLIANT"

    else:

        actual, status = "missing", "DRIFT"


    return {

        "code": "GS-02",

        "item": "syslog",

        "expected": expected,

        "actual": actual,

        "status": status,

    }



def check_loopback(conn, policy):

    lb = policy["router_policy"]["loopback"]

    lb_name = lb["name"]

    expected = f"up + {lb['ip']} + {lb['description']}"


    int_out = conn.send_command(f"show interfaces {lb_name}")

    run_out = conn.send_command(f"show running-config interface {lb_name}")


    if "Invalid input" in int_out or not int_out.strip():

        actual, status = "missing", "DRIFT"

    elif "administratively down" in int_out.lower():

        actual, status = "shutdown", "DRIFT"

    elif f"ip address {lb['ip']}" not in run_out:

        actual, status = "wrong ip", "DRIFT"

    elif f"description {lb['description']}" not in run_out:

        m = re.search(r"description\s+(.+)", run_out)

        actual = f"description {m.group(1).strip()}" if m else "missing description"

        status = "DRIFT"

    else:

        actual, status = "OK", "COMPLIANT"


    return {

        "code": "GS-03",

        "item": lb_name,

        "expected": expected,

        "actual": actual,

        "status": status,

    }



def check_vlan(conn, policy):

    vlan = policy["switch_policy"]["critical_vlan"]

    vlan_id = str(vlan["id"])

    expected = vlan["name"]


    out = conn.send_command("show vlan brief")

    m = re.search(rf"^\s*{vlan_id}\s+(\S+)\s+", out, re.MULTILINE)


    if not m:

        actual, status = "missing", "DRIFT"

    else:

        found_name = m.group(1).strip()

        if found_name == expected:

            actual, status = found_name, "COMPLIANT"

        else:

            actual, status = f"renamed to {found_name}", "DRIFT"


    return {

        "code": "GS-04",

        "item": f"VLAN {vlan_id}",

        "expected": expected,

        "actual": actual,

        "status": status,

    }



def poll_device(dev, policy):

    try:

        with ConnectHandler(**dev["netmiko"]) as conn:

            if conn.find_prompt().endswith(">"):

                conn.enable()


            checks = [

                check_hostname(conn, dev["name"], policy),

                check_syslog(conn, policy),

            ]


            if dev["role"] == "router":

                checks.append(check_loopback(conn, policy))

            else:

                checks.append(check_vlan(conn, policy))


            return dev["name"], checks, None


    except Exception as e:

        return dev["name"], [], str(e)



def poll_all(devices, policy, max_workers=7):

    with ThreadPoolExecutor(max_workers=max_workers) as pool:

        futures = [pool.submit(poll_device, d, policy) for d in devices]

        return [f.result() for f in futures]



def ensure_csv(csv_file):

    if not os.path.exists(csv_file):

        with open(csv_file, "w", newline="") as f:

            csv.writer(f).writerow(CSV_HEADERS)



def ensure_report(report_file, xyz):

    if not os.path.exists(report_file):

        with open(report_file, "w") as f:

            f.write(f"# Incident Report — Guardian-{xyz}\n\n")



def append_report(report_file, text):

    with open(report_file, "a") as f:

        f.write(text)



def extract_play_recap(stdout_text):

    if "PLAY RECAP" in stdout_text:

        return ("PLAY RECAP" + stdout_text.split("PLAY RECAP")[-1]).strip()

    return stdout_text.strip()



def run_ansible(hosts, playbook=PLAYBOOK, inventory=INVENTORY_FILE, timeout=300):

    if not hosts:

        return 0, ""


    limit_str = ",".join(hosts)

    cmd = [

        "ansible-playbook",

        "-i", inventory,

        playbook,

        "--limit", limit_str,

    ]

    print(f"  [AUTO-HEAL] running: {' '.join(cmd)}")


    try:

        proc = subprocess.run(

            cmd,

            capture_output=True,

            text=True,

            timeout=timeout,

        )

        combined_out = "\n".join(filter(None, [proc.stdout, proc.stderr]))

        recap = extract_play_recap(combined_out)

        return proc.returncode, recap

    except subprocess.TimeoutExpired as e:

        return 124, f"TIMEOUT after {timeout}s: {e}"



def format_detection_table(drifted_entries):

    lines = [

        "| Device | Code | Item | Actual |",

        "|---|---|---|---|",

    ]

    for d in drifted_entries:

        lines.append(f"| {d['device']} | {d['code']} | {d['item']} | {d['actual']} |")

    return "\n".join(lines) + "\n"



def main():

    policy = load_policy()

    devices = load_devices()

    xyz = policy["npm_xyz"]

    interval = policy["guardian"]["poll_interval"]

    max_heals = policy["guardian"].get("max_heal_attempts", 3)


    csv_file = f"monitoring_log_{xyz}.csv"

    report_file = f"incident_report_{xyz}.md"

    ensure_csv(csv_file)

    ensure_report(report_file, xyz)


    dev_names = ", ".join(d["name"] for d in devices)

    print(f"[GUARDIAN-{xyz}] monitoring {dev_names} every {interval}s")


    cycle = 0

    incident = None  # dict saat insiden terbuka: id, start_dt, start_ts, attempts, escalated_logged, drifted_keys


    try:

        while True:

            cycle += 1

            now_dt = datetime.now()

            now_str = now_dt.strftime("%Y-%m-%d %H:%M:%S")

            print(f"\n[{now_str}] === cycle {cycle} ===")


            t0 = time.time()

            results = poll_all(devices, policy, max_workers=len(devices))

            elapsed = time.time() - t0


            cycle_records = []

            drifted_devices = []

            unreachable_devices = []


            for dev_name, checks, err in results:

                if err:

                    unreachable_devices.append(dev_name)

                    print(f"  [UNREACHABLE] {dev_name}: {err}")

                    cycle_records.append({

                        "timestamp": now_str,

                        "cycle": cycle,

                        "device": dev_name,

                        "code": "CONN",

                        "item": "ssh",

                        "expected": "reachable",

                        "actual": "unreachable",

                        "status": "UNREACHABLE",

                        "action": "NONE",

                    })

                    continue


                for chk in checks:

                    if chk["status"] == "COMPLIANT":

                        print(f"  [OK]    {dev_name:<5} {chk['code']} {chk['item']}")

                    else:

                        if dev_name not in drifted_devices:

                            drifted_devices.append(dev_name)

                        print(

                            f"  [DRIFT] {dev_name:<5} {chk['code']} {chk['item']}: "

                            f"expected {chk['expected']}, actual {chk['actual']}"

                        )


                    cycle_records.append({

                        "timestamp": now_str,

                        "cycle": cycle,

                        "device": dev_name,

                        "code": chk["code"],

                        "item": chk["item"],

                        "expected": chk["expected"],

                        "actual": chk["actual"],

                        "status": chk["status"],

                        "action": "NONE",

                    })


            print(f"polled {len(devices)} devices in {elapsed:.1f}s")


            drifted_entries = [r for r in cycle_records if r["status"] == "DRIFT"]

            healable_hosts = [h for h in drifted_devices if h not in unreachable_devices]


            if drifted_entries:

                if incident is None:

                    inc_id = getattr(main, "_inc_counter", 0) + 1

                    main._inc_counter = inc_id

                    incident = {

                        "id": inc_id,

                        "start_dt": now_dt,

                        "start_ts": now_str,

                        "attempts": 0,

                        "escalated_logged": False,

                        "drifted_keys": set(),

                    }

                    section = (

                        f"## Incident #{incident['id']} - detected {now_str}\n\n"

                        f"{format_detection_table(drifted_entries)}\n"

                    )

                    append_report(report_file, section)


                for r in drifted_entries:

                    incident["drifted_keys"].add((r["device"], r["code"], r["item"]))


                if incident["attempts"] < max_heals:

                    incident["attempts"] += 1

                    att = incident["attempts"]

                    rc, recap = run_ansible(healable_hosts, playbook=PLAYBOOK)

                    print(

                        f"  [AUTO-HEAL] attempt {att}/{max_heals}: {PLAYBOOK} "

                        f"--limit {','.join(healable_hosts)} -> exit {rc}"

                    )

                    append_report(

                        report_file,

                        f"### Remediation attempt {att}/{max_heals} ({now_str})\n"

                        f"`ansible-playbook -i {INVENTORY_FILE} {PLAYBOOK} --limit {','.join(healable_hosts)}` -> exit {rc}\n\n"

                        f"```\n{recap}\n```\n\n",

                    )

                    for r in drifted_entries:

                        r["action"] = "TRIGGER_ANSIBLE"

                else:

                    print("  [ESCALATE] auto-heal limit reached, waiting for a human")

                    if not incident["escalated_logged"]:

                        incident["escalated_logged"] = True

                        append_report(

                            report_file,

                            f"### Escalation ({now_str})\n"

                            f"Still drifting after {max_heals} remediation attempts.\n\n",

                        )

                    for r in drifted_entries:

                        r["action"] = "ESCALATE_HUMAN"


            elif incident is not None and not unreachable_devices:

                ttr = int(round((now_dt - incident["start_dt"]).total_seconds()))

                attempts_used = incident["attempts"]

                inc_id = incident["id"]

                prev_drifted = incident["drifted_keys"]


                print(f"  [RECOVERED] incident #{inc_id} closed, time to recover {ttr}s")

                append_report(

                    report_file,

                    f"### Verified recovered ({now_str})\n"

                    f"Time to recover: {ttr} s after {attempts_used} attempt(s).\n\n",

                )


                for r in cycle_records:

                    if (r["device"], r["code"], r["item"]) in prev_drifted:

                        r["action"] = "VERIFIED_RECOVERED"


                incident = None


            rows_to_write = [

                [

                    r["timestamp"], r["cycle"], r["device"], r["code"], r["item"],

                    r["expected"], r["actual"], r["status"], r["action"]

                ]

                for r in cycle_records

            ]

            with open(csv_file, "a", newline="") as f:

                csv.writer(f).writerows(rows_to_write)


            time.sleep(interval)


    except KeyboardInterrupt:

        print("\n[GUARDIAN] stopped by user.")



if __name__ == "__main__":

    main()
