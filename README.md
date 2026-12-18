# Remote Desktop Support & Troubleshooting Lab

A hands-on Windows domain help desk lab covering RDP connectivity, access control, firewall troubleshooting, audit logging and offline Python diagnostics.

## Environment

- Windows Server domain controller (DC01) and domain-joined Windows 11 workstation (WIN11-01)
- VirtualBox isolated lab network; fictional domain `corp.lab`
- PowerShell, Remote Desktop Connection, Windows Defender Firewall and Security event logs
- Python 3 (standard library only) on the host computer

## Architecture

```mermaid
flowchart LR
    DC["DC01 / support workstation"] -->|TCP 3389 / RDP| WIN["WIN11-01 / domain client"]
    WIN --> LOG["Local Windows Security log"]
    WIN -. manually recorded outcomes .-> CSV["Sanitized CSV"]
    CSV --> PY["Python diagnostic analyzer"]
```

## Practical exercises

| Exercise | Observed outcome |
|---|---|
| RDP disabled | DNS resolved; port 3389 unreachable |
| Enable RDP | Port 3389 reachable |
| Standard account without RDP rights | Remote login denied |
| Grant only Remote Desktop Users membership | Remote session established; standard user confirmed |
| Temporarily block inbound TCP 3389 from DC01 | Connection test failed |
| Remove temporary block | TCP connectivity restored |
| Verify NLA and audit logs | NLA setting enabled; matching 4624 type 10 event recorded |

## Python diagnostic analyzer

```powershell
python scripts/analyze_rdp.py
python -m unittest discover -s tests
```

The analyzer classifies manually recorded lab observations from `data/rdp-tests.csv`. It runs offline and does not collect credentials, connect to the domain, or establish an RDP session.

## Documentation

- [Troubleshooting runbook](docs/runbook.md)
- [Evidence and outcomes](EVIDENCE.md)

## Limitations

This is a controlled training environment, not a production deployment. A reachable TCP port is not proof of successful RDP authentication; a failed port test alone cannot identify the exact root cause. Post-firewall recovery verified TCP reachability rather than a new login. No real customer data or credentials are included.
