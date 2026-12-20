# NextBSD Documentation

**A BSD whose system plumbing comes from Darwin.** `launchd` is PID 1, services
are `.plist` files, hardware events flow through an in-kernel IOKit registry over
Mach IPC, and the network is configured by `ipconfigd` talking to `configd` — all
on a FreeBSD-derived kernel that reports `NextBSD` for `uname -s`.

New here? Start with [Getting NextBSD](getting-nextbsd.md), then
[Finding your way around](apps/desktop-basics.md).

![The NextBSD desktop, with the Welcome window open and the Dock at the right edge](images/welcome.png)

These pages describe one release of NextBSD. Each release has its own
documentation, and the same pages are available as a PDF.

```{toctree}
:maxdepth: 1
:caption: Getting NextBSD

getting-nextbsd
system-requirements
getting-started
apple-silicon-mac-utm-guide
```

```{toctree}
:maxdepth: 1
:caption: Installing

installing-nextbsd
raspberry-pi-5
zfs
```

```{toctree}
:maxdepth: 1
:caption: Updating

updates-and-boot-environments
rewind
installing-packages
```

```{toctree}
:maxdepth: 1
:caption: The desktop

apps/desktop-basics
apps/workspace
desktop-and-workspace
wireless-networking
bluetooth
power-management
boot-screen
```

```{toctree}
:maxdepth: 1
:caption: Apps

apps/software
browser
apps/update
apps/installer
apps/terminal
apps/textedit
apps/preview
apps/video
apps/webcam
apps/screenshot
apps/scanner
apps/server
apps/xlibre
running-linux-applications
running-freebsd-applications
```

```{toctree}
:maxdepth: 1
:caption: Settings

apps/bluetooth
apps/date-and-time
apps/displays
apps/energy
apps/keyboard
apps/language-and-region
apps/mouse
apps/network
apps/printers
apps/sound
apps/trackpad
apps/users-and-login
```

```{toctree}
:maxdepth: 1
:caption: Hardware

hardware-support
```

```{toctree}
:maxdepth: 1
:caption: For administrators

server
serveradmin
user-management
directory-services
network-configuration
setting-the-hostname
advertising-services-with-bonjour
disks-and-removable-media
service-management-with-launchd
memory-swap-and-crash-dumps
filesystem-layout
command-reference
```

```{toctree}
:maxdepth: 1
:caption: This release

release-notes
```

```{toctree}
:maxdepth: 1
:caption: For developers

how-nextbsd-differs
project-repositories
contributing
licences
```
