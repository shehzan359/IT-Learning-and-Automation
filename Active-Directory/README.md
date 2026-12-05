# Active Directory Management Using PowerShell

PowerShell helps IT administrators manage Windows systems and automate routine tasks. With the Active Directory (AD) module, you can manage user and computer accounts, security groups, and common onboarding and offboarding steps.

> **Use care:** These examples change directory data. Confirm the target domain, account, and organizational unit (OU), and follow your organization's approval and change management process. Test in a lab first.

## Topic folders

- [DNS and Replication](DNS-and-Replication/README.md) — DNS resolution, domain controller discovery, and AD replication diagnostics.
- [Security and Auditing](Security-and-Auditing/README.md) — privileged access reviews, audit checks, Windows LAPS governance, and security baselines.
- [PowerShell Automation](PowerShell-Automation/README.md) — safe, scoped reports and automation patterns.

## 1. Prerequisites

Before running AD commands, you need:

- A Windows computer joined to the domain, or an administrative workstation with network access to a domain controller
- RSAT (Remote Server Administration Tools), including the Active Directory PowerShell module
- An account with the permissions required for the specific operation

Import the module and check the domain and current identity:

```powershell
Import-Module ActiveDirectory
Get-ADDomain
whoami
```

## 2. User Management

### Find a user

```powershell
Get-ADUser -Identity jsmith
```

### Get detailed user information

Use only the properties you need where possible. `-Properties *` can return a large amount of data.

```powershell
Get-ADUser -Identity jsmith -Properties Department,Title,Enabled
```

### Search for users

`-Filter *` returns every user visible to your account. Narrow the search when possible.

```powershell
Get-ADUser -Filter "Department -eq 'IT'" -Properties Department
```

### Create a user

Replace the example values with the correct account details and OU. Set an initial password securely, then enable the account.

```powershell
$initialPassword = Read-Host "Enter the initial password" -AsSecureString

New-ADUser `
  -Name "John Smith" `
  -GivenName "John" `
  -Surname "Smith" `
  -SamAccountName "jsmith" `
  -UserPrincipalName "jsmith@company.local" `
  -Path "OU=Users,DC=company,DC=local" `
  -AccountPassword $initialPassword

Enable-ADAccount -Identity "jsmith"
```

### Enable or disable a user

```powershell
Enable-ADAccount -Identity "jsmith"
Disable-ADAccount -Identity "jsmith"
```

### Reset a user's password

The secure prompt avoids putting a password directly in the command or shell history.

```powershell
$newPassword = Read-Host "Enter the new password" -AsSecureString
Set-ADAccountPassword -Identity "jsmith" -Reset -NewPassword $newPassword
```

### Unlock a user account

```powershell
Unlock-ADAccount -Identity "jsmith"
```

## 3. Group Management

### Find a group

```powershell
Get-ADGroup -Identity "IT Support"
```

### Create a security group

Confirm the target OU and group scope with your directory administrator.

```powershell
New-ADGroup `
  -Name "IT Support" `
  -GroupScope Global `
  -GroupCategory Security `
  -Path "OU=Groups,DC=company,DC=local"
```

### Add or remove a user from a group

```powershell
Add-ADGroupMember -Identity "IT Support" -Members "jsmith"
Remove-ADGroupMember -Identity "IT Support" -Members "jsmith" -Confirm
```

### Check a user's group membership

```powershell
Get-ADPrincipalGroupMembership -Identity "jsmith" |
  Select-Object Name,GroupScope,GroupCategory
```

## 4. Computer Management

For the Windows Computer Management console, computer-account lifecycle, and endpoint troubleshooting steps, see the detailed [Computer Management guide](Computer-Management.md).

### Find a computer

```powershell
Get-ADComputer -Identity "PC-001"
```

### Search for computers

```powershell
Get-ADComputer -Filter *
```

### Find disabled computers

```powershell
Get-ADComputer -Filter 'Enabled -eq $false' |
  Select-Object Name,Enabled,DistinguishedName
```

## 5. Onboarding and Offboarding

### Basic onboarding workflow

1. Confirm the user's identity, account name, and destination OU.
2. Create the account with the required attributes.
3. Set an initial password using an approved secure process.
4. Enable the account and add only the approved security group memberships.
5. Verify the account details and required access.

### Basic offboarding workflow

1. Disable the user account.
2. Remove or review access through the appropriate group and application processes.
3. Review delegated permissions, sessions, and assigned devices as required by policy.
4. Follow company policy for mailbox, data, and device handling.
5. Document the completed actions.

Example:

```powershell
Disable-ADAccount -Identity "jsmith"
```

## 6. Troubleshooting Commands

### Check domain information and domain controllers

```powershell
Get-ADDomain
Get-ADDomainController -Filter *
```

### Check account status

```powershell
Get-ADUser -Identity "jsmith" -Properties Enabled,LockedOut,PasswordExpired |
  Select-Object SamAccountName,Enabled,LockedOut,PasswordExpired
```

### Check password information

```powershell
Get-ADUser -Identity "jsmith" -Properties PasswordLastSet,PasswordExpired |
  Select-Object SamAccountName,PasswordLastSet,PasswordExpired
```

### Check DNS configuration and domain controller discovery

```powershell
ipconfig /all
nltest /dsgetdc:company.local
```

## 7. Export Users to CSV

Choose a suitable output path and ensure the exported data is stored according to your organization's data handling rules.

```powershell
Get-ADUser -Filter * -Properties Department |
  Select-Object Name,SamAccountName,Department |
  Export-Csv -Path "C:\Temp\ADUsers.csv" -NoTypeInformation
```

## 8. Important Notes

- Use the least privilege required for each task.
- Verify the username, domain, and OU before making changes.
- Be especially careful with bulk operations; review the target list before applying changes.
- Never store real passwords or sensitive company data in source control.
- Follow your organization's security, privacy, and change management policies.

## 9. Learning Resources

- [ActiveDirectory PowerShell module reference](https://learn.microsoft.com/powershell/module/activedirectory/)
- [Get-ADUser](https://learn.microsoft.com/powershell/module/activedirectory/get-aduser)
- [New-ADUser](https://learn.microsoft.com/powershell/module/activedirectory/new-aduser)
- [Active Directory Domain Services overview](https://learn.microsoft.com/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview)

## Topic Guides

- [User Management](AD-User-Management.md) — user creation, password resets, account unlocks, and status checks
- [Group Management](AD-Group-Management.md) — security groups and membership
- [Group Policy Guide](AD-GPO-Guide.md) — practical GPO creation, scoping, and verification
- [Troubleshooting](AD-Troubleshooting.md) — DNS, domain join, and account issues
- [Lab Setup](AD-Lab-Setup.md) — Windows Server and client VM lab setup
