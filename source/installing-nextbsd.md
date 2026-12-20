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

It is driven from the keyboard: arrow keys to move, Enter to confirm. It steps through
five screens:

| Screen | What it asks |
|---|---|
| **Mode** | How to install. Press Enter for the default. |
| **Disk** | Which disk to install to. Pick it, press Enter. |
| **Account** | Root password and hostname. |
| **Install** | Progress. Partitioning, the ZFS pool and datasets, the file copy, boot code. |
| **Finish** | Reboot or shut down. |

On the Finish screen, use the arrow keys to choose **Shut Down**, then eject the
install media before powering back on — otherwise you boot the installer again.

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
Over SSH, if your network reaches the computer:

```sh
ssh admin@<hostname>
```

Use `sudo` from there for anything that needs root.

Substitute the hostname you set during install. If you have forgotten it, run
`hostname` at the console.

Then:

- **[Updates and Boot Environments](updates-and-boot-environments.md)** — keep it up to date, and go back if an update goes wrong
- **[Software](apps/software.md)** — find and install apps
- **[Installing Packages](installing-packages.md)** — NextBSD's own optional packages
- **[Command Reference](command-reference.md)** — what to try first
- **[Service Management with launchd](service-management-with-launchd.md)** — enabling services
