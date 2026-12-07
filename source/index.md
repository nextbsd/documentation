# NextBSD Documentation

**A BSD whose system plumbing comes from Darwin.** `launchd` is PID 1, services
are `.plist` files, hardware events flow through an in-kernel IOKit registry over
Mach IPC, and the network is configured by `ipconfigd` talking to `configd` — all
on a FreeBSD-derived kernel that reports `NextBSD` for `uname -s`.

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
installing-gershwin-desktop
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

desktop-and-workspace
wireless-networking
bluetooth
power-management
boot-screen
running-linux-applications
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
