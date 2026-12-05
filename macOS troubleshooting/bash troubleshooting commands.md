# macOS Admin Troubleshooting Commands

A field reference for IT administrators diagnosing common Mac hardware, storage, application, management, network, and power issues from Terminal. Each command is intended for inspection; examples use fictional or redacted output. Exact output varies by macOS version, hardware, and management configuration.

> **Before running commands:** Confirm the user's consent and follow your organization's support policy. Run as the logged-in user first; request admin elevation only when a specific approved task requires it. These commands can reveal usernames, serial numbers, IP addresses, installed software, and log contents. Redact sensitive values before sharing output. Do not paste passwords, recovery keys, or tokens into Terminal or tickets.

## 1. `sw_vers` — confirm the macOS release and build

**Command**
```bash
sw_vers
```

**Example output**
```text
ProductName:    macOS
ProductVersion: 15.7
BuildVersion:   24G123
```

**Use case:** Confirm OS version/build before comparing an issue to a known compatibility problem or verifying an update. Output shown is illustrative.

## 2. `system_profiler SPHardwareDataType` — inspect hardware identity

**Command**
```bash
system_profiler SPHardwareDataType
```

**Example output**
```text
Model Name: MacBook Pro
Model Identifier: MacBookPro18,3
Chip: Apple M1 Pro
Total Number of Cores: 10
Memory: 16 GB
```

**Use case:** Identify the model, chip, and memory for hardware, accessory, or compatibility troubleshooting. System Profiler also reports a serial number: redact it before sharing output.

## 3. `diskutil list` — list disks, containers, and volumes

**Command**
```bash
diskutil list
```

**Example output**
```text
/dev/disk3 (internal, physical):
   #: TYPE                 NAME          SIZE
   0: GUID_partition_scheme              *500.3 GB
   1: Apple_APFS_ISC                       524.3 MB
   2: Apple_APFS              Container    499.8 GB
```

**Use case:** See whether internal or external storage is detected and how macOS presents its APFS containers/volumes. Device identifiers vary; don't run erase, partition, or repair actions based only on this listing.

## 4. `diskutil info /` — inspect the startup volume

**Command**
```bash
diskutil info /
```

**Example output**
```text
Device Identifier:        disk3s1s1
Volume Name:              Macintosh HD
Mounted:                  Yes
File System Personality:  APFS
```

**Use case:** Check the startup volume's name, mount status, and file system when investigating startup or disk issues. Details vary by Mac and macOS.

## 5. `df -h /` — check free space on the startup volume

**Command**
```bash
df -h /
```

**Example output**
```text
Filesystem   Size   Used  Avail Capacity  Mounted on
/dev/disk3s1  460G   380G    55G    88%   /
```

**Use case:** Quickly check available space when installs fail, apps cannot save, or the Mac reports low storage. APFS purgeable/reserved space can make this differ from the Storage view.

## 6. `du -sh` — measure a specific folder's size

**Command**
```bash
du -sh "$HOME/Library/Logs"
```

**Example output**
```text
184M    /Users/alex/Library/Logs
```

**Use case:** Check whether a specific user log folder is unusually large. Keep the path targeted; broad scans may take a long time or encounter protected files. This command only reports size.

## 7. `log show` — review recent messages from one app/process

**Command**
```bash
log show --last 15m --style compact --predicate 'process == "ExampleApp"'
```

**Example output**
```text
2026-12-05 09:41:08.123 E ExampleApp: request timed out
```

**Use case:** Correlate a recent app failure with unified log messages. Replace `ExampleApp` with the process name. Some data is privacy-redacted; Console may provide a better search interface. Logs can contain sensitive details.

## 8. `log show` — find recent error-level log messages

**Command**
```bash
log show --last 15m --style compact --predicate 'messageType == error'
```

**Example output**
```text
2026-12-05 09:41:08.123 E ExampleApp: request timed out
2026-12-05 09:43:10.004 E networkd: network path unavailable
```

**Use case:** Review recent system/app errors around the reported issue. Filter further by process or subsystem to reduce noise; an error entry by itself does not prove root cause. Viewing some log data may require administrator authorization.

## 9. `ps` — inspect running processes and resource use

**Command**
```bash
ps -axo pid,ppid,%cpu,%mem,stat,command | head -n 12
```

**Example output**
```text
  PID  PPID  %CPU %MEM STAT COMMAND
  512     1   2.1  1.4 S    /Applications/Example.app/.../Example
  123     1   0.0  0.2 Ss   /usr/libexec/example-service
```

**Use case:** Confirm whether an app/process is running and view its current CPU/memory snapshot. Process names and paths can expose installed software or user information. Don't terminate an unfamiliar process based on this output alone.

## 10. `top` — take a one-time CPU activity snapshot

**Command**
```bash
top -l 1 -o cpu -n 10
```

**Example output**
```text
Processes: 312 total, 2 running
CPU usage: 8.2% user, 4.1% sys, 87.7% idle
PID    COMMAND       %CPU
512    Example       34.1
```

**Use case:** Identify processes using CPU at the moment of the snapshot. High use can be temporary (for example, during a call or update); correlate it with the user's symptoms and repeat only if useful.

## 11. `launchctl list` — find a matching launch service

