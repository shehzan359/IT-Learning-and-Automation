# File, process, disk, and network checks

## Goals
Collect basic diagnostic information from macOS or Linux using read-only commands.

## File checks
```bash
test -f "$HOME/.bashrc" && echo "File exists"
stat "$HOME" 2>/dev/null
find "$HOME" -maxdepth 1 -type f -print
```
Paths and available options vary by operating system. Do not run recursive searches over sensitive directories without a clear reason.

## Process checks
```bash
ps -eo pid,comm,%cpu,%mem
pgrep -fl ssh
```
Use process names or IDs to investigate. Avoid terminating processes during a diagnostic exercise.

## Disk checks
```bash
df -h
du -sh "$HOME" 2>/dev/null
```
`df` reports filesystem capacity; `du` estimates space used by a path. Disk output can include private filenames or mount details, so review before sharing.

## Network checks
```bash
ip address       # common on Linux
ifconfig         # available on macOS and some Linux systems
ping -c 3 example.com
```
Use only permitted hosts. A failed ping alone does not prove a host is offline; firewalls may block ICMP.

## Guided lab
Create a small temporary test directory and two sample text files. Write a script that:
1. Checks whether the test directory exists.
2. Prints the current date and hostname.
3. Reports filesystem space with `df -h`.
4. Lists processes matching a harmless known service or utility.
5. Performs a short connectivity check to an approved public endpoint.

Keep the script read-only. Redirect errors to a log only when needed, and avoid capturing unrelated personal data.

## Checkpoint and troubleshooting
Compare the command output with the operating system's built-in system monitor or network settings. If a command is unavailable, check the OS and tool availability before installing anything. macOS and Linux utilities may use different flags.
