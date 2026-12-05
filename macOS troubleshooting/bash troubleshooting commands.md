# Bash Troubleshooting Commands

A beginner-friendly quick reference for using Bash in macOS Terminal. The examples use fictional paths and output; your results will vary.

> **Safety:** These examples are read-only. Use a standard user account. Don't add `sudo`, delete files, change permissions, or paste commands from an unknown source unless your IT team has reviewed them. Logs and process output can contain usernames, device names, file paths, or other sensitive details; redact them before sharing.

## 1. `pwd` — show the current folder

**Command**
```bash
pwd
```

**Example result**
```text
/Users/alex
```

**Use it when:** You need to confirm where Terminal is currently working before running another command.

## 2. `ls -lah` — list files, including hidden files

**Command**
```bash
ls -lah
```

**Example result**
```text
drwxr-xr-x   8 alex  staff   256B Dec  5 10:00 .
-rw-r--r--   1 alex  staff   1.2K Dec  5 09:42 example.log
```

**Use it when:** Checking whether a file or folder exists, and seeing file sizes and modified dates. Hidden items are included; don't open or change unfamiliar system files.

## 3. `cd` — move to a folder

**Command**
```bash
cd ~/Library/Logs
pwd
```

**Example result**
```text
/Users/alex/Library/Logs
```

**Use it when:** You want to work in a known folder. The second command confirms the new location. Use quotes around paths containing spaces, for example `cd "~/Library/Application Support"` is not correct because the quotes prevent the tilde from expanding; use `cd "$HOME/Library/Application Support"`.

## 4. `find` — locate matching files

**Command**
```bash
find ~/Library/Logs -type f -name "*.log"
```

**Example result**
```text
/Users/alex/Library/Logs/example.log
/Users/alex/Library/Logs/installer.log
```

**Use it when:** Looking for log files by name in a specific folder. Keep the search scope narrow; searching the whole disk can take a long time and may show files you aren't allowed to access.

## 5. `file` — identify a file's type

**Command**
```bash
file ~/Downloads/report
```

**Example result**
```text
/Users/alex/Downloads/report: PDF document
```

**Use it when:** A file has no extension or an app says its format is unsupported. This reports a type; it doesn't open or convert the file.

## 6. `cat` — print a small text file

**Command**
```bash
cat ~/Desktop/status.txt
```

**Example result**
```text
Backup status: complete
```

**Use it when:** Reading a short plain-text status file. Avoid using it on large logs or files that may contain private information; use `less` or `tail` instead.

## 7. `less` — read a file one screen at a time

**Command**
```bash
less ~/Library/Logs/example.log
```

**Example result**
```text
2026-12-05 09:40:12 Service started
2026-12-05 09:41:08 Request completed
(END)
```

**Use it when:** Reviewing a long log without flooding the Terminal window. Press `q` to quit. The output depends on the file contents.

## 8. `head` — show the first lines

**Command**
```bash
head -n 5 ~/Library/Logs/example.log
```

**Example result**
```text
2026-12-05 09:40:12 Service started
2026-12-05 09:40:15 Config loaded
2026-12-05 09:40:18 Waiting for connection
2026-12-05 09:41:08 Request completed
2026-12-05 09:42:03 Service stopped
```

**Use it when:** Quickly checking a log's header, first entries, or whether a file contains readable text.

## 9. `tail` — show the latest lines

**Command**
```bash
tail -n 5 ~/Library/Logs/example.log
```

**Example result**
```text
2026-12-05 09:40:18 Waiting for connection
2026-12-05 09:41:08 Request completed
2026-12-05 09:42:03 Service stopped
2026-12-05 09:43:10 Service started
2026-12-05 09:43:12 Ready
```

**Use it when:** Checking the most recent events in a log. Use `tail -f filename` only when you intentionally want to watch a log continuously; press Control-C to stop watching.

## 10. `grep` — search text for a word or phrase

**Command**
```bash
grep -n -i "error" ~/Library/Logs/example.log
```

