# Windows system and service checks

## Goals
Collect a small, read-only system health snapshot with PowerShell.

## Basic system details
~~~powershell
$computer = Get-CimInstance Win32_ComputerSystem
$os = Get-CimInstance Win32_OperatingSystem

[pscustomobject]@{
  ComputerName = $computer.Name
  Manufacturer = $computer.Manufacturer
  Model = $computer.Model
  OperatingSystem = $os.Caption
  Version = $os.Version
  LastBoot = $os.LastBootUpTime
}
~~~
CIM results can contain machine details; review output before sharing.

## Disk and process checks
~~~powershell
Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" |
  Select-Object DeviceID,
    @{Name='SizeGB';Expression={[math]::Round($_.Size / 1GB, 2)}},
    @{Name='FreeGB';Expression={[math]::Round($_.FreeSpace / 1GB, 2)}}

Get-Process |
  Sort-Object CPU -Descending |
  Select-Object -First 10 Name, Id, CPU
~~~
Get-Process CPU is cumulative and should not be interpreted as an instantaneous percentage.

## Service checks
~~~powershell
Get-Service |
  Where-Object Status -eq 'Running' |
  Select-Object -First 20 Name, DisplayName, Status
~~~
To inspect one known service, use Get-Service -Name 'Spooler'. Do not start, stop, or change service settings during a read-only diagnostic exercise.

## Guided lab
Save the checks above in Get-SystemSnapshot.ps1. Run it in a standard PowerShell session and record the operating system, disk free space, and one service status. Compare the output with Task Manager or Settings.

## Checkpoint
The script should report information without modifying the computer. Explain what permissions it needs and what output should be treated as sensitive.

## Troubleshooting
CIM access and available properties can differ by Windows version and permissions. Inspect an object with Get-Member and narrow output to the properties required.
