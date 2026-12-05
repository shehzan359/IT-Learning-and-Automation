# Windows resources and built-in tools

A map of Windows settings, diagnostics, and support resources that are useful during first-line troubleshooting. Settings labels and available features vary between Windows 10, Windows 11, device editions, and organization policies.

## Settings pages

Open **Settings** from Start, or press **Win+I**. Common locations include:

| Need | Where to look |
|---|---|
| Windows updates | **Settings > Windows Update** (Windows 11) or **Settings > Update & Security > Windows Update** (Windows 10) |
| Network and Wi-Fi | **Settings > Network & internet** (Windows 11) or **Settings > Network & Internet** (Windows 10) |
| Sound and microphone | **Settings > System > Sound** |
| Display and multiple monitors | **Settings > System > Display** |
| Bluetooth and accessories | **Settings > Bluetooth & devices** (Windows 11); **Devices > Bluetooth & other devices** (Windows 10) |
| Printers and scanners | **Settings > Bluetooth & devices > Printers & scanners** (Windows 11); **Devices > Printers & scanners** (Windows 10) |
| Camera permissions | **Settings > Privacy & security > Camera** (Windows 11); **Privacy > Camera** (Windows 10) |
| Storage | **Settings > System > Storage** |
| Installed apps | **Settings > Apps > Installed apps** (Windows 11); **Apps > Apps & features** (Windows 10) |
| Recovery options | **Settings > System > Recovery** (Windows 11); **Update & Security > Recovery** (Windows 10) |

## Built-in support and diagnostic tools

| Tool | How to open | Useful for |
|---|---|---|
| Get Help | Search Start for **Get Help** | Guided troubleshooting, diagnostics, and Microsoft support options |
| Windows Security | Search Start for **Windows Security** | Checking protection status, firewall, and security notifications |
| Task Manager | **Ctrl+Shift+Esc** | Unresponsive apps and CPU, memory, disk, or network usage |
| Device Manager | Search Start for **Device Manager** or run `devmgmt.msc` | Device status, driver information, and hardware errors |
| Event Viewer | Run `eventvwr.msc` | Application and system events around the time of a problem |
| Reliability Monitor | Run `perfmon /rel` | Timeline of application failures, Windows failures, and updates |
| Resource Monitor | Run `resmon` | More detailed CPU, memory, disk, and network activity |
| System Information | Run `msinfo32` | Windows version, hardware summary, and system configuration |
| DirectX Diagnostic Tool | Run `dxdiag` | Graphics, audio, and DirectX details |
| Services | Run `services.msc` | Viewing service status; do not change managed services without IT guidance |
| Disk Management | Run `diskmgmt.msc` | Viewing disks and partitions; avoid formatting or changing partitions without authorization |
| System Configuration | Run `msconfig` | Advanced startup diagnostics; changes can affect boot and services, so use IT guidance |

## Useful Run shortcuts

Press **Win+R**, enter a shortcut, and press **Enter**. These open built-in utilities:

| Shortcut | Opens |
|---|---|
| `winver` | Windows version and build |
| `cmd` | Command Prompt |
| `control` | Control Panel |
| `appwiz.cpl` | Programs and Features |
| `ncpa.cpl` | Network Connections |
| `mmsys.cpl` | Sound control panel |
| `\%temp\%` | Current user's temporary files folder |
| `%appdata%` | Current user's roaming app data |
| `%localappdata%` | Current user's local app data |

Temporary and app-data folders can contain active application data. Do not delete their contents blindly; use the app's own cleanup options or approved support instructions.

## Logs and data to gather before escalation

- The exact error text or code, a screenshot if permitted, and when it appeared.
- Device name, Windows edition/version/build (`winver`), and whether the device is managed.
- Steps to reproduce, recent changes, affected apps/devices, and whether other users are affected.
- Relevant event time from Reliability Monitor or Event Viewer.
- Command output only when requested; review and redact account names, hostnames, IP addresses, file paths, and organization data before sharing.
- Do not include passwords, MFA codes, recovery keys, tokens, or confidential business data in tickets or public posts.

## Official Microsoft resources

- [Windows troubleshooters](https://support.microsoft.com/en-us/support/get-help/windows-troubleshooters)
- [Get help in Windows](https://support.microsoft.com/en-us/windows/experience/how-to-get-help-in-windows)
- [Windows recovery options](https://support.microsoft.com/en-us/windows/experience/backup-recovery/recovery-options-in-windows)
- [Windows Commands reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
- [Microsoft Support](https://support.microsoft.com/windows)
