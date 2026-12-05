# Active Directory Troubleshooting

Start with read-only checks. Record the affected machine, timestamp, exact error, and checks performed.

## Domain controller discovery

```powershell
Import-Module ActiveDirectory
Get-ADDomain
Get-ADDomainController -Discover
nltest /dsgetdc:company.local
```

## DNS

Domain clients should use DNS servers that can resolve the AD domain records. Check the adapter settings and internal DNS records:

```powershell
ipconfig /all
nslookup company.local
nslookup -type=SRV _ldap._tcp.dc._msdcs.company.local
ipconfig /flushdns
```

Do not replace the organization's domain DNS configuration with public DNS servers.

## Domain join

Before joining, verify DNS and domain controller discovery, time synchronization, network access, computer name uniqueness, authorized credentials, and the intended OU.

```powershell
nltest /dsgetdc:company.local
Test-ComputerSecureChannel -Verbose
```

Repairing a secure channel changes the computer trust relationship; use only with authorization and after confirming the target:

```powershell
Test-ComputerSecureChannel -Repair -Credential (Get-Credential)
```

## User account issues

```powershell
Get-ADUser -Identity "jsmith" -Properties Enabled,LockedOut,PasswordExpired,PasswordLastSet | Select-Object SamAccountName,Enabled,LockedOut,PasswordExpired,PasswordLastSet
```

Check group membership, account expiration, logon restrictions, and whether the issue is limited to one application or machine. Unlock or enable an account only when appropriate and authorized.

## Escalation

Include hostname, timestamp, network location, exact error, and steps already tried. Do not include passwords, recovery codes, or unnecessary personal data in tickets.