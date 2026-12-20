# Rewind

Rewind brings back earlier versions of the files in your home folder, from ZFS snapshots. It works the same for a network account as for a local one.

## Your home is a dataset

On a ZFS install every home folder is a dataset of its own, `<pool>/Local/Users/<name>`. That's what lets it have snapshots (and a quota). For a local account the dataset is on your computer; for a network account it's on the directory server, and your computer reaches it over NFS.

- New accounts get one from `createhomedir` (Users & Login, `adduser`, first-boot setup).
- The installer makes one for each home it copies from the live CD, before copying.
- A home made before that is a plain folder; Snapshots and Rewind say so. An administrator converts it with `homedataset <name>` on the machine that holds it (see [Converting an older home](#converting-an-older-home)).

## Snapshots

The buttons are in File Viewer's toolbar: the camera is **Snapshots**, and the clock beside it is **Rewind**.

::::{only} html
![The top of a File Viewer window: the camera button is Snapshots and the clock button beside it is Rewind](images/file-viewer-toolbar-dark.png)
::::

::::{only} latex
![The top of a File Viewer window: the camera button is Snapshots and the clock button beside it is Rewind](images/file-viewer-toolbar-light.png)
::::

In File Viewer, in your home folder, the **Snapshots** button (a camera, after Icons) opens the schedule:

- **Snapshots: On** and what's kept now.
- **How often:** every 15 minutes, hour, day or week (and when, for day and week).
- **Keep for:** 1 week to 3 months. Older ones are removed automatically.
- **After 2 days, keep one a day.**
- **Take one before each system update** (Update.app and `pkg upgrade` take it before installing).
- **When space runs low, remove the oldest** (at 90% full).

::::{only} html
![The Snapshots panel: snapshots on, every hour, kept for two weeks, with the options below and the Take Snapshot Now and Save Schedule buttons](images/snapshots-schedule-dark.png)
::::

::::{only} latex
![The Snapshots panel: snapshots on, every hour, kept for two weeks, with the options below and the Take Snapshot Now and Save Schedule buttons](images/snapshots-schedule-light.png)
::::

**Save Schedule** keeps it; **Take Snapshot Now** asks for one at once and closes.

The schedule is a file in your own home (`~/Library/Rewind/Schedule`), so it follows you to any computer. Snapshots are taken by `/usr/libexec/nextbsd/rewind`, which launchd runs every minute (`org.nextbsd.rewind`) on the machine that holds the home: your computer for a local account, the directory server for a network one. A request from File Viewer is taken within a minute.

Snapshots are named `rewind-YYYYMMDD-HHMMSS`.

## Rewind

The **Rewind** button (a clock turning back) shows the folder you're in as it was:

::::{only} html
![Rewind: the Documents folder as it was at 11:00, with two files marked Removed since, older versions stacked behind it, and the timeline at the right](images/rewind-dark.png)
::::

::::{only} latex
![Rewind: the Documents folder as it was at 11:00, with two files marked Removed since, older versions stacked behind it, and the timeline at the right](images/rewind-light.png)
::::

- A timeline at the right lists **Now** and each snapshot, with the older ones above. The ↑ and ↓ keys move through it.
- The window in front shows that version of the folder; browse into it as usual. The title says which time it is, and the older versions are stacked behind it.
- Files that have gone or changed since then are marked **Removed since** or **Changed since**. **Show only changes** hides the rest.
- **Restore** copies the selected items, or the whole folder if nothing is selected, back into the folder as it is now. A name that's already there asks Keep Both, Skip or Replace, and Edit → Undo works.
- **Cancel**, or the Esc key, goes back to the folder as it is now.

It reads the snapshots through the home's `.zfs/snapshot` directory, which NFS shows too, so a network account rewinds the same way.

## Converting an older home

On the machine that holds the home (the directory server for network accounts), as root, with the person logged out everywhere:

```sh
homedataset -n admin      # what it would do
homedataset admin         # do it
homedataset -a            # every plain-folder home here
```

It copies the home into a new dataset (owners, modes, flags and ACLs kept), checks the copy, then moves the folder aside to `/Local/.homedataset/<name>-<time>` (root's only) and puts the dataset in its place. Nothing is deleted; remove the old folder once the person has checked their files.

## Not yet

- Copying snapshots to a backup disk or another server.

## See also

- [Updates and Boot Environments](updates-and-boot-environments.md): going back to an earlier version of the system
- [ZFS](zfs.md)
