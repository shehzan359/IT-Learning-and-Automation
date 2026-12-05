# Active Directory Group Management

This guide covers security groups and membership using the Active Directory PowerShell module. Confirm the group, scope, OU, and membership before making changes.

## Find a group

```powershell
Import-Module ActiveDirectory
Get-ADGroup -Identity "IT Support"
Get-ADGroup -Filter "Name -like '*Support*'" | Select-Object Name,GroupScope,GroupCategory,DistinguishedName
```

## Create a security group

Choose the scope and OU according to your organization's group design standards.

```powershell
New-ADGroup `
  -Name "IT Support" `
  -SamAccountName "IT Support" `
  -GroupScope Global `
  -GroupCategory Security `
  -Path "OU=Groups,DC=company,DC=local"
```

## Add or remove a member

```powershell
Add-ADGroupMember -Identity "IT Support" -Members "jsmith"
Remove-ADGroupMember -Identity "IT Support" -Members "jsmith" -Confirm
```

## Review membership

```powershell
Get-ADGroupMember -Identity "IT Support" | Select-Object Name,ObjectClass,SamAccountName
Get-ADGroupMember -Identity "IT Support" -Recursive | Select-Object Name,ObjectClass,SamAccountName
Get-ADPrincipalGroupMembership -Identity "jsmith" | Select-Object Name,GroupScope,GroupCategory
```

Grant access through groups where practical, document group purpose and ownership, and review membership regularly. Treat privileged group changes as sensitive.