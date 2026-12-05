# Common Windows troubleshooting guide

A practical first-line guide for common Windows 10 and Windows 11 issues. Start with the least disruptive step, record any error message, and restart only when it is safe to do so.

> **Before you begin:** On a work-managed device, follow your organization's IT policy. Save your work before restarting. Do not disable antivirus, bypass company controls, delete system files, or run repair/reset commands without authorization. Some Settings labels differ by Windows version.

## Quick triage

1. Confirm the exact symptom, when it began, and whether anything changed recently.
2. Check power, cables, Wi-Fi, storage space, date/time, and whether other users or devices are affected.
3. Restart once if safe, then reproduce the issue and note any error code.
4. Use the relevant built-in troubleshooter and check Windows Update.
5. Escalate recurring, security-related, data-loss, or hardware symptoms with the steps already tried.

## Common issues and first steps

| # | Issue | First steps |
|---:|---|---|
| 1 | PC will not turn on | Check the outlet, charger, dock, and power cable. Disconnect nonessential peripherals and try again. If there is no power light or the device overheats, arrange hardware support. |
| 2 | Windows will not sign in | Confirm the selected account and keyboard layout; check Caps Lock and network access if using a work account. Try another approved sign-in method. Avoid repeated guesses that could lock the account. |
| 3 | Forgotten password or PIN | Use **I forgot my PIN** or the organization's approved password reset flow. A PIN and account password are different credentials. Contact IT if the device is managed or recovery options are unavailable. |
| 4 | Desktop is frozen or very slow | Wait briefly, then press **Ctrl+Shift+Esc** and check Task Manager for a nonresponsive app or sustained resource use. Save work where possible and restart if the system responds. |
| 5 | App will not open or keeps crashing | Restart the app and PC, install app updates, and try **Settings > Apps > Installed apps > [app] > Advanced options > Repair** if available. Use **Reset** only if you understand it can remove app data or settings. |
| 6 | App install or uninstall fails | Restart, confirm disk space, and use **Settings > Apps** to uninstall. Use the app publisher's official installer. Do not delete program folders as a substitute for uninstalling. |
| 7 | Windows Update is stuck or fails | Keep the PC powered and online; note the error code. Run the Windows Update troubleshooter in **Get Help** and retry. On a work device, check with IT before removing updates or resetting update components. |
| 8 | No internet connection | Check airplane mode, Wi-Fi toggle, cable, and router. Test another device and reconnect to the network. For work VPN or managed networks, check service status or contact IT. |
| 9 | Connected to Wi-Fi, but no internet | Open a known site, disconnect/reconnect to Wi-Fi, and restart the router only if authorized. Check whether a VPN or captive portal is involved. Avoid network resets on managed devices without IT guidance. |
| 10 | VPN will not connect | Verify internet first, confirm the correct organization profile and credentials, and check date/time. Restart the VPN app. Do not remove certificates or change VPN/security settings yourself. |
| 11 | DNS or website lookup errors | Try another site and another device. If permitted, run `ipconfig /flushdns` in Command Prompt. For company DNS, VPN, or recurring failures, capture the exact message and contact IT. |
| 12 | Bluetooth device will not pair | Ensure Bluetooth is on, the accessory is charged and in pairing mode, and it is not connected to another device. Remove and pair it again only if allowed; check **Settings > Bluetooth & devices**. |
| 13 | No sound or microphone | Select the correct output/input device, check mute and volume, then test in **Settings > System > Sound**. Check app permissions and headset connections. Use the audio troubleshooter in Get Help. |
| 14 | Printer is offline or jobs are stuck | Confirm power, paper, connection, and that the correct printer is selected. Clear only your own stuck job, then restart the printer and PC if safe. On managed printers, contact IT before reinstalling drivers or services. |
| 15 | External monitor is blank or not detected | Check monitor power/input and cable, then press **Win+P** and choose the intended display mode. Reseat the cable or try another port. Update graphics drivers only via Windows Update, the manufacturer, or IT. |
| 16 | Camera is unavailable | Check the physical shutter/switch, select the intended camera in the app, and allow camera access in **Settings > Privacy & security > Camera**. Close other apps that may be using it. |
| 17 | USB drive or accessory is not detected | Try another port and cable, and test the device on another computer if appropriate. Check **Device Manager** for an error. Do not format a drive that may contain needed data. |
| 18 | Low disk space | Review **Settings > System > Storage** and remove known unneeded files or use Storage Sense. Check Recycle Bin and Downloads before deleting. Do not remove unfamiliar system or work files. |
| 19 | Battery drains quickly or device overheats | Check Task Manager for unusually active apps, lower screen brightness, and disconnect unused peripherals. Ensure vents are clear. Stop using and seek support if the battery is swollen, unusually hot, or damaged. |
| 20 | Windows shows a blue screen or restarts unexpectedly | Record the stop code and time, disconnect recently added peripherals, and install approved updates. Repeated crashes, data loss, or a device that cannot start should be escalated; avoid repeated forced shutdowns. |

## Useful built-in checks

- **Get Help:** search for the symptom and run the matching troubleshooter.
- **Windows Security:** review protection status; do not turn protections off to test an unrelated problem.
- **Reliability Monitor:** run `perfmon /rel` to view a timeline of crashes and updates.
- **Event Viewer:** run `eventvwr.msc` to inspect system and application events around the failure time.
- **System file check:** from an elevated Command Prompt, run `sfc /scannow` only when appropriate and allow it to finish. On managed equipment, follow IT guidance.
- **Safe mode / recovery:** use Windows Recovery Environment when normal startup fails; ask IT before changing boot or recovery settings on a managed PC.

## When to escalate

Contact IT or the device vendor for suspected malware, repeated blue screens, a lost or stolen device, BitLocker recovery prompts, failing storage, damaged or swollen batteries, account lockouts, possible data loss, or anything requiring admin credentials or a security-policy change. Share the device name, Windows version, exact error text/code, time first seen, recent changes, and steps already tried.

## Official references

- [Windows troubleshooters](https://support.microsoft.com/en-us/support/get-help/windows-troubleshooters)
- [Windows recovery options](https://support.microsoft.com/en-us/windows/experience/backup-recovery/recovery-options-in-windows)
- [How to get help in Windows](https://support.microsoft.com/en-us/windows/experience/how-to-get-help-in-windows)
