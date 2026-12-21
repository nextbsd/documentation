# Release Notes

**NextBSD 27.0 is a public beta.** Try it on a computer you can spare, or in a virtual machine, and keep copies of anything you care about.

Work on it began on 11 May 2026. After just over seven months, about 4,400 commits and 2,000 merged pull requests, 43 epics and over 980 tickets are complete for this release.

## What's in 27.0

**The system**

- Darwin's system layer on a FreeBSD 15.1 kernel: launchd, configd, IOKit, notifyd, syslog and Bonjour.
- Drivers load by themselves, as kernel extensions. There is nothing to configure. See [Hardware Support](hardware-support.md).
- It runs on 64-bit Intel and AMD PCs, the Raspberry Pi 5 family, and in virtual machines.

**The desktop**

- A complete desktop that can look and work like NeXTSTEP, a Mac or Windows, in Dark or Light. See [Desktop and Workspace](desktop-and-workspace.md).
- Settings for displays, network, Bluetooth, sound, printers, power and accounts, and Help in every app.
- **Software**, to find and install apps, and a web **Browser** to install from it.
- Linux programs, FreeBSD programs and X programs run beside NextBSD's own.

**Updating**

- Installs on ZFS. Each update goes in its own boot environment, so you can restart into an earlier version. See [Updates and Boot Environments](updates-and-boot-environments.md).
- [Rewind](rewind.md), to get back earlier versions of your files.
- Two update channels, the **Public Beta** and **Continuous**. A computer follows the one it was installed from, and you can switch in Update.app or with `serveradmin update channel`. See [Channels](updates-and-boot-environments.md#channels).

**For administrators**

- **Server** looks after every NextBSD computer on your network from one window: accounts, updates, storage, jails and crash dumps. See [Managing Computers with Server](server.md).
- Accounts and home folders shared between computers. See [Directory Services](directory-services.md).

## Known issues

**Installing and starting**

- Rarely, the installer stops with "Operation not permitted" just after partitioning. Starting it again worked ([#944](https://github.com/nextbsd/nextbsd/issues/944)).
- The image doesn't start from Ventoy or over the network (PXE). Write it to a USB stick directly ([#288](https://github.com/nextbsd/nextbsd/issues/288)).
- Installing large packages while running from the live image can use up the memory. Install to a disk first ([#326](https://github.com/nextbsd/nextbsd/issues/326)).

**WLAN**

- The radio always follows the rules for the United States, so it can't see channels 12 and 13 ([#923](https://github.com/nextbsd/nextbsd/issues/923)).
- A fixed address set for a WLAN network is ignored; it keeps using DHCP ([#949](https://github.com/nextbsd/nextbsd/issues/949)).

**Raspberry Pi 5 family**

- WLAN is sometimes missing after a restart. Turn the Pi off and on again ([#985](https://github.com/nextbsd/nextbsd/issues/985)).
- Some fast SD cards run at their slower speed, about 24 MB/s ([#981](https://github.com/nextbsd/nextbsd/issues/981)).
- Using a USB camera can disconnect the camera and mouse ([#948](https://github.com/nextbsd/nextbsd/issues/948)).

**Displays and power**

- On one PC with an NVIDIA card, the screen can stay black after display sleep ([#972](https://github.com/nextbsd/nextbsd/issues/972)), and the computer doesn't wake from sleep ([#968](https://github.com/nextbsd/nextbsd/issues/968)).

**Apps**

- Google Meet can't start or join a meeting in Browser ([#896](https://github.com/nextbsd/nextbsd/issues/896)).
- A Linux program that starts a FreeBSD program from inside `/compat/linux` restarts the computer ([#970](https://github.com/nextbsd/nextbsd/issues/970)).

**Not in 27.0**

- There is no swap unless you turn it on. See [Memory, Swap and Crash Dumps](memory-swap-and-crash-dumps.md).
- There is no Safe Boot or Recovery at startup.

The [issue list](https://github.com/nextbsd/nextbsd/issues) has everything that is open.
