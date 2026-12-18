# Lab evidence

Screenshots below show actual lab observations; host and account names identify fictional lab resources. The CSV is a manually transcribed summary, not a raw event log.

## 1. Authorization denied

Before the test account was added to Remote Desktop Users, RDP reported that the account was not authorized for remote login (error 0x3, extended 0x9).

![Authorization denied](screenshots/01-authorization-denied.webp)

## 2. Authorized standard user

After granting Remote Desktop Users membership, the session opened as the intended lab test user. PowerShell returned `RDP-Tcp#0` and group inspection showed Remote Desktop Users (SID S-1-5-32-555), without the Administrators SID in the selected results.

![Successful test-user login](screenshots/02-authorized-domain-user.webp)

## 3. Firewall interruption and recovery

A temporary inbound block scoped to the lab source and TCP 3389 caused the connection test to fail. Removing that rule restored TCP connectivity.

![Firewall interruption](screenshots/03-firewall-block.webp)

| Check | Observed result |
|---|---|
| Initial TCP test | False |
| After enabling RDP | True |
| Temporary firewall block | False |
| After removing block | True |
| NLA registry setting | 1 |
| Security audit | Event 4624, logon type 10, matching test account |

The post-firewall test only verified port reachability. The successful login was verified earlier in the exercise.
