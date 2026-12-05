# CMD troubleshooting commands

A quick reference for 25 useful commands in **Command Prompt** (`cmd.exe`). Examples are for learning; replace sample names and paths with values appropriate to your device.

> Open Command Prompt from Start. Use **Run as administrator** only when a command requires it and you are authorized. These examples are not PowerShell syntax. On a managed work device, follow IT policy. Review a command before running it, especially when it copies, deletes, terminates, or repairs something.

| Command | Function | Short example |
|---|---|---|
| `help` | Lists available commands or help for one command. | `help ipconfig` |
| `cls` | Clears the visible Command Prompt screen. | `cls` |
| `dir` | Lists files and folders in the current directory. | `dir C:\\Users` |
| `cd` | Changes the current directory. | `cd /d C:\\Windows\\Temp` |
| `mkdir` | Creates a directory. | `mkdir C:\\Temp\\Logs` |
| `copy` | Copies one or more files. | `copy C:\\Temp\\notes.txt D:\\Backup\\` |
| `robocopy` | Copies folders with retry and reporting options. Review source and destination carefully; avoid `/MIR` unless you intend deletions. | `robocopy C:\\Logs D:\\Logs *.log /E` |
| `move` | Moves files or folders to another location. | `move C:\\Temp\\notes.txt D:\\Backup\\` |
| `del` | Deletes files. Confirm the path and match before running. | `del C:\\Temp\\old.log` |
| `ren` | Renames a file or folder. | `ren report-old.txt report.txt` |
| `type` | Displays a text file in the console. | `type C:\\Temp\\error.txt` |
| `findstr` | Searches text for a word or pattern. | `findstr /i "error" C:\\Temp\\app.log` |
| `where` | Shows where a command or file is located in the search path. | `where notepad` |
| `tasklist` | Lists running processes. | `tasklist /fi "imagename eq notepad.exe"` |
| `taskkill` | Ends a process. Confirm the process name first; force termination can lose unsaved work. | `taskkill /im notepad.exe` |
| `systeminfo` | Shows Windows version and device information. | `systeminfo` |
| `hostname` | Displays the computer name. | `hostname` |
| `whoami` | Displays the signed-in account. | `whoami` |
| `ipconfig` | Shows IP configuration; `/all` adds adapter details. | `ipconfig /all` |
| `ping` | Checks basic reachability and response time. A failed ping alone does not prove a host is down. | `ping 1.1.1.1` |
| `nslookup` | Queries DNS for a hostname. | `nslookup example.com` |
| `tracert` | Shows network hops toward a destination. | `tracert example.com` |
| `netstat` | Shows network connections and listening ports. | `netstat -ano` |
| `sfc` | Checks protected Windows system files. Run from an elevated prompt when authorized; allow it to finish. | `sfc /scannow` |
| `chkdsk` | Checks a volume for file-system issues. Start with a non-repairing scan; back up important data and follow IT guidance before repair options. | `chkdsk C: /scan` |

## Safe use notes

- Commands such as `sfc` and `chkdsk` may require an administrator prompt.
- Do not run `del`, `robocopy`, or `taskkill` examples on real data or processes until you have confirmed the target.
- Avoid copying private logs or command output to public locations. Redact usernames, device names, IP addresses, and organization details before sharing.
- To learn about a command's supported options, use `help command` or `command /?`.

## Official reference

- [Windows Commands reference — Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
