# ZFS

NextBSD installs onto **ZFS**. The installer (Installer.app, or the text installer on the live media) puts every new install on a ZFS pool, on PCs (amd64 and arm64) and on the Raspberry Pi 5 family. There is nothing to choose: the screens are the same as before. The install media themselves (the live ISOs and the Raspberry Pi image) still use UFS; only the installed system is ZFS.

ZFS is FreeBSD's own OpenZFS, compiled into the NextBSD kernel, so nothing has to be loaded at boot. `zfs`, `zpool` and `bectl` are in the base system.

## The pool and its datasets

The pool is called **`NextBSD`**. Everything the operating system installs lives in a **boot environment** under `NextBSD/ROOT`; the things people and admins create live in datasets of their own, shared by every boot environment.

Here is a pool after an upgrade from build 192 to build 193:

::::{only} html
![The NextBSD pool. The boot environments under NextBSD/ROOT hold the system and roll back with it; the loader boots the one named by the bootfs property. /Local, /root, /private/var/log, /private/tmp, /private/var/tmp and, once you make a jail, /usr/local/jails are separate datasets, shared by every boot environment, and do not roll back.](images/diagrams/zfs-pool-dark.png)
::::

::::{only} latex
![The NextBSD pool. The boot environments under NextBSD/ROOT hold the system and roll back with it; the loader boots the one named by the bootfs property. /Local, /root, /private/var/log, /private/tmp, /private/var/tmp and, once you make a jail, /usr/local/jails are separate datasets, shared by every boot environment, and do not roll back.](images/diagrams/zfs-pool-light.png)
::::

