# Filesystem Layout

NextBSD uses an explicit **four-domain layout**. Every system resource lives
under a domain root, so it is always clear who owns a file and whether an OS
upgrade may replace it.

| Domain | Root | Owner and meaning |
|---|---|---|
| **System** | `/System/Library` | Provided by the OS. Treat as immutable — upgrades replace it. |
| **Local** | `/Local/Library` | This machine. Admin-installed, survives OS upgrades. |
| **Network** | `/Network/Library` | Network-shared. On a [directory client](directory-services.md), the server's accounts are mounted here, in `DirectoryServices`. |
| **User** | `~/Library` | Per-user. |

::::{only} html
![Under / are /System, which upgrades replace; /Local, which survives upgrades; /Network, which is network-shared; and the standard BSD paths such as /etc, /usr and /var. Home folders are in /Local/Users, or in /Network/Users for a directory server's accounts, and the Library folder in each is the User domain.](images/diagrams/filesystem-layout-dark.png)
::::

::::{only} latex
![Under / are /System, which upgrades replace; /Local, which survives upgrades; /Network, which is network-shared; and the standard BSD paths such as /etc, /usr and /var. Home folders are in /Local/Users, or in /Network/Users for a directory server's accounts, and the Library folder in each is the User domain.](images/diagrams/filesystem-layout-light.png)
::::

## Not quite Apple's convention

On Darwin, the bare `/Library` *is* the Local domain. NextBSD does not do that.
Every domain has an explicit root, so where Apple would use `/Library`, NextBSD
uses **`/Local/Library`**.

The reason is that a bare `/Library` makes it ambiguous whether something is
OS-owned or admin-owned, which matters when an upgrade decides what it may
overwrite. Keeping `/System` strictly for the OS and `/Local` strictly for the
machine removes the guesswork.

If you are porting instructions written for macOS, the mechanical translation is
`/Library/…` → `/Local/Library/…`.

## Where things actually live

| Path | Used by | Purpose |
|---|---|---|
| `/System/Library/LaunchDaemons/` | launchd (PID 1) | OS daemon plists — scanned **first** |
| `/Local/Library/LaunchDaemons/` | launchd (PID 1) | Third-party daemon plists — scanned **second** |
| `/System/Library/LaunchAgents/` | per-user launchd | OS agent plists, run as each logged-in user |
| `/Local/Library/LaunchAgents/` | per-user launchd | Agent plists for every user on this machine |
| `~/Library/LaunchAgents/` | per-user launchd | A user's own agent plists |
| `/private/var/log/com.apple.launchd/` | launchd (PID 1) | PID 1's own debug, performance and shutdown logs, when enabled |
| `/private/var/log/com.apple.launchd.peruser.<uid>/` | per-user launchd | Each per-user launchd's own logs |
| `/System/Library/Extensions/` | `kextd`, `kextload` | Kernel extensions (drivers) |
| `/dev/ioregistry` | `ioreg`, `libIOKit` | The in-kernel IOKit registry |
| `/Volumes/` | `launchctl`, `diskarbitrationd` | Mount points for disks and removable media. Created at boot by `launchctl` (`root:wheel`, `0755`), managed by `diskarbitrationd`, which makes and removes the mount points inside. See [Disks and Removable Media](disks-and-removable-media.md) |
| `/System/Library/Filesystems/<name>.fs/` | `diskarbitrationd` | One bundle per filesystem it recognises: `msdos`, `ufs`, `cd9660`, `udf`, `exfat`, `ntfs` |
| `/usr/libexec/fsutil` | `diskarbitrationd` | The probe helper each bundle's `<name>.util` links to |
| `/Local/Library/Preferences/SystemConfiguration/autodiskmount.plist` | `diskarbitrationd` | Automount and trust preferences |
| `/var/log/diskarbitrationd.stderr` | `diskarbitrationd` | Its log: `DA-PROBE`, `DA-MOUNT`, `DA-FSTAB`, `DA-CONSOLE` lines |
| `/private/var/vm/` | `swapd`, `dumpon` | Swap files (`swapfile<N>`) and, if you set one up, the crash-dump file. See [Memory, Swap and Crash Dumps](memory-swap-and-crash-dumps.md) |
| `/var/log/swapd.stderr` | `swapd` | Its log: `SWAPD-*` lines |
| `/boot/kernel/kernel` | loader | The kernel |
| `/etc/os-release` | anything asking what OS this is | Name and build stamp |
| `/bin/nextbsd-version` | you | Prints the image build stamp |

## A note on `/boot/kernel`

On stock FreeBSD, `/boot/kernel` holds the kernel plus a tree of `.ko` modules
that `kldload` pulls in on demand. **NextBSD ships no `.ko` tree** — the image
build removes it, so `/boot/kernel` contains only `kernel` itself.

Two consequences worth knowing:

- Anything a driver needs must be **compiled into the kernel**; there is no
  autoload path to fall back on.
- Drivers that *are* separately loadable arrive as **kernel extensions** under
  `/System/Library/Extensions/`, handled by `kextload`/`kextstat`, not `kldload`.

## Standard BSD paths

Everything you expect from a BSD is still where it should be — `/etc`, `/usr`,
`/var`, `/usr/local` for locally installed software. Home directories are
`/Local/Users/<name>`, or `/Network/Users/<name>` for accounts from a directory
server. The four-domain model sits alongside the traditional hierarchy rather
than replacing it.

NextBSD's packages are base packages, so `pkg` installs them under `/usr` and
`/usr/X11`, not `/usr/local`. `/usr/local` is left for software you build or add
yourself. See [Installing Packages](installing-packages.md).

## On ZFS

Installed systems are on [ZFS](zfs.md). The **Local** domain is a dataset of its
own (`NextBSD/Local`), outside the boot environment, so accounts, settings,
home folders and apps in `/Local` survive rolling the system back. The
**System** domain and the rest of the operating system are in the boot
environment and roll back with it.

## See also

- **[Service Management with launchd](service-management-with-launchd.md)** — the two LaunchDaemons directories in practice
- **[Installing Packages](installing-packages.md)** — where `pkg` puts things

See **[User Management](user-management.md)** for what lives in
`/Local/Library/DirectoryServices` and how accounts are created.