**Example result**
```text
18:2026-12-05 09:41:44 Error: connection timed out
```

**Use it when:** Finding lines containing a word such as `error`, `failed`, or an app name. `-n` includes line numbers and `-i` ignores letter case. No output usually means no matching line was found.

## 11. `wc -l` — count lines in a file

**Command**
```bash
wc -l ~/Library/Logs/example.log
```

**Example result**
```text
42 /Users/alex/Library/Logs/example.log
```

**Use it when:** Checking whether a log is empty or very large before reviewing it.

## 12. `du -sh` — see how much space a folder uses

**Command**
```bash
du -sh ~/Downloads
```

**Example result**
```text
2.4G    /Users/alex/Downloads
```

**Use it when:** Identifying whether a specific folder is taking up substantial disk space. This measures the folder; it does not delete anything.

## 13. `df -h` — check available disk space

**Command**
```bash
df -h /
```

**Example result**
```text
Filesystem   Size   Used  Avail Capacity  Mounted on
/dev/disk3s1  460G   380G    55G    88%   /
```

**Use it when:** Checking free space on the startup volume. macOS storage reporting can differ from Finder because some space is purgeable or reserved.

## 14. `ps` — list running processes

**Command**
```bash
ps aux | head -n 6
```

**Example result**
```text
USER   PID  %CPU %MEM COMMAND
alex   512   2.1  1.4 /Applications/Example.app/Contents/MacOS/Example
root   123   0.0  0.2 /usr/libexec/example-service
```

**Use it when:** Confirming whether an app or process is running. This only displays process information; don't terminate processes based on a name you don't recognize.

## 15. `top` — take a quick look at system activity

**Command**
```bash
top -l 1 -o cpu | head -n 12
```

**Example result**
```text
Processes: 312 total, 2 running
CPU usage: 8.2% user, 4.1% sys, 87.7% idle
PID   COMMAND
512   Example
```

**Use it when:** Looking for unusually high CPU use at that moment. A one-time snapshot can miss short spikes; Activity Monitor offers a graphical view.

## 16. `uptime` — see how long the Mac has been running

**Command**
```bash
uptime
```

**Example result**
```text
10:14  up 3 days,  2:18, 2 users, load averages: 1.20 1.08 0.94
```

**Use it when:** Checking whether a restart occurred recently. Load averages need to be interpreted in relation to the Mac's CPU count; they aren't a simple pass/fail signal.

## 17. `whoami` — show the current account name

**Command**
```bash
whoami
```

**Example result**
```text
alex
```

**Use it when:** Confirming which local account is running the current Terminal session. The result is identifying information; redact it before posting publicly.

## 18. `id` — show account and group IDs

**Command**
```bash
id
```

**Example result**
```text
uid=501(alex) gid=20(staff) groups=20(staff),12(everyone)
```

**Use it when:** Checking which local user and groups a process is using. Share this output only with approved IT staff because it includes account details.

## 19. `sw_vers` — show the macOS version

**Command**
```bash
sw_vers
```

**Example result**
```text
ProductName:    macOS
ProductVersion: 15.7
BuildVersion:   24G123
```

**Use it when:** Reporting the operating system version and build to IT. Exact values vary by Mac and installed updates.

## 20. `ping` — test whether a host responds over the network

**Command**
```bash
ping -c 4 example.com
```

**Example result**
```text
64 bytes from 93.184.216.34: icmp_seq=0 ttl=56 time=24.1 ms
--- example.com ping statistics ---
4 packets transmitted, 4 packets received, 0.0% packet loss
```

**Use it when:** Checking basic network reachability to a hostname. Some company networks and services block ping, so no reply alone does not prove the internet is down. Use only a host approved by your organization.

---

## Tips for sharing command output

- Copy the exact command and a small, relevant part of the result.
- Redact usernames, hostnames, IP addresses, file paths, tokens, and customer or company data before sharing outside approved support channels.
- Include the macOS version from `sw_vers` and what you were trying to check.
- Don't run commands that change or delete files unless an IT technician has explained the command and approved the action.
