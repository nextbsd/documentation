# Updates and Boot Environments

On a ZFS install, NextBSD keeps each version of the system in its own **boot environment**: a complete, bootable copy of everything packages install. An update goes into a new boot environment and the system you're using isn't touched, so going back is a restart into the earlier one. Accounts, home folders, apps, settings and logs live outside the boot environments and are the same whichever version you start.

This page covers how updates, rollbacks, Update.app, `pkg upgrade` and the startup keys work together.

## What a boot environment holds

| Goes back with the version | Shared by every version |
|---|---|
| `/System`, `/usr`, `/bin`, `/sbin`, `/boot` (the kernel and its extensions), `/private/etc`, the package database, and everything packages install | `/Local`: accounts, network settings, home folders, apps installed for everyone<br>`/root`, `/private/tmp`, `/private/var/log`, `/private/var/tmp`<br>Jails, in `/usr/local/jails`<br>FreeBSD applications, in `/compat/freebsd` |

::::{only} html
![The NextBSD pool after an update from 27.0.0-192 to 27.0.0-193. Each version has its own boot environment under NextBSD/ROOT, which rolls back with the system. /Local, /root, the logs, the temporary folders and jails are shared by both versions and do not roll back.](images/diagrams/zfs-pool-dark.png)
::::

::::{only} latex
![The NextBSD pool after an update from 27.0.0-192 to 27.0.0-193. Each version has its own boot environment under NextBSD/ROOT, which rolls back with the system. /Local, /root, the logs, the temporary folders and jails are shared by both versions and do not roll back.](images/diagrams/zfs-pool-light.png)
::::

See [ZFS](zfs.md) for the datasets. A UFS install has no boot environments: it updates in place and can't go back.

## Names

A boot environment is named after the version and build it holds:

```
NextBSD/ROOT/27.0.0-192
```

These are the same numbers `uname` and the ISO's file name show. If the name is already taken (the same build installed twice, or a name someone chose by hand), the new boot environment gets `-2`, `-3` and so on: `27.0.0-192-2`.

