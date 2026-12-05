# Reusable PowerShell scripts with documented inputs and outputs

## Goals
Write a small, reusable PowerShell script that accepts parameters, validates input, returns structured output, and handles errors clearly.

## Example: report disk space
~~~powershell
[CmdletBinding()]
param(
    [Parameter()]
    [ValidateNotNullOrEmpty()]
    [string]$ComputerName = $env:COMPUTERNAME
)

try {
    $disks = Get-CimInstance -ClassName Win32_LogicalDisk -ComputerName $ComputerName -Filter 'DriveType=3' -ErrorAction Stop

    $disks | Select-Object DeviceID, @{Name='ComputerName';Expression={$ComputerName}}, @{Name='SizeGB';Expression={[math]::Round($_.Size / 1GB, 2)}}, @{Name='FreeGB';Expression={[math]::Round($_.FreeSpace / 1GB, 2)}}
}
catch {
    Write-Error "Could not query disk information for '$ComputerName': $($_.Exception.Message)"
    exit 1
}
~~~
Save as Get-DiskReport.ps1 and run with:
~~~powershell
.Get-DiskReport.ps1
.Get-DiskReport.ps1 -ComputerName 'LAB-PC-01'
~~~
Remote querying depends on permissions and system configuration. Test locally first.

## Documentation
Add comment-based help for reusable scripts:
~~~powershell
<#
.SYNOPSIS
Reports fixed-disk capacity for a computer.
.PARAMETER ComputerName
Computer to query. Defaults to the local computer.
.EXAMPLE
.Get-DiskReport.ps1 -ComputerName LAB-PC-01
#>
~~~

## Practice and review
Extend the report with a warning field when free space falls below a configurable threshold. Test the default, a named lab computer, an invalid computer, and a threshold boundary. Confirm the script reports useful errors and does not change system state.

## Reuse checklist
- Parameters have defaults or validation where appropriate.
- Output is structured and documented.
- Errors are handled and exit behavior is clear.
- Required permissions and dependencies are stated.
- No credentials or sensitive values are embedded in the script.
