# Active Directory User Management

Use the Active Directory PowerShell module to manage user accounts. Replace example values with those approved for your domain and verify the target before making changes.

## Prerequisites

```powershell
Import-Module ActiveDirectory
Get-ADDomain
```

## Find and inspect a user

```powershell
Get-ADUser -Identity "jsmith"
Get-ADUser -Identity "jsmith" -Properties Department,Title,Enabled | Select-Object Name,SamAccountName,Department,Title,Enabled
```

Use a narrow filter where possible; `-Filter *` can return every user visible to your account.

```powershell
Get-ADUser -Filter "Department -eq 'IT'" -Properties Department
```

## Create a user

Enter an initial password securely. Confirm the OU and account details before running this example.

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

## Reset a password

```powershell
$newPassword = Read-Host "Enter the new password" -AsSecureString
Set-ADAccountPassword -Identity "jsmith" -Reset -NewPassword $newPassword
```

## Unlock, enable, or disable

```powershell
Unlock-ADAccount -Identity "jsmith"
Enable-ADAccount -Identity "jsmith"
Disable-ADAccount -Identity "jsmith"
```

## Check account status

```powershell
Get-ADUser -Identity "jsmith" -Properties Enabled,LockedOut,PasswordExpired,PasswordLastSet | Select-Object SamAccountName,Enabled,LockedOut,PasswordExpired,PasswordLastSet
```

Use least privilege, follow change procedures, and never store real passwords or sensitive account data in source control.