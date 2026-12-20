<!-- Made from Installer's help book by tools/import-help.py. Edit the book, not this page. -->

# Installer

## Installing NextBSD

Installer puts NextBSD on a disk. It asks as little as possible: you choose a disk, an administrator approves, and Installer does the rest.

:::{important}
Installing **erases the whole disk you choose**: every partition and everything on it, including any other system. Copy anything you want to keep to another disk first.
:::

::::{only} html
![The Installer window](../images/help/installer-installer-window-dark.png)
::::

::::{only} latex
![The Installer window](../images/help/installer-installer-window-light.png)
::::

Installer works in two ways:

- **From the install disc or USB stick**, it installs NextBSD on the computer.
- **From NextBSD that is already installed**, it copies the system you're using, with its accounts, apps and settings, onto another disk.

There are no other questions: no language, network, time zone or account screens, and no choice of how the disk is laid out. Installer installs NextBSD itself; apps come from Software.

**The steps**

1. **Welcome:** click **Install**.
2. **Choose a disk**, then click **Next**.
3. An administrator approves erasing it.
4. **Installing:** wait a few minutes.
5. **Installed:** **Restart** or **Shut Down**.

## Choosing a disk

**Choose a disk** lists the disks connected to the computer. The first disk that can be used is already selected, so **check which disk is selected before you click Next**.

Under the selected disk, its partitions are listed with their size and what's on them (for example EFI, ZFS, FAT or NTFS), or **No partitions**. That is everything that will be erased.

::::{only} html
![Choose a disk: an empty 69 GB disk is selected, with No partitions under it, and the disk in use is marked This is the current system](../images/installer-disk-dark.png)
::::

::::{only} latex
![Choose a disk: an empty 69 GB disk is selected, with No partitions under it, and the disk in use is marked This is the current system](../images/installer-disk-light.png)
::::

The list follows disks as you connect and disconnect them, every few seconds. If no disk can be used, Installer says so under the list.

**Next erases the disk**

When you click **Next**, Installer asks for an administrator's approval, and names the disk it's about to erase. That is the last chance to stop: click **Cancel** and nothing is changed. Once it's approved, Installer erases the disk straight away and starts installing, without asking again.

Before anything is erased, NextBSD checks the disk once more. If it's the disk the system runs from, or too small, nothing is erased and Installer says **This disk can't be used**.

**Disks you can't choose**

:::{list-table}
:header-rows: 0

* - **This is the installer**
  - The disk Installer started from.
* - **This is the current system**
  - The disk the NextBSD you're using runs from.
* - **Too small**
  - NextBSD needs a disk of at least 32 GB.
:::

## Copying this system to another disk

Opened on NextBSD that is already installed, Installer says **NextBSD is already installed** and offers to install it on another disk, as a copy of this system. This is how you move NextBSD to a new disk.

- The copy has the same accounts, apps and settings as the system you're using.
- The disk the system runs from can't be chosen. If no other disk is connected, Installer asks you to connect one.
- The disk you choose is erased first, just as for a new install, and the administrator's approval names it.

## While it installs

Installing shows one progress bar, what Installer is doing (**Preparing the disk…**, **Copying NextBSD…**, **Setting up…**, **Finishing…**) and about how long is left. It takes a few minutes.

::::{only} html
![Installer while it installs: the progress bar, what it is doing and the time left](../images/installer-progress-dark.png)
::::

::::{only} latex
![Installer while it installs: the progress bar, what it is doing and the time left](../images/installer-progress-light.png)
::::

:::{important}
While it installs, the window can't be closed and you can't quit Installer. Don't disconnect the disk or turn off the computer.
:::

When it's done, Installer says **NextBSD is installed** and how long it took. Click **Restart** to start the computer again, or **Shut Down** to turn it off.

::::{only} html
![NextBSD is installed: the Shut Down and Restart buttons](../images/installer-done-dark.png)
::::

::::{only} latex
![NextBSD is installed: the Shut Down and Restart buttons](../images/installer-done-light.png)
::::

## If something doesn't work

**NextBSD couldn't be installed**

If installing stops part way, Installer says **NextBSD couldn't be installed**. Installer says nothing on the disk can be used: it may already have been erased, so treat what was on it as gone.

- **Try Again** asks for an administrator's approval again, then erases the same disk and installs from the start.
- **Choose Another Disk** goes back to the list of disks.

**Other messages**

| What it says | What to do |
|---|---|
| No disk is big enough | Connect a disk of at least 32 GB. It appears in the list within a few seconds. |
| Connect another disk to install NextBSD on it | Copying this system needs a second disk. Connect one. |
| This disk can't be used. Choose another disk. | NextBSD checked the disk again and won't erase it. Nothing was changed. |
| Installer can't find the install engine | Part of NextBSD that Installer needs is missing, and Installer quits. Nothing was changed. |

If an administrator's approval is cancelled, nothing is erased.