- **The installer** names the first one this way ([nextbsd-userland#674](https://github.com/nextbsd/nextbsd-userland/issues/674)). Installs made before that change call it `default`, which keeps working.
- **Install-over** (the installer's upgrade mode) already writes a new boot environment named after the build. Installs before #674 used the form `NextBSD-27.0.0-187`.
- **Update.app and `pkg upgrade`** use the same names: the new boot environment is named after the version installed into it.

### Boot environments you make yourself

You can make your own with any name, for example `bectl create test`. NextBSD shows it but never manages it:

- **Shown by name:** Installed Versions and the Startup Manager list it under its own name.
- **Never removed automatically:** "Keep the last 3" only counts and removes boot environments named after a build.
- **Updating from it:** an update made while you're running `test` is cloned from `test`, so your changes carry into the new version, which is still named after its build.

## How an update installs

On a ZFS install, Update.app installs every update into a new boot environment:

1. **Copy:** clone the running system (`bectl create 27.0.0-193`). A clone starts out almost empty, because it shares everything unchanged with the original.
2. **Mount** the clone.
3. **Install:** upgrade the packages inside it (`pkg -r <mounted clone> upgrade`). The running system isn't touched.
4. **Boot loader:** update it on the EFI system partition, from the new version.
5. **Activate:** make the clone the one that starts next (`bectl activate 27.0.0-193`).
6. **Restart** into the new version when you're ready. Until then you keep working in the old one.

::::{only} html
![The running version, 27.0.0-192, is cloned; the packages are upgraded inside the clone, the boot loader is updated, and the clone is named 27.0.0-193 and set to start next. If it fails, the clone is removed. After a restart 27.0.0-193 is running, and another restart goes back to 27.0.0-192.](images/diagrams/update-steps-dark.png)
::::

::::{only} latex
![The running version, 27.0.0-192, is cloned; the packages are upgraded inside the clone, the boot loader is updated, and the clone is named 27.0.0-193 and set to start next. If it fails, the clone is removed. After a restart 27.0.0-193 is running, and another restart goes back to 27.0.0-192.](images/diagrams/update-steps-light.png)
::::

If anything fails, Update removes the incomplete clone and nothing else has changed. After a successful update it removes the oldest versions beyond the number you keep (three unless you change it).

Behind both Update.app and `pkg upgrade` is one command, `/usr/libexec/nextbsd/bootenv-update`, with four verbs:

| Verb | Does |
|---|---|
| `check` | Does `/` live in a ZFS boot environment? |
| `begin` | Clone the running system and mount the clone. |
| `commit` | Name the clone after its version, copy its loader to the EFI partition, make it start next, and remove old versions. |
| `abort` | Remove the clone. |

How many versions are kept is `keep=N` in `/Local/Library/Preferences/org.nextbsd.bootenv-update.conf`.

On a UFS install, Update installs over the running system.

## `pkg upgrade`

`pkg upgrade` from Terminal follows the same rule. **If anything from the NextBSD repository would change, the whole upgrade goes into a new boot environment**, the way Update.app does it, and pkg finishes with:

```
NextBSD 27.0.0-193 is installed. Restart to start it.
```

- **Everything goes in the new boot environment**, including packages from other repositories. Third-party packages are part of the boot environment too. Upgrading them in place after the clone was taken would leave the new version without those upgrades.
- **Upgrades that touch only other repositories** (FreeBSD ports, your own repository) happen in place, as they do now.
- **UFS installs** always upgrade in place.

Update.app and `pkg upgrade` use the same engine, so they behave the same way. pkg's prompt, progress and package scripts run inside the new boot environment (`pkg -r <clone> upgrade`). Answering no, ^C, or a failure removes it again. To upgrade in place anyway, set `NEXTBSD_PKG_IN_PLACE=1`.

## Channels

A computer gets its updates from one channel:

| Channel | What it is |
|---|---|
| **Beta** | The Public Beta: tested builds, updated now and then. |
| **Continuous** | Every build, as changes land. Newer, and it may break. |

A channel is listed once it has been published for your computer's architecture. NextBSD 27.0 has Beta and Continuous.

To switch, choose the channel in Update.app, then check for updates and install as usual. On a server, or from Terminal:

```sh
serveradmin update channel        # the channels, and this computer's
serveradmin update channel beta   # switch
serveradmin update check
serveradmin update install
serveradmin update restart
```

Switching installs the other channel's build into a new boot environment, like any update. If that build is **earlier** than the one you're running, it's installed anyway. The version you left stays in Startup Manager, so you can go back to it.

The choice is the link `/private/etc/pkg/NextBSD.conf`, pointing at one of the files in `/private/etc/pkg/channels/`. Updates never change it.

## What happens to your settings files

**An update replaces the system's own files. It adds any other settings file only if it's missing, and never changes one that's there.**

| Files | On an update |
|---|---|
| `/boot/loader.conf.d/nextbsd.conf`, `/etc/fonts`, `/etc/pkg.conf`, `/etc/gettytab`, `/etc/ld-elf.so.conf`, `/etc/netconfig`, `/etc/rpc`, `/usr/share/skel` | Replaced |
| `/etc/ssh/sshd_config`, `/etc/sudoers`, `/etc/pam.d`, `/etc/sysctl.conf`, `/etc/zshrc`, `/etc/cups` and the other files you can edit | Kept. One that's missing is added |
| Accounts, groups, `/etc/hosts`, `/etc/fstab` | Never touched |

To change something the system's files set, use the file meant for it:

- **Boot settings:** `/boot/loader.conf.local`. `nextbsd.conf` is read after `/boot/loader.conf`, so it wins over settings you put there.
- **Fonts:** `/etc/fonts/local.conf`. A rule you remove from `/etc/fonts/conf.d` comes back with an update.

If you edited one of the replaced files before updates began replacing them, your copy is kept beside it, with `.pkgsave` added to the name.

The current versions of the files you can edit are in `/usr/share/nextbsd/defaults`, to compare with yours.

### Security certificates

Every update refreshes the list of certificate authorities the computer trusts. To add or block one so that it stays that way, put its certificate file (PEM) in one of these folders, making the folder if it isn't there:

| To | Folder |
|---|---|
| Trust it | `/usr/local/share/certs/trusted` |
| Block it | `/usr/local/share/certs/untrusted` |

Then run:

```sh
sudo certctl rehash
```

`certctl trust` and `certctl untrust` on their own last only until the next update.

## Going back

### In Update.app

**Update → Installed Versions** lists every boot environment with its size. They are marked **Running** and **Starts next**.

::::{only} html
![Installed Versions in Update: 27.0.0-277 is running; 27.0.0-276 and 27.0.0-275 each have Restart Into and Remove buttons](images/installed-versions-dark.png)
::::

::::{only} latex
![Installed Versions in Update: 27.0.0-277 is running; 27.0.0-276 and 27.0.0-275 each have Restart Into and Remove buttons](images/installed-versions-light.png)
::::

- **Restart Into…** makes that version the one that starts, then restarts. Apps and system files go back to that version; your accounts, files and settings stay as they are. The newer version stays installed, and you can return to it the same way.
- **Remove…** deletes a version (`bectl destroy`). It isn't offered for the running version or the one that starts next.
- **Keep the last _N_ most recent versions** (2, 3, 5 or 10) sets how many Update keeps after an update.

If you start an earlier version, Update says so and offers to restart into the newest. It doesn't offer the newest as an update again while you're on an earlier one.

### At startup

| Hold from power-on | Starts |
|---|---|
| ⌥ Option | The **Startup Manager**: every installed version. ← → to choose, Return to start. Other disks aren't listed yet. |
| ⌘V (or V) | Verbose boot: the text console |
| ⌘S (or S) | Single-user |
| Esc | The text boot loader, stopped at its `OK` prompt |

On a PC keyboard, ⌘ is the Windows key. A version picked in the Startup Manager starts **once**; the next restart starts the usual one again.

With more than one version installed, **every** start shows the Startup Manager for 3 seconds, counting down ("Starting 27.0.0-193 in 2 seconds. Press any key to choose."), then starts the usual version; any key stops the count. `nextbsd_startup_delay` in `/boot/loader.conf` changes the seconds; `0` (or `NO`) shows only the logo. Holding Option opens it without the countdown. To change which version starts every time, use Installed Versions. In the Startup Manager, V and S add verbose or single-user to that one start.

![The Startup Manager: a disk icon for each installed version, with 27.0.0-277 chosen, and the V and S options below](images/startup-manager.png)

Option is a modifier on its own, so the loader can only see it when the computer's firmware reports held modifier keys. At the prompt (hold Esc while starting, or press a key during a serial console's countdown):

```
OK bootenv                   list the installed versions
OK bootenv 27.0.0-191        start one, once
OK boot -r                   the Startup Manager (a numbered list without a framebuffer)
OK boot -v                   verbose
OK boot -s                   single-user
```

## Doing it by hand

Update and `pkg upgrade` do this for you. Before another risky change, such as editing files in `/private/etc`, keep a copy of the system you're running:

```sh
bectl create before-upgrade       # a copy of the running system
```

If the system misbehaves afterwards, go back:

```sh
bectl activate before-upgrade     # start the copy from now on
shutdown -r now
```

Or start it once: `bectl activate -t before-upgrade`, and the restart after that goes back to the current one.

Other commands:

```sh
bectl list                        # N = running now, R = starts on restart
bectl mount 27.0.0-191 /mnt       # look inside one without starting it
bectl destroy before-upgrade      # remove one you no longer need
```

**On a Raspberry Pi** installed on a USB disk, the kernel isn't part of the boot environment, so going back restores everything except the kernel. On NVMe and SD it is, as on a PC. See [ZFS](zfs.md#how-it-boots).

## Known gaps

- **Settings in `/private/etc` go back with the version.** Joining a directory server (`dsjoin`) writes the `/Network` line in `/etc/fstab` and the time source in `/etc/ntp.conf`. Going back to a version from before the join drops those lines, while the binding in `/Local` stays, leaving the machine half joined. Moving the join into `/Local/Library` is planned (E31 phase 2, [nextbsd#600](https://github.com/nextbsd/nextbsd/issues/600)). Other hand edits under `/etc` (sudoers, pkg repositories) also go back with the version.
- **Older names:** `default`, and install-over's `NextBSD-27.0.0-187` form, count as Update's own, so cleanup removes them once they're older than the versions kept.

## Space

A new boot environment starts almost empty, because it shares unchanged files with the one it was cloned from. Each update replaces most packages, though, so after a few updates each one holds about a full system: about 700 MB for a Desktop, on disk. Keeping three costs about 2 GB. `bectl list` shows each one's space. Removing old ones in Installed Versions, or with `bectl destroy`, gives it back.

## See also

- [ZFS](zfs.md): the pool, the datasets, and copying a system to another disk
- [Installing Packages](installing-packages.md): repositories and `pkg`
- [Boot Screen](boot-screen.md): the splash, and booting verbose or single-user
- [Update](apps/update.md): the app, step by step
