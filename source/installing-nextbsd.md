# Installing NextBSD

Start the computer from a NextBSD image ([Getting NextBSD](getting-nextbsd.md)). You can try the system first: nothing is written to your disk until you install.

**Installing erases the whole disk you choose.** Copy anything you want to keep to another disk first. You need a disk of at least 32 GB.

## On the Desktop

Open **Installer** in Applications. It asks for a disk, an administrator approves erasing it, and Installer does the rest in a few minutes. There is nothing else to choose.

::::{only} html
![Installer, Choose a disk: an empty 69 GB disk is selected, and the disk in use is marked This is the current system](images/installer-disk-dark.png)
::::

::::{only} latex
![Installer, Choose a disk: an empty 69 GB disk is selected, and the disk in use is marked This is the current system](images/installer-disk-light.png)
::::

When it says **NextBSD is installed**, click **Shut Down**, remove the USB stick or card, and turn the computer on again.

[Installer](apps/installer.md) goes through each step, with what to do if something goes wrong.

## On the Server

```sh
sudo nextbsd-installer
```

It is driven from the keyboard, and the keys each screen uses are listed along the bottom. There are four screens:

| Screen | What it does |
|---|---|
| **Install Mode** | Press Enter for **Install**. **Shell** goes back to the prompt. |
| **Select Install Disk** | Choose the disk with the arrow keys. **Enter erases that disk and starts installing at once**; Esc goes back. |
| **Installing NextBSD** | Progress. Partitioning, the ZFS pool and datasets, the file copy, boot code. |
| **Installation Complete** | Reboot or shut down. |

![The text installer, Select Install Disk: one 40 GB disk, vtbd0, is selected, and a line says Enter erases the disk and installs NextBSD onto it](images/server-installer-disk.png)

![The text installer, Installing NextBSD: copying the system, 33% done](images/server-installer-progress.png)

On the last screen, press Tab to choose **Shut Down**, then Enter. Remove the
install media before you turn the computer on again; otherwise it starts from the media.

It doesn't ask for a hostname, an account or a time zone. Set those afterwards; see [After installing](#after-installing).

## How it works

Both installers do the same work.

Worth knowing, because it explains why the install is unusually forgiving:

The installer **clones the running system** onto the target, onto a **ZFS**
pool called `NextBSD`, with a boot environment for the system and separate
datasets for accounts, home folders, apps and logs; see [ZFS](zfs.md). The install
media stay UFS; only the installed system is ZFS, on PCs and on the Raspberry
Pi alike. The loader boots the boot environment the pool's `bootfs` names (on the
Pi too, through U-Boot), so nothing names the root by device node and no
`/etc/fstab` is needed.

So the install is **disk-path agnostic** — `ada0`, `nvd0` and `vtbd0` all work
with no edits, and moving the disk to a different controller does not break
booting.

There is **no swap**; see [Memory, Swap and Crash Dumps](memory-swap-and-crash-dumps.md).

The dangerous work — partitioning, the pool, the clone, boot code and ESP setup —
lives in auditable `/bin/sh` scripts that the UI runs and monitors, not in the
binary itself.

## After installing

The Desktop opens, or the console logs you in, as `admin`, as on the live image.

![The Server's console after its first start from the disk: Welcome to NextBSD!, the version and storage, and the admin prompt](images/server-first-start.png)

Over SSH, if your network reaches the computer:

```sh
ssh admin@<hostname>
```

Use `sudo` from there for anything that needs root.

To see the hostname, run `hostname` at the console. To change it, see
[Setting the Hostname](setting-the-hostname.md).

### Setting the time zone on the Server

```sh
sudo tzsetup
```

Choose a region, then a city in your time zone, and press Enter to apply it. Esc
goes back a step. The clock itself is set from the network. On the Desktop, use
[Date & Time](apps/date-and-time.md) instead.

![tzsetup, the first step: a list of regions, with Europe selected](images/tzsetup-region.png)

![tzsetup, the second step: the cities in Europe, each with its country](images/tzsetup-city.png)

![tzsetup, the last step: Confirm shows the chosen time zone, Europe/Andorra; Enter applies it and Esc goes back](images/tzsetup-confirm.png)

### What to do next

- **[Updates and Boot Environments](updates-and-boot-environments.md)** — keep it up to date, and go back if an update goes wrong
- **[Software](apps/software.md)** — find and install apps
- **[Installing Packages](installing-packages.md)** — NextBSD's own optional packages
- **[Command Reference](command-reference.md)** — what to try first
- **[Service Management with launchd](service-management-with-launchd.md)** — enabling services
