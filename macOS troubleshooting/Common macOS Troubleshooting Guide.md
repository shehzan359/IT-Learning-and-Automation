# Common macOS Troubleshooting Guide

A practical first-response guide for common macOS issues reported by end users. The topics below are common support categories, not a ranked frequency report; ranking would require an organization's ticket data.

> **Before you start:** Confirm the user's Mac model and macOS version (Apple menu  > About This Mac), capture the exact error and when it began, and check whether the issue affects one app, one user, one network, or multiple users. Ask the user to save work before restarting. On organization-managed Macs, follow company policy and contact IT before changing VPN, security, account, or management settings.

## 1. Mac won't turn on

**Try:** Check the power adapter, cable, outlet, and charging port for a secure connection or visible damage. For a laptop, leave it connected to a known-good compatible charger briefly. Disconnect docks and other accessories, then press and hold the power button (or Touch ID) for about 10 seconds, release it, and press it normally once.

**Escalate:** If there is still no power, a damaged/swollen battery, liquid damage, or unusual heat, stop using it and arrange IT or hardware service. Don't open the Mac.

## 2. Mac is stuck during startup or shows a question mark

**Try:** Disconnect docks, drives, and other accessories, then restart. A flashing question mark usually means the Mac can't find its startup disk; note the exact screen or support URL. If it continues, contact IT for startup-disk or macOS Recovery troubleshooting. Disk repair or reinstall should be handled with a backup and IT guidance.

