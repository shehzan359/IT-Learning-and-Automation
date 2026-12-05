# PowerShell fundamentals, cmdlets, and pipelines

## Goals
Run PowerShell commands, discover cmdlets, pass structured objects through pipelines, and save a small script.

## Discover commands
~~~powershell
$PSVersionTable
Get-Command
Get-Help Get-Process
Get-Help Get-Process -Examples
Get-Command *Service*
~~~
Cmdlets generally use a Verb-Noun name. Use Get-Verb to see approved verbs. Help may need updating with Update-Help, which can require administrator rights and network access; follow device policy.

## Variables and objects
~~~powershell
$computerName = $env:COMPUTERNAME
$processes = Get-Process
$processes | Select-Object -First 5 Name, Id, CPU
~~~
PowerShell passes objects between commands, not just plain text. Use Get-Member to inspect object properties and methods:
~~~powershell
Get-Process | Get-Member
~~~

## Pipelines and filtering
~~~powershell
Get-Service |
  Where-Object Status -eq 'Running' |
  Select-Object -First 10 Name, DisplayName, Status
~~~
Use Where-Object to filter and Select-Object to choose properties. Format commands such as Format-Table are mainly for display; avoid using formatted output as input to another command.

## Practice
1. Open PowerShell and check $PSVersionTable.
2. Find help for Get-Process and Get-Service.
3. List five processes with their names and IDs.
4. Filter services to show only running services.
5. Save these read-only commands in inventory.ps1 and run it.

## Checkpoint
Explain how a PowerShell object differs from a line of text and trace how the pipeline changes the output. Use read-only commands for this exercise.
