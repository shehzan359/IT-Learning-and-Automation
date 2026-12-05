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
| grep -n "pattern" file.txt | Find matching lines and show their line numbers. |
| find ./logs -type f -name "*.log" | Find log files under a directory. |
| df -h | Show filesystem capacity in readable units. |
| ps aux | List running processes on many macOS and Linux systems. |
| command -v curl | Check whether a command is available. |
| bash -n script.sh | Check a Bash script for syntax errors without running it. |
| bash script.sh | Run a script with Bash. |

## Script checklist

Test in a lab first, use the least permissions required, validate inputs, handle errors, and avoid storing credentials in scripts or logs. Document prerequisites and provide a safe example invocation.
