# Bash

Practical Bash and shell notes for macOS and Linux administration and IT support.

## Guides

- [Shell fundamentals, variables, conditions, and loops](01-shell-fundamentals-variables-conditions-and-loops.md) — commands, quoting, control flow, and practice exercises.
- [File, process, disk, and network checks](02-file-process-disk-and-network-checks.md) — read-only system diagnostics and platform notes.
- [Small task automation and reusable command-line utilities](03-task-automation-and-cli-utilities.md) — build safe scripts with clear inputs and error handling.
- [Shell portability and platform differences](04-portability-and-platform-differences.md) — Bash versus POSIX shell and macOS versus Linux differences.

## Command reference

| Command | Function |
|---|---|
| pwd | Print the current directory. |
| ls -la | List files, including hidden files, with details. |
| cd /path/to/folder | Change the current directory. |
| mkdir -p logs | Create a directory, including missing parent directories. |
| touch notes.txt | Create an empty file or update its timestamp. |
| cat notes.txt | Print a small text file to the terminal. |
| less notes.txt | Read a text file one screen at a time. |
| head -n 10 file.log | Show the first ten lines of a file. |
| tail -n 20 file.log | Show the last twenty lines of a file. |
| tail -f app.log | Follow new lines written to a log file. |
| cp source.txt backup.txt | Copy a file. |
| mv old-name.txt new-name.txt | Move or rename a file. |
| find ./logs -type f -name '*.log' | Find log files under a directory. |
| grep -n 'ERROR' app.log | Find matching lines and show line numbers. |
| sort names.txt | Sort lines in a text file. |
| uniq -c sorted.txt | Count adjacent repeated lines, typically after sorting. |
| wc -l app.log | Count lines in a file. |
| cut -d, -f1 data.csv | Select a comma-separated field from each line. |
| awk '{print $1}' access.log | Print the first whitespace-separated field. |
| df -h | Show filesystem capacity in readable units. |
| du -sh ./logs | Show the total size of a directory. |
| free -h | Show memory usage on many Linux systems. |
| ps aux | List running processes on many macOS and Linux systems. |
| pgrep -a ssh | Find processes by name and display their command lines. |
| kill -0 PID | Check whether a process exists without terminating it. |
| ip address | Show network interfaces on many Linux systems. |
| ifconfig | Show network interfaces on macOS and some Linux systems. |
| ping -c 3 example.com | Send three connectivity checks to an approved host. |
| curl -I https://example.com | Request response headers from an approved HTTPS endpoint. |
| command -v curl | Check whether a command is available. |
| bash -n script.sh | Check Bash syntax without running the script. |
| shellcheck script.sh | Run ShellCheck linting when it is installed. |
| bash script.sh | Run a script with Bash. |
| chmod u+x script.sh | Allow the current user to execute a script. |

## Script checklist

Test in a lab first, use the least permissions required, validate inputs, handle errors, and avoid storing credentials in scripts or logs. Document prerequisites and provide a safe example invocation.
