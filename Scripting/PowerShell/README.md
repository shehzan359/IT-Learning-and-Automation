# PowerShell

Practical PowerShell notes and scripts for Windows administration and IT support.

## Guides

- [PowerShell fundamentals, cmdlets, and pipelines](01-fundamentals-cmdlets-and-pipelines.md) — command discovery, objects, and pipeline practice.
- [Windows system and service checks](02-windows-system-and-service-checks.md) — read-only system, disk, process, and service reports.
- [Microsoft 365 and Active Directory examples](03-microsoft-365-and-active-directory-examples.md) — scoped, read-only administrative queries and lab guidance.
- [Reusable scripts with documented inputs and outputs](04-reusable-scripts-inputs-and-outputs.md) — parameters, validation, structured output, and error handling.

## Command reference

| Command | Function |
|---|---|
| Get-Command *Service* | Find commands whose names contain Service. |
| Get-Help Get-Process -Examples | Show examples for a cmdlet. |
| Get-Process | List running processes. |
| Get-Service | List Windows services and their status. |
| Get-CimInstance Win32_OperatingSystem | Read operating-system information. |
| Get-ChildItem -Path . | List files and folders in the current location. |
| Test-Path .\config.json | Check whether a path exists. |
| Get-Service | Where-Object Status -eq 'Running' | Filter pipeline objects to running services. |
| Import-Module ActiveDirectory | Load the AD cmdlets when RSAT is installed and authorized. |
| Get-ADUser -Identity 'jsmith' | Read one AD user when authorized and connected to the domain. |

## Script checklist

Test in a lab first, use the least permissions required, validate inputs, handle errors, and avoid storing credentials in scripts or logs. Document prerequisites and provide a safe example invocation.