**Command**
```bash
launchctl list | grep -i "com.vendor.agent"
```

**Example output**
```text
-    0    com.vendor.agent
```

**Use case:** Check whether a known launchd service label appears in the current user's service list. Replace the example label with one known from your approved deployment documentation. No matching line may simply mean it isn't loaded in this domain; do not unload or bootstrap services as a troubleshooting guess.

## 12. `profiles status -type enrollment` — check device enrollment state

**Command**
```bash
profiles status -type enrollment
```

**Example output**
```text
Enrolled via DEP: Yes
MDM enrollment: Yes (User Approved)
```

**Use case:** Confirm whether macOS reports automated device enrollment and MDM enrollment. Exact labels/output vary. Use your MDM console as the authoritative source for inventory and last check-in; this query does not change enrollment.

## 13. `fdesetup status` — check FileVault status

**Command**
```bash
fdesetup status
```

**Example output**
```text
FileVault is On.
```

**Use case:** Verify whether FileVault is enabled during a security or compliance investigation. Never request or print a user's personal recovery key in chat or logs. Manage encryption and key escrow through approved MDM workflows.

**Reference:** [Apple Platform Deployment: Manage FileVault](https://support.apple.com/guide/deployment/manage-filevault-fde-2/web)

## 14. `softwareupdate --list` — check for available Apple updates

**Command**
```bash
softwareupdate --list
```

**Example output**
```text
Software Update found the following new or updated software:
* Label: macOS Sequoia 15.7.1-24G90
```

**Use case:** Check whether macOS reports available updates. This lists updates; it doesn't install them. Managed Macs may have update deferrals or required deployment windows—follow the organization's policy.

## 15. `networksetup -listallhardwareports` — map network services to interfaces

**Command**
```bash
networksetup -listallhardwareports
```

**Example output**
```text
Hardware Port: Wi-Fi
Device: en0
Ethernet Address: aa:bb:cc:dd:ee:ff
```

**Use case:** Identify which interface name corresponds to Wi-Fi, Ethernet, or a dock. Interface names and MAC addresses vary; redact addresses before sharing.

**Reference:** [Apple Developer: Recording a packet trace](https://developer.apple.com/documentation/network/recording-a-packet-trace)

## 16. `networksetup -getinfo` — inspect a network service's current configuration

**Command**
```bash
networksetup -getinfo "Wi-Fi"
```

**Example output**
```text
DHCP Configuration
IP address: 192.0.2.25
Subnet mask: 255.255.255.0
Router: 192.0.2.1
```

**Use case:** Check whether a service has an IP address, subnet, and router. The service may be renamed; use `networksetup -listallnetworkservices` to find its exact name. Example addresses are documentation-only and not a real device.

## 17. `scutil --dns` — inspect configured DNS resolvers

**Command**
```bash
scutil --dns | grep -E 'nameserver\[[0-9]+\]' | head -n 5
```

**Example output**
```text
nameserver[0] : 192.0.2.53
nameserver[0] : 2001:db8::53
```

**Use case:** Investigate name-resolution problems or compare resolver configuration while a VPN is connected. DNS output may reveal internal network details; share it only through approved channels.

## 18. `scutil --nc list` — view configured VPN connections

**Command**
```bash
scutil --nc list
```

**Example output**
```text
Available network connection services in the current set (*=enabled):
* (Disconnected)    Work VPN
```

**Use case:** Check whether a configured macOS network connection/VPN is enabled or connected. Third-party VPN clients may not appear here; check the vendor app and MDM status too. This command doesn't connect or disconnect anything.

## 19. `ping` — test basic reachability to an approved host

**Command**
```bash
ping -c 4 intranet.example.com
```

**Example output**
```text
4 packets transmitted, 4 packets received, 0.0% packet loss
```

**Use case:** Check whether a hostname resolves and responds over the network. Firewalls often block ping, so no response alone doesn't prove an outage. Use a host approved by your organization; redact internal hostnames and addresses.

## 20. `pmset -g batt` — inspect current battery state

**Command**
```bash
pmset -g batt
```

**Example output**
```text
Now drawing from 'AC Power'
 -InternalBattery-0 (id=1234567)  82%; charging; (no estimate)
```

**Use case:** Check whether a MacBook sees AC power and whether its battery is charging. This is a status snapshot, not a battery health diagnosis; use System Information or Apple diagnostics for hardware service decisions.

## Safe admin workflow

1. Reproduce the symptom and note the exact time, affected user/app, and network context.
2. Start with read-only checks; compare with a known-good Mac only when policy permits.
3. Correlate logs with the symptom time and app/process. Collect only the minimum output needed.
4. Use MDM or approved management tooling for policy, software, FileVault, and enrollment changes.
5. Escalate hardware faults, repeated crashes, disk repair, recovery-key use, and security alerts through the established support process.

## Apple references

- [Apple Support: Find log messages and activities in Console](https://support.apple.com/guide/console/find-log-messages-and-activities-cnslbf30b61a/mac)
- [Apple Support: Manage FileVault with device management](https://support.apple.com/guide/deployment/dep0a2cb7686/web)
- [Apple Developer: Recording a packet trace](https://developer.apple.com/documentation/network/recording-a-packet-trace)