**Reference:** [If your Mac doesn't start up](https://support.apple.com/en-us/102623) · [macOS Recovery on Apple silicon](https://support.apple.com/guide/mac-help/macos-recovery-a-mac-apple-silicon-mchl82829c17/mac)

## 3. User can't sign in or the Mac login password is rejected

**Try:** Confirm the user is entering the Mac account password (not their Apple Account password), check Caps Lock and the keyboard language/input menu, and restart once. If the login window offers a password reset option, follow the on-screen flow using the user's authorized recovery method.

**Escalate:** For a managed account, FileVault recovery key, locked account, or missing reset option, contact IT. Never ask the user to share a password or recovery key in a ticket or chat.

**Reference:** [If you forgot your Mac login password](https://support.apple.com/en-us/102633)

## 4. Mac is slow, beachballing, or frequently freezing

**Try:** Save work, restart, and check Apple menu  > System Settings > General > Storage for low disk space. Quit unused apps and browser tabs, install approved updates, and check whether one app or one task triggers the slowdown. If the issue continues, note the time and affected apps for IT.

**Escalate:** Repeated system-wide freezes, unexpected restarts, or suspected hardware problems need IT diagnostics. Don't force power off unless the Mac is fully unresponsive.

## 5. An app is frozen, crashes, or won't open

**Try:** Wait briefly in case it is busy, then quit and reopen it. If it won't quit, use Apple menu  > Force Quit. Restart the Mac, then check for an approved app update. If only one app is affected, capture its name, version, and error message.

**Escalate:** Before reinstalling, confirm the app's data is synced or backed up; removing an app can remove local data. For managed apps, use the company's approved software portal.

**Reference:** [If an app stops responding, quits unexpectedly, or won't open](https://support.apple.com/en-us/102152)

## 6. “Disk is almost full” or downloads/updates fail for lack of space

**Try:** Open Apple menu  > System Settings > General > Storage. Review the largest categories, remove only files the user recognizes and no longer needs, move approved personal files to company-approved storage, and empty the Trash only after confirming its contents.

**Avoid:** Don't delete items from System folders, Library folders, or “System Data” manually. Don't move company data to personal cloud storage.

**Reference:** [Free up storage space on Mac](https://support.apple.com/en-us/102624)

## 7. Mac can't join Wi-Fi

**Try:** Confirm Wi-Fi is on, the user is in range, and the correct network/password is selected. Toggle Wi-Fi off and on, then restart the Mac if needed. Check whether another device can join the same network and whether other users are affected.

**Escalate:** For corporate Wi-Fi, certificates, or authentication prompts, contact IT. Don't forget a managed network or remove a profile unless IT directs it.

**Reference:** [If you can't connect to a Wi-Fi network on Mac](https://support.apple.com/guide/mac-help/mchlp1185/mac)

## 8. Mac is connected to Wi-Fi, but websites and apps have no internet

**Try:** Check whether the problem affects other devices on the same network. Restart the Mac and test a company-approved alternate network if available. Confirm date and time are correct. If only work services fail, record the service names and error; a VPN, proxy, DNS, or service outage may be involved.

**Escalate:** Contact IT or the network administrator before changing DNS, proxy, or VPN settings. If all devices are offline, report it to the network/ISP owner.

**Reference:** [If your Mac isn't connecting to the internet over Wi-Fi](https://support.apple.com/en-us/101588)

## 9. Company VPN won't connect or disconnects

**Try:** Confirm internet works without the VPN, check the VPN app's status and error message, and restart the Mac. Sign out and back in only if your company's procedure allows it. Verify the device's date/time and whether a service outage or planned maintenance has been announced.

**Escalate:** Send IT the VPN client name/version, error text, time, and whether other users are affected. Don't disable endpoint security, delete VPN profiles, or change certificates.

## 10. Bluetooth keyboard, mouse, headset, or other device won't connect

**Try:** Turn the accessory on, charge it, and put it in pairing/discovery mode. In System Settings > Bluetooth, check that Bluetooth is on and connect to the correct device. If it is already paired, disconnect/reconnect it; restart both devices if possible. For a Bluetooth audio device, choose it under System Settings > Sound > Output or Input.

**Escalate:** Forget/re-pair only if the user can still control the Mac and company policy permits it. For a sole wireless keyboard/mouse on a desktop Mac, make sure a wired input device is available first.

**Reference:** [Connect a Bluetooth device with your Mac](https://support.apple.com/guide/mac-help/blth1004/mac)

## 11. MacBook battery drains faster than expected

**Try:** Check the battery menu for apps using significant energy, close unused apps and browser tabs, reduce screen brightness, and disconnect peripherals not in use. Restart and check whether the drain continues during light use. Compare after approved updates finish indexing.

**Escalate:** If battery health reports service, runtime drops suddenly, or the case/trackpad appears swollen, stop using it and contact IT/service. Never puncture or press a swollen battery.

## 12. MacBook won't charge

**Try:** Check the outlet, adapter, cable, and connector; try a known-good compatible charger and outlet if available. Inspect the port for debris or damage without inserting metal objects. Restart the Mac and check the battery status menu for a charging message.

**Escalate:** Report persistent “Not Charging,” overheating, damaged cables, or a loose port to IT. Don't use damaged power equipment.

## 13. No sound, or audio is coming from the wrong device

**Try:** Open System Settings > Sound and select the intended Output device and raise output volume. Check app mute/volume and disconnect headphones or a dock temporarily. For microphone input, choose the correct Input device and check its input level. Rejoin the meeting after changing devices.

**Escalate:** If the selected device keeps switching, note connected displays/headsets and contact IT or the device vendor.

**Reference:** [Change sound output settings on Mac](https://support.apple.com/guide/mac-help/change-the-sound-output-settings-on-mac-mchlp2256/mac) · [Change sound input settings on Mac](https://support.apple.com/guide/mac-help/change-the-sound-input-settings-on-mac-mchlp2567/mac)

## 14. Meeting app can't use the camera or microphone

**Try:** In the meeting app, select the intended camera and microphone. Check System Settings > Privacy & Security > Camera and Microphone and allow the app if permitted. Quit and reopen the app after changing access. Close other apps that may be using the camera.

**Escalate:** If controls are locked or a management message appears, ask IT; don't bypass company privacy controls. Capture the app name and whether the issue affects other apps.

## 15. External monitor is blank, flickering, or not detected

**Try:** Confirm the monitor is powered on and set to the correct input. Reseat the cable at both ends, then connect directly to the Mac (bypass the dock/adapter briefly if possible). In System Settings > Displays, check whether it appears and choose a supported resolution/refresh rate. Restart the Mac and monitor.

**Escalate:** Record Mac model, monitor model, cable/adapter/dock, and whether the display works on another computer. Don't install unapproved display drivers.

## 16. Printer is offline, missing, or jobs are stuck

**Try:** Check power, paper, toner/ink, error lights, and network connection. Confirm the Mac and network printer are on the same approved network. Open the print queue, cancel only the user's stuck job, and retry. If the printer is missing, add it through System Settings > Printers & Scanners or the company print portal.

**Escalate:** Ask IT before resetting the printing system; that removes printer queues and presets. Include printer name/location and the exact queue error.

**Reference:** [Solve printing problems on Mac](https://support.apple.com/guide/mac-help/mh14002/mac) · [Add and manage printers on Mac](https://support.apple.com/guide/mac-help/mh14004/mac)

## 17. iCloud Drive files are missing or not syncing

**Try:** Confirm the user is signed into the expected Apple Account, internet works, iCloud Drive is enabled if allowed, and there is space in iCloud. Check Finder > iCloud Drive and wait for sync to finish; verify the file isn't in Recently Deleted or another folder/device. Test with a small non-sensitive file.

**Escalate:** For company data, confirm the approved storage location with IT. Don't sign out of iCloud, disable sync, or delete cloud files to “reset” syncing; deletions can propagate to other devices.

## 18. macOS update won't download or install

**Try:** Save work, connect power, check internet and available storage, then open System Settings > General > Software Update and retry an approved update. Restart and try again if the installer reports a temporary issue. Note the update version and exact error.

**Escalate:** Managed Macs may receive updates on a company schedule. Contact IT if the update is blocked, asks for admin credentials, fails repeatedly, or is needed for work; don't use an unofficial installer.

## 19. App install is blocked or macOS says it can't verify the developer

**Try:** Confirm the app is required and comes from the Mac App Store, the company's software portal, or the developer's official site. Check with IT or the app owner for an approved version and compatibility. Capture the exact warning.

**Avoid:** Don't bypass Gatekeeper/security warnings or run downloaded commands to force installation. Managed devices may restrict installations by policy.

## 20. USB-C/Thunderbolt drive, dock, webcam, or other accessory isn't recognized

**Try:** Check the accessory's power and cable, reconnect it directly to the Mac, and test another port or known-good cable. If using a hub/dock, connect the Mac to power and test without the hub. Check Finder settings for external disks and System Settings > General > About > System Report only if comfortable.

**Escalate:** If a drive asks to initialize or erase, stop and contact IT—initializing can erase data. Include accessory model, port/cable/dock, and any alert text.

---

## Support handoff checklist

When escalating, include the Mac model and macOS version, issue start time, exact error text or screenshot (redact personal or confidential data), steps already tried, app/device/network involved, and whether the issue affects other users. Never include passwords, recovery keys, or confidential file contents.

## Apple Support references

- [Mac won't turn on](https://support.apple.com/en-us/102623)
- [Mac startup issues and Recovery](https://support.apple.com/guide/mac-help/macos-recovery-a-mac-apple-silicon-mchl82829c17/mac)
- [Forgot Mac login password](https://support.apple.com/en-us/102633)
- [Mac Safe Mode](https://support.apple.com/guide/mac-help/mh21245/mac)
- [Apps that stop responding or won't open](https://support.apple.com/en-us/102152)
- [Free up Mac storage](https://support.apple.com/en-us/102624)
- [Wi-Fi internet troubleshooting](https://support.apple.com/en-us/101588)
- [Bluetooth devices](https://support.apple.com/guide/mac-help/blth1004/mac)
- [Mac printing](https://support.apple.com/guide/mac-help/mh14002/mac)
