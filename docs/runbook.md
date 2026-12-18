# RDP support runbook

## 1. Establish scope

Use an authorized, isolated Windows training environment. Confirm target hostname and ensure local console access before any network or RDP changes. Do not expose TCP 3389 to the internet.

## 2. Check reachability

From the support machine:

```powershell
Test-NetConnection WIN11-01.corp.lab -Port 3389
```

If the hostname resolves but TCP fails, inspect RDP enablement, listener/service state, routing and firewall rules. A failed ping alone does not establish the cause.

On the client, inspect Settings > System > Remote Desktop. The initial lab setting was disabled. Enable RDP only inside the authorized lab and retain Network Level Authentication.

## 3. Diagnose access denied

Test with an authorized lab standard account. If the TCP test passes but remote login is denied, verify credentials, group membership and applicable logon policies. From an elevated PowerShell console on the workstation (not the DC):

```powershell
Add-LocalGroupMember -Group "Remote Desktop Users" -Member "CORP\rdptest"
```

Connect from the support machine using the explicitly selected test account:

```powershell
mstsc /v:WIN11-01.corp.lab /prompt
```

Inside the remote session:

```powershell
whoami
$env:SESSIONNAME
whoami /groups | Select-String "S-1-5-32-544|S-1-5-32-555"
```

Do not grant Administrator membership merely to permit remote login.

## 4. Reproduce and resolve a firewall issue

From local elevated PowerShell on the client, create a temporary rule limited to the lab support IP (substitute the correct lab address):

```powershell
New-NetFirewallRule -DisplayName "LAB-RDP-Block" -Direction Inbound -Protocol TCP -LocalPort 3389 -RemoteAddress 192.168.10.10 -Action Block
```

Repeat the connectivity test from the support machine. To restore, remove only the temporary rule:

```powershell
Remove-NetFirewallRule -DisplayName "LAB-RDP-Block"
```

Repeat the test again. Do not disable the entire firewall.

## 5. Security and audit validation

On the client:

```powershell
(Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp').UserAuthentication
Get-WinEvent -LogName Security -FilterXPath "*[System[EventID=4624] and EventData[Data[@Name='LogonType']='10' and Data[@Name='TargetUserName']='rdptest']]" -MaxEvents 5 |
    Select-Object TimeCreated, Id
```

A registry value of 1 indicates the local NLA setting is enabled; event 4624 with logon type 10 records successful remote interactive logon. Review applicable policies if settings conflict.

## 6. End the lab

Sign out of test sessions. If the initial setting was disabled, disable Remote Desktop through Settings on the local console. Remove the test user from Remote Desktop Users and disable the dedicated test account on the DC if no longer needed. Confirm no temporary block rule is left behind.

## References

- [Microsoft: Windows Firewall command-line configuration](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/configure-with-command-line)
- [Microsoft: Security event 4624](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624)
