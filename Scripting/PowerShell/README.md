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
| $PSVersionTable | Show the PowerShell version and runtime details. |
| Get-Command *Service* | Find commands whose names contain Service. |
| Get-Help Get-Process -Examples | Show examples for a cmdlet. |
| Get-Verb | List approved PowerShell verb names. |
| Get-Location | Print the current PowerShell location. |
| Set-Location C:\Logs | Change the current location. |
| Get-ChildItem -Force | List files, including hidden items. |
| New-Item -ItemType Directory -Path .\Reports | Create a directory. |
| Test-Path .\config.json | Check whether a path exists. |
| Resolve-Path .\config.json | Show the full path for an existing item. |
| Get-Content .\app.log | Read a text file. |
| Select-String -Path .\app.log -Pattern ERROR | Find matching lines in a file. |
| Copy-Item .\source.txt .\backup.txt | Copy a file. |
| Move-Item .\old.txt .\new.txt | Move or rename a file. |
| Get-FileHash .\package.zip | Calculate a file hash. |
| Get-Process | List running processes. |
| Get-Service | List services and their current status. |
| Where-Object Status -eq 'Running' | Filter pipeline input to running services. |
| Get-CimInstance Win32_OperatingSystem | Read operating-system information. |
| Get-ComputerInfo | Read Windows system information. |
| Get-Volume | List volumes and available space. |
| Get-NetIPAddress | Show configured IP addresses. |
| Test-Connection -ComputerName example.com -Count 2 | Send two connectivity checks to an approved host. |
| Resolve-DnsName example.com | Query DNS records for a hostname. |
| Get-WinEvent -LogName System -MaxEvents 20 | Read recent system event log entries. |
| Get-ExecutionPolicy -List | Show execution policy settings by scope. |
| Get-Module -ListAvailable | List installed PowerShell modules. |
| Import-Module ActiveDirectory | Load AD cmdlets when RSAT is installed and access is authorized. |
| Get-ADUser -Identity jsmith | Read one AD user when authorized and connected to the domain. |
| Get-MgContext | Show the current Microsoft Graph connection context. |
| Disconnect-MgGraph | End the current Microsoft Graph session. |

## Script checklist

Test in a lab first, use the least permissions required, validate inputs, handle errors, and avoid storing credentials in scripts or logs. Document prerequisites and provide a safe example invocation.