| Dataset | Mounted at | Rolls back with the system? |
|---|---|---|
| `NextBSD/ROOT/27.0.0-192` | `/` | Yes: this is the boot environment, named after the version and build in it (`default` on installs made before [nextbsd-userland#674](https://github.com/nextbsd/nextbsd-userland/issues/674)). `/System`, `/usr`, `/bin`, `/boot`, `/private/etc`, `/private/var/db` (the package database) and everything else packages install. |
| `NextBSD/Local` | `/Local` | No. Accounts and groups (`/Local/Library/DirectoryServices`), network settings, the display arrangement, home folders (`/Local/Users`) and apps installed for everyone (`/Local/Applications`). |
| `NextBSD/root` | `/root` | No. Root's home folder. |
| `NextBSD/private/tmp` | `/private/tmp` (`/tmp`) | No. `setuid=off`. |
| `NextBSD/private/var/log` | `/private/var/log` | No. Logs keep their history across a rollback. `exec=off`, `setuid=off`. |
| `NextBSD/private/var/tmp` | `/private/var/tmp` | No. `setuid=off`. |

Some datasets are made later, when you need them. They're shared by every boot environment too, so none of them rolls back with the system:

| Dataset | Mounted at | Made by |
|---|---|---|
| `NextBSD/Local/Users/<name>` | `/Local/Users/<name>` | Adding an account. Each home folder is its own dataset, which is what [Rewind](rewind.md) takes snapshots of. |
| `NextBSD/jails/base` and `NextBSD/jails/containers/<name>` | `/usr/local/jails/base` and `/usr/local/jails/containers/<name>` | Server, when you first use jails and for each jail you make. See [Managing Computers with Server](server.md). |
| `NextBSD/compat/freebsd` | `/compat/freebsd` | `nextbsd-freebsd-bootstrap`. See [Running FreeBSD Applications](running-freebsd-applications.md). |

The pool uses `compression=lz4`, `atime=off`, `autotrim=on` and 4K sectors (`ashift=12`).

```sh
zpool list                 # the pool
zfs list -o name,mountpoint,used    # the datasets
```

## How it boots

::::{only} html
![A PC's disk has three GPT partitions: BIOS boot code, 512 KB, with gptzfsboot; the EFI system partition, 260 MB, with loader.efi; and the NextBSD pool on the rest. A BIOS computer starts from the first and a UEFI computer from the second, and both start the boot environment that bootfs names.](images/diagrams/boot-disk-pc-dark.png)
::::

::::{only} latex
![A PC's disk has three GPT partitions: BIOS boot code, 512 KB, with gptzfsboot; the EFI system partition, 260 MB, with loader.efi; and the NextBSD pool on the rest. A BIOS computer starts from the first and a UEFI computer from the second, and both start the boot environment that bootfs names.](images/diagrams/boot-disk-pc-light.png)
::::

::::{only} html
![A Raspberry Pi's disk has a 100 MB FAT boot partition and the NextBSD pool. The Pi's firmware reads config.txt on the FAT partition, which starts U-Boot, which starts loader.efi, which starts the kernel in the boot environment. On a USB disk the kernel is on the FAT partition instead.](images/diagrams/boot-disk-rpi-dark.png)
::::

::::{only} latex
![A Raspberry Pi's disk has a 100 MB FAT boot partition and the NextBSD pool. The Pi's firmware reads config.txt on the FAT partition, which starts U-Boot, which starts loader.efi, which starts the kernel in the boot environment. On a USB disk the kernel is on the FAT partition instead.](images/diagrams/boot-disk-rpi-light.png)
::::

- **PCs:** the disk has three GPT partitions: BIOS boot code (`gptzfsboot`), the EFI system partition (`loader.efi`) and the pool. The loader boots whatever boot environment the pool's `bootfs` property names, so nothing in `/boot/loader.conf` names the root and switching boot environments needs no edits.
- **Raspberry Pi 5 family:** the Pi's firmware can only read FAT, so the disk keeps a small FAT boot partition, and the pool sits on the second partition. The firmware starts U-Boot from the FAT partition, U-Boot starts `loader.efi`, and from there it is the same as on a PC: the kernel is in the boot environment, so updates and going back include it. A system installed **on a USB disk** is different, because U-Boot can't read USB on a Pi 5: its kernel stays on the FAT partition, outside the boot environment, and `cmdline.txt` there names the root.
- **At every boot**, launchd's boot pass makes `/` read-write (no `fsck` on ZFS), mounts every dataset (`zfs mount -a`) before anything reads `/Local`, shares any datasets marked for NFS (`zfs share -a`), imports other pools listed in `/etc/zfs/zpool.cache`, and sets the **host ID** (`kern.hostid`) from `/etc/hostid`, creating it on first boot.

## Boot environments

A boot environment is a complete, bootable copy of the system. Because the shared datasets live outside it, going back to an earlier boot environment undoes system and package changes without touching accounts, home folders, apps, settings or logs.

```sh
bectl list                        # boot environments; N = active now, R = on reboot
bectl create before-change        # a copy of the running system
bectl activate before-change      # boot it next time
bectl destroy before-change
```

**Installing over an existing ZFS install** (the installer's upgrade mode) writes the new system into a **new** boot environment named after the build, for example `27.0.0-193` (`NextBSD-27.0.0-187` before [nextbsd-userland#674](https://github.com/nextbsd/nextbsd-userland/issues/674)), makes it the one that boots, and leaves the old one in place. Accounts, home folders, apps, settings, the host ID and the SSH host keys carry over.

How updates, `pkg upgrade`, Update.app and the startup keys use boot environments, and how to go back to an earlier version, is on [Updates and Boot Environments](updates-and-boot-environments.md).

## Copying a system to another disk

On an installed system, Installer.app can copy the running system to another disk. On ZFS the copy gets a pool named **`NextBSD-xxxx`** (random hex), never `NextBSD`: the kernel finds its root pool by name, so two attached disks must not share one.

- **From a ZFS system**, the copy is made from a snapshot with `zfs send` / `zfs receive`, so it's consistent while you keep working.
- **From a UFS system** (installs made before ZFS), the copy is made file by file into the new datasets. This is how an existing UFS install moves to ZFS without reinstalling.
- The copy is its own machine: it gets new SSH host keys, a new host ID and machine ID, and no DHCP leases, display arrangement or pool cache from the original. Accounts, apps and settings come along.

## Memory

ZFS caches file data in memory (the ARC). NextBSD keeps **FreeBSD's defaults**: the cache can grow into memory that is otherwise free (up to RAM minus 1 GB) and gives it back when programs need it. That's why `top` can show little free memory on a ZFS system; it's normal. Whether NextBSD should change any ZFS defaults is an open question ([nextbsd#691](https://github.com/nextbsd/nextbsd/issues/691)); for now nothing is tuned.

NextBSD runs **without swap**: see [Memory, Swap and Crash Dumps](memory-swap-and-crash-dumps.md).

## Directory services

With `/Local` as one dataset, a ZFS machine can be a directory server or client exactly as before: `dspromote`'s check that the accounts and home folders are on `/Local`'s file system passes, and `/Local` is exported over NFS as it is on UFS. See [Directory Services](directory-services.md).

## See also

- [Updates and Boot Environments](updates-and-boot-environments.md)
- [Installing NextBSD](installing-nextbsd.md)
- [Filesystem Layout](filesystem-layout.md)
- [Disks and Removable Media](disks-and-removable-media.md)
- [Memory, Swap and Crash Dumps](memory-swap-and-crash-dumps.md)
