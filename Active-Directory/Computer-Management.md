# Active Directory Computer Management

This guide covers Windows computer objects in Active Directory (AD), endpoint checks, and the Windows Computer Management console.

> **Know the difference:** A computer object is the device's identity in AD. The Windows Computer Management console (`compmgmt.msc`) manages local or remote Windows components such as Event Viewer, Device Manager, Services, and Disk Management. Use AD Users and Computers (`dsa.msc`) or approved PowerShell tools for the AD computer account.

## Prerequisites and safe handling

- Use an approved admin workstation with RSAT and the Active Directory PowerShell module.
- Confirm the domain, computer name, domain controller, and OU before making changes.
- Start with read-only checks. Use least privilege and follow change approval requirements.
- Never save passwords, recovery keys, or sensitive production details in command history, screenshots, or source control.

Import the module and check the domain:

```powershell
Import-Module ActiveDirectory
Get-ADDomain | Select-Object DNSRoot,DistinguishedName
```

Example:
```text
DNSRoot     DistinguishedName
--------    -----------------
example.com DC=example,DC=com
```

## Find and inspect computer accounts

### Look up a computer

```powershell
Get-ADComputer -Identity "PC-001" -Properties Enabled,DNSHostName,OperatingSystem,OperatingSystemVersion,LastLogonDate |
  Select-Object Name,Enabled,DNSHostName,OperatingSystem,OperatingSystemVersion,LastLogonDate,DistinguishedName
```

Example:
```text
Name        : PC-001
Enabled     : True
DNSHostName : PC-001.example.com
OperatingSystem : Windows 11 Enterprise
DistinguishedName : CN=PC-001,OU=Workstations,DC=example,DC=com
```

**Use case:** Confirm the account exists, is enabled, and is in the expected OU. `LastLogonDate` is based on replicated data and can be delayed; it is not a real-time check-in timestamp.

### Search a specific OU

```powershell
Get-ADComputer -Filter 'Name -like "PC-*"' -SearchBase "OU=Workstations,DC=example,DC=com" |
  Select-Object Name,Enabled,DistinguishedName
```

**Use case:** Find workstations in a known OU without returning every computer in the domain.

### Review disabled computer accounts

```powershell
Get-ADComputer -Filter 'Enabled -eq $false' -SearchBase "OU=Workstations,DC=example,DC=com" |
  Select-Object Name,Enabled,DistinguishedName
```

**Use case:** Validate disabled devices against asset records and owner information before cleanup. Don't bulk-enable or delete accounts just because a logon timestamp is old.

## Troubleshoot domain join or trust issues

### Check domain controller discovery

```powershell
nltest /dsgetdc:example.com
```

Example:
```text
DC: \\DC01.example.com
Address: \\192.0.2.10
The command completed successfully
```

**Use case:** Check whether the client can discover a domain controller. Replace the example domain with your approved AD DNS domain.

### Check DNS and domain controller records

```powershell
ipconfig /all
Resolve-DnsName -Type SRV _ldap._tcp.dc._msdcs.example.com
```

Example:
```text
NameTarget : dc01.example.com
Port       : 389
```

**Use case:** Confirm the client uses organization DNS and that AD service records resolve. Incorrect DNS is a common cause of domain join and logon failures.

### Test the computer secure channel

Run on the domain-joined client:

```powershell
Test-ComputerSecureChannel -Verbose
```

Example:
```text
VERBOSE: Performing the operation on target "PC-001".
True
```

**Use case:** Check whether the domain trust is healthy. A `False` result is a diagnostic clue; check DNS, network access, time, and the matching AD computer account before repair.

### Review domain join logs

```powershell
Get-Content "$env:windir\Debug\NetSetup.log" -Tail 50
```

**Use case:** Review recent domain join activity and error details. Redact usernames, internal hostnames, IP addresses, and other sensitive data before sharing.

### Review effective computer policy

```powershell
gpresult /scope computer /r
```

Example:
```text
COMPUTER SETTINGS
Applied Group Policy Objects
-----------------------------
Workstation Baseline
```

**Use case:** Check which computer-scope GPOs were applied. If a policy is missing, review OU placement, security filtering, replication, and client connectivity.

## Windows Computer Management console

Open the console with:

```text
compmgmt.msc
```

To inspect another computer, choose **Action > Connect to another computer** and enter its approved hostname. Remote access requires appropriate permissions, firewall rules, and management services.

| Console area | Useful for | First checks |
|---|---|---|
| Event Viewer | App and system errors | Review the relevant log around the reported time; correlate event IDs and providers. |
| Device Manager | Missing or failing hardware | Record warning icons and device status before changing drivers. |
| Services | Services that fail to start | Check state and dependencies; confirm policy before changing settings. |
| Disk Management | Missing/offline disks and volumes | Confirm the correct disk and status. **Do not initialize, format, or delete a volume** during initial troubleshooting. |
| Task Scheduler | Scheduled tasks that fail | Review task history, last run result, and triggers. |
| Shared Folders | SMB sessions and open files | Check remote reachability and expected share access. |
| Local Users and Groups | Local accounts/groups on supported editions | Confirm whether the issue is local or domain-based; don't grant local admin without approval. |

The console can be opened with `compmgmt.msc /computer=PC-001` in some environments. If this is blocked, use the console's **Action > Connect to another computer** option.

## Manage the AD computer object carefully

These commands change directory data. Verify the target identity and obtain approval. `-WhatIf` previews supported changes.

### Preview an OU move

```powershell
Move-ADObject -Identity "CN=PC-001,OU=Workstations,DC=example,DC=com" -TargetPath "OU=Quarantine,DC=example,DC=com" -WhatIf
```

**Use case:** Preview an OU move. Moving an object can change its applied policies and delegated permissions.

### Preview disabling an account

```powershell
Disable-ADAccount -Identity "PC-001" -WhatIf
```

**Use case:** Preview disabling a confirmed lost, retired, or compromised device according to policy. Disabling can interrupt access; coordinate with the owner and security/IT teams.

### Reset an account

In AD Users and Computers (`dsa.msc`), locate the correct computer, verify its name and OU, then use **Reset Account** only when rejoining the device or after confirming a broken trust. A reset can disrupt an active domain relationship; coordinate client-side repair with the endpoint owner.

### Preview removing a retired computer

```powershell
Remove-ADComputer -Identity "PC-001" -WhatIf
```

**Use case:** Preview removal only after asset records confirm retirement and the owner approves cleanup. Don't delete an account based only on an old replicated logon timestamp.

## Quick troubleshooting checklist

1. Confirm hostname, user, domain, network location, and exact error.
2. Check corporate network/VPN access and AD DNS resolution.
3. Verify the computer object exists, is enabled, and is in the correct OU.
4. Check DC discovery, secure channel, and relevant client logs.
5. Review effective computer policy and event logs.
6. Make changes only after confirming the target and approval; document the result.

## Microsoft references

- [Active Directory PowerShell module](https://learn.microsoft.com/powershell/module/activedirectory/)
- [Get-ADComputer](https://learn.microsoft.com/powershell/module/activedirectory/get-adcomputer)
- [Join a computer to a domain](https://learn.microsoft.com/windows-server/identity/ad-ds/manage/join-computer-to-domain)
- [Active Directory domain join troubleshooting](https://learn.microsoft.com/troubleshoot/windows-server/identity/active-directory-domain-join-troubleshooting-guidance)
- [Troubleshoot Disk Management](https://learn.microsoft.com/troubleshoot/windows-server/backup-and-storage/troubleshoot-disk-management)
