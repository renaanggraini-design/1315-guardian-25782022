# Incident Report — Guardian-022

## Incident #1 - detected 2026-12-16 14:28:30

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-02 | syslog | missing |
| R1 | GS-03 | Loopback22 | wrong ip |
| CORE | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S1 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S2 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S3 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S4 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S5 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |

### Remediation attempt 1/3 (2026-12-16 14:28:30)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,CORE,S1,S2,S3,S4,S5` -> exit 0

```
PLAY RECAP *********************************************************************
CORE                       : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1                         : ok=7    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-16 14:30:12)
Time to recover: 102 s after 1 attempt(s).

## Incident #1 - detected 2026-12-16 16:41:19

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-03 | Loopback22 | wrong ip |
| CORE | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S1 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S2 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S3 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S4 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S5 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |

### Remediation attempt 1/3 (2026-12-16 16:41:19)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,CORE,S1,S2,S3,S4,S5` -> exit 0

```
PLAY RECAP *********************************************************************
CORE                       : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-16 16:43:45)
Time to recover: 146 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 04:42:06

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-03 | Loopback22 | wrong ip |
| CORE | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S1 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S2 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S3 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S4 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S5 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |

### Remediation attempt 1/3 (2026-12-17 04:42:06)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,CORE,S1,S2,S3,S4,S5` -> exit 0

```
PLAY RECAP *********************************************************************
CORE                       : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1                         : ok=7    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 04:44:08)
Time to recover: 122 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 04:51:45

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-03 | Loopback22 | wrong ip |
| CORE | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S1 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S2 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S3 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S4 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |
| S5 | GS-04 | VLAN 522 | renamed to DRIFT_TEST |

### Remediation attempt 1/3 (2026-12-17 04:51:45)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,CORE,S1,S2,S3,S4,S5` -> exit 0

```
PLAY RECAP *********************************************************************
CORE                       : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1                         : ok=7    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 04:53:38)
Time to recover: 112 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 05:21:28

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-02 | syslog | missing |
| S1 | GS-04 | VLAN 522 | missing |
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 05:21:28)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,S1,S4` -> exit 0

```
PLAY RECAP *********************************************************************
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 05:22:31)
Time to recover: 64 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 05:43:05

| Device | Code | Item | Actual |
|---|---|---|---|
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 05:43:05)
`ansible-playbook -i inventory.yaml x.yaml --limit S4` -> exit 1

```
ERROR! the playbook: x.yaml could not be found
```

### Remediation attempt 2/3 (2026-12-17 05:43:29)
`ansible-playbook -i inventory.yaml x.yaml --limit S4` -> exit 1

```
ERROR! the playbook: x.yaml could not be found
```

### Remediation attempt 3/3 (2026-12-17 05:43:55)
`ansible-playbook -i inventory.yaml x.yaml --limit S4` -> exit 1

```
ERROR! the playbook: x.yaml could not be found
```

### Escalation (2026-12-17 05:44:19)
Still drifting after 3 remediation attempts.

## Incident #1 - detected 2026-12-17 05:51:50

| Device | Code | Item | Actual |
|---|---|---|---|
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 05:51:50)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit S4` -> exit 0

```
PLAY RECAP *********************************************************************
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 05:52:24)
Time to recover: 34 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 06:13:07

| Device | Code | Item | Actual |
|---|---|---|---|
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 06:13:07)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit S4` -> exit 0

```
PLAY RECAP *********************************************************************
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 06:13:37)
Time to recover: 30 s after 1 attempt(s).

## Incident #2 - detected 2026-12-17 06:14:00

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-01 | hostname | ROGUE-022 |
| S1 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 06:14:00)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,S1` -> exit 0

```
PLAY RECAP *********************************************************************
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

## Incident #1 - detected 2026-12-17 06:27:52

| Device | Code | Item | Actual |
|---|---|---|---|
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 06:27:52)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit S4` -> exit 0

```
PLAY RECAP *********************************************************************
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

## Incident #1 - detected 2026-12-17 06:31:47

| Device | Code | Item | Actual |
|---|---|---|---|
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 06:31:47)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit S4` -> exit 0

```
PLAY RECAP *********************************************************************
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 06:32:16)
Time to recover: 29 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 06:39:58

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-02 | syslog | missing |
| S1 | GS-04 | VLAN 522 | missing |
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 06:39:58)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,S1,S4` -> exit 0

```
PLAY RECAP *********************************************************************
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 06:40:43)
Time to recover: 45 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 07:00:51

| Device | Code | Item | Actual |
|---|---|---|---|
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 07:00:51)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit S4` -> exit 0

```
PLAY RECAP *********************************************************************
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 07:01:20)
Time to recover: 29 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 07:25:23

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-01 | hostname | ROGUE-022 |
| CORE | GS-01 | hostname | ROGUE-022 |
| S1 | GS-01 | hostname | ROGUE-022 |
| S2 | GS-01 | hostname | ROGUE-022 |
| S3 | GS-01 | hostname | ROGUE-022 |
| S4 | GS-01 | hostname | ROGUE-022 |
| S5 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 07:25:23)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,CORE,S1,S2,S3,S4,S5` -> exit 0

```
PLAY RECAP *********************************************************************
CORE                       : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 07:26:50)
Time to recover: 87 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 07:50:51

| Device | Code | Item | Actual |
|---|---|---|---|
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 07:50:51)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit S4` -> exit 0

```
PLAY RECAP *********************************************************************
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 07:51:24)
Time to recover: 33 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 10:05:24

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-01 | hostname | ROGUE-022 |
| S1 | GS-01 | hostname | ROGUE-022 |
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 10:05:24)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,S1,S4` -> exit 0

```
PLAY RECAP *********************************************************************
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 10:06:11)
Time to recover: 47 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 10:25:11

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-01 | hostname | ROGUE-022 |
| S1 | GS-01 | hostname | ROGUE-022 |
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 10:25:11)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,S1,S4` -> exit 0

```
PLAY RECAP *********************************************************************
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 10:25:59)
Time to recover: 48 s after 1 attempt(s).

## Incident #1 - detected 2026-12-17 11:18:42

| Device | Code | Item | Actual |
|---|---|---|---|
| CORE | GS-02 | syslog | missing |
| CORE | GS-04 | VLAN 522 | missing |

### Remediation attempt 1/3 (2026-12-17 11:18:42)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit CORE` -> exit 0

```
PLAY RECAP *********************************************************************
CORE                       : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Remediation attempt 2/3 (2026-12-17 11:19:24)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,S1,S2,S3,S4,S5` -> exit 0

```
PLAY RECAP *********************************************************************
R1                         : ok=7    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2                         : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3                         : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5                         : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

## Incident #1 - detected 2026-12-17 11:50:31

| Device | Code | Item | Actual |
|---|---|---|---|
| R1 | GS-01 | hostname | ROGUE-022 |
| S1 | GS-01 | hostname | ROGUE-022 |
| S4 | GS-01 | hostname | ROGUE-022 |

### Remediation attempt 1/3 (2026-12-17 11:50:31)
`ansible-playbook -i inventory.yaml deploy_golden.yaml --limit R1,S1,S4` -> exit 0

```
PLAY RECAP *********************************************************************
R1                         : ok=7    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4                         : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
```

### Verified recovered (2026-12-17 11:51:54)
Time to recover: 83 s after 1 attempt(s).

