# Active Directory PowerShell Automation

A safe starting point for maintainable Active Directory reports and support scripts. Begin with read-only queries. Keep scripts scoped, review their output, and use change control for anything that writes to AD.

## Prerequisites

- Use an approved Windows admin workstation with RSAT and the Active Directory module.
- Confirm the target domain and current user before querying.
- Use least privilege. Don't embed passwords, tokens, or recovery keys.
- Store exports only in approved locations; directory reports can contain personal or confidential data.

```powershell
Import-Module ActiveDirectory
Get-ADDomain | Select-Object DNSRoot,DistinguishedName
whoami
```

## Pattern 1: Build a narrow, read-only report

Prefer a specific OU and a small set of properties over `-Filter *` and `-Properties *`.

```powershell
$searchBase = "OU=Workstations,DC=example,DC=com"
Get-ADComputer -Filter 'Enabled -eq $true' -SearchBase $searchBase -Properties OperatingSystem,OperatingSystemVersion | Select-Object Name,DNSHostName,OperatingSystem,OperatingSystemVersion
```

**Use case:** Create an inventory review scoped to one approved workstation OU.

## Pattern 2: Export reviewed results

```powershell
$reportPath = Join-Path $env:TEMP "AD-Computer-Report.csv"
Get-ADComputer -Filter 'Enabled -eq $true' -SearchBase "OU=Workstations,DC=example,DC=com" -Properties OperatingSystem | Select-Object Name,OperatingSystem,DistinguishedName | Export-Csv -Path $reportPath -NoTypeInformation -Encoding utf8
```

**Example result:** A CSV is written to the current user's temporary folder with columns for computer name, OS, and OU path.

**Use case:** Share a small, approved inventory extract with the relevant IT team. Verify columns and destination first; don't upload directory exports to public repositories or personal cloud storage.

## Pattern 3: Preview a supported change

Use `-WhatIf` for cmdlets that support it, then review the exact target list:

```powershell
Disable-ADAccount -Identity "PC-001" -WhatIf
```

**Example result**
```text
What if: Performing the operation "Disable" on target "PC-001".
```

**Use case:** Preview an approved single-account change. `-WhatIf` doesn't replace approvals, testing, or a rollback plan.

## Add error handling

For approved changes, stop on unexpected errors and log only what's needed:

```powershell
$ErrorActionPreference = "Stop"
try {
    Get-ADComputer -Identity "PC-001" -ErrorAction Stop | Select-Object Name,Enabled,DistinguishedName
}
catch {
    Write-Error "Computer lookup failed. Check the name, domain connectivity, and permissions."
}
```

Avoid logging credentials, full objects, or unnecessary personal data. Keep error records in an approved location with access controls.

## Script review checklist

- Use clear names, comments for assumptions, and parameters instead of hard-coded environment-specific values.
- Narrow search bases and filters; review result counts before bulk actions.
- Separate discovery/reporting from changes. Make changes opt-in and support `-WhatIf`/`-Confirm` when practical.
- Prompt securely for credentials only when needed; never put secrets in source code, command-line arguments, or transcripts.
- Test in a lab or pilot OU, obtain approval, log changes, and document rollback.
- Review CSV columns and retention before export.
- Never use `Invoke-Expression` on unvalidated input.

## Microsoft references

- [Active Directory PowerShell module](https://learn.microsoft.com/powershell/module/activedirectory/)
- [Get-ADComputer](https://learn.microsoft.com/powershell/module/activedirectory/get-adcomputer)
- [Active Directory replication troubleshooting](https://learn.microsoft.com/windows-server/identity/ad-ds/manage/troubleshoot/troubleshooting-active-directory-replication-problems)
