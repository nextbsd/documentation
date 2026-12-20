<!-- Made from Server's help book by tools/import-help.py. Edit the book, not this page. -->

# Server

## Your computers

Server manages **this computer** and every other **NextBSD** computer on your network, from one window: your computers in the sidebar at the left, the chosen computer's sections below them, and the section at the right.

- **This computer** is always first in the sidebar. Below it, under **On this network**, are the NextBSD computers Server finds by itself, by name. There's nothing to add: a NextBSD computer with Remote Login on announces itself.
- A computer you've opened stays in the sidebar when it sleeps or leaves the network, marked **Away**. One you never opened drops off when it goes.
- To forget a computer that's away, for good, right-click it and choose **Remove from Sidebar**. If it comes back on the network, it shows up again like any other computer.
- Computers are known by their Bonjour names, such as **srv-01.local**, which work on any network without setting anything up on your router.

**Connecting.** Server connects to each computer as **root**, over Remote Login (SSH), this computer included. You never type a user name.

- If root has no password, or Server's key is already there, it connects without asking.
- If root has a password, the computer says **Not connected yet**. Click **Connect…** and type root's password **once**; Server then adds its own key to that computer, so it won't ask again.
- The first time, Server remembers the computer's identity. If that ever changes, Server stops and tells you, instead of connecting to something else.

**NextBSD only.** Server manages NextBSD computers and nothing else. Anything else is refused with "isn't a NextBSD computer".

**In Terminal.** Everything Server does is also a **serveradmin** command you can run as root on that computer, for example `serveradmin status`. See `man serveradmin`.

**The sections**

:::{list-table}
:header-rows: 0

* - **Overview**
  - How it's doing
* - **Users**
  - Accounts and sharing them
* - **Updates**
  - NextBSD versions
* - **Storage**
  - Pools and disks
* - **Jails**
  - FreeBSD systems on it
* - **Logs**
  - Crash dumps and events
:::

:::{tip}
A dot beside **Updates** means an update there needs your attention.
:::

### Copying files to a computer

To copy files or folders to another computer, drag them from File Viewer onto that computer in Server's sidebar.

- Server asks which folder to put them in, your home folder there to begin with, then click **Copy**.
- Folders are copied with everything in them. Anything already there with the same name is replaced.
- If not everything could be copied, Server says so.

Dragging a jail from **Jails** onto a computer in the sidebar moves or clones it there.

## Overview

**Overview** shows how a computer is doing at a glance: its **processor** (with the last few minutes), **memory**, its main **storage pool** and how full it is, whether it shares or uses **accounts**, and how many **jails** it runs.

::::{only} html
![The Server window](../images/help/server-server-window-dark.png)
::::

::::{only} latex
![The Server window](../images/help/server-server-window-light.png)
::::

The figures refresh every few seconds while Overview is open.

## Users

**Sharing accounts.** A NextBSD computer can share its accounts, so people sign in on other NextBSD computers with the same account and find the same home folder there.

- **Share This Computer's Accounts** makes this computer share its accounts.
- **Use *name*'s Accounts** appears for each computer on the network that shares accounts. Choose it to let its people sign in here.
- You can stop either at any time.

While a computer uses another's accounts, its accounts are added and changed on the computer that shares them.

**Accounts.** Add a user, make someone an administrator, set a password, or delete an account. The last administrator can't be removed.

::::{only} html
![Server's Users section: each account with the space it uses, and the Limit Space, Administrator, Password and Delete controls](../images/server-users-dark.png)
::::

::::{only} latex
![Server's Users section: each account with the space it uses, and the Limit Space, Administrator, Password and Delete controls](../images/server-users-light.png)
::::

**Limit Space.** Every home folder is kept separately, so you can limit how much space one person uses, from 10 GB to 1 TB, or no limit. When they reach the limit, saving new files fails until something is deleted; nobody else is affected.

::::{only} html
![The Limit Space panel: how much alice uses now, and a list to choose how much to allow](../images/server-limit-space-dark.png)
::::

::::{only} latex
![The Limit Space panel: how much alice uses now, and a list to choose how much to allow](../images/server-limit-space-light.png)
::::

## Updates

**Updates** works like the Update app, for any NextBSD computer:

- It only checks when you click **Check for Updates**.
- An update replaces all of NextBSD at once. **Download** fetches it; **Install Now** installs it as a new version beside the running one; then **Restart Now** restarts the computer into it. Anyone signed in there is told first.

**Installed Versions** lists the versions on that computer. The one you're using isn't touched until you restart. If something is wrong after an update, use **Restart Into** on the version before it. **Remove** deletes a version you no longer need, and **An update keeps** sets how many are kept.

::::{only} html
![Server's Updates section: a new version of NextBSD with its size and the Download button, and the installed versions below](../images/server-updates-dark.png)
::::

::::{only} latex
![Server's Updates section: a new version of NextBSD with its size and the Download button, and the installed versions below](../images/server-updates-light.png)
::::

## Storage

**Storage** shows each **pool** (the disks NextBSD keeps your files on) and its disks, grouped by how they protect each other:

- **One disk**: no spare copy.
- **Mirror**: every disk holds the same data; any one can fail.
- **RAID-Z**: spread over three or more disks with parity; any one can fail.

**Check for Errors** reads every block and repairs what it can, while you keep working.

::::{only} html
![Server's Storage section: the startup pool with one disk, a pool named data that is a mirror of two disks, and the buttons to check for errors and add disks](../images/server-storage-dark.png)
::::

::::{only} latex
![Server's Storage section: the startup pool with one disk, a pool named data that is a mirror of two disks, and the buttons to check for errors and add disks](../images/server-storage-light.png)
::::

**Disks not in use** lists disks that aren't in a pool. **New Pool** makes a pool from them, and **Add Disks** makes an existing pool bigger, or turns a one-disk pool into a mirror. Everything on the disks you pick is erased.

::::{only} html
![The New Pool panel: the pool's name, the disks to use, and how they protect each other](../images/server-new-pool-dark.png)
::::

::::{only} latex
![The New Pool panel: the pool's name, the disks to use, and how they protect each other](../images/server-new-pool-light.png)
::::

**A mirror for the disk NextBSD starts from.** When you add a disk to the pool the computer starts from, the new disk gets the same partitions, its own copy of the startup files and an entry in the computer's startup list, so it can start the computer on its own if the first disk fails. While the new disk receives its copy, Storage says so; you can keep working.

**Remove**, beside each disk of a mirror, takes that disk out. The pool keeps working on the other disks; nothing is erased, and the disk is then listed under **Disks not in use**.

## Jails

A **jail** is a separate FreeBSD system running on a NextBSD computer, with its own name on your network. Install nginx in a jail named **nginx**, and http://nginx.local works from any computer on the network.

**The base system.** Every jail on a computer shares one FreeBSD base system, the release that NextBSD is built from. Set it up once with **Set Up Base System**; Jails shows each step as it goes, with the package being downloaded or installed, how fast, and about how long is left (**Show Details** lists what pkg is doing; **Cancel** stops it and undoes what was half done). **Upgrade** upgrades it for every jail at once (each restarts once), and **Go Back** returns to the version before. Once the last jail is deleted, **Remove Base System** removes it and its downloaded packages; you can set it up again any time.

**Create Jail** asks only for a name: lowercase letters, digits and hyphens. A name is refused if this computer already has that jail, or anything on your network already answers *name*.local.

::::{only} html
![The Create Jail panel, which asks for the jail's name](../images/server-create-jail-dark.png)
::::

::::{only} latex
![The Create Jail panel, which asks for the jail's name](../images/server-create-jail-light.png)
::::

For each jail you can **Start**, **Stop**, **Restart**, open its **Console** (a shell inside it, in Terminal), change its **Security** options, **Move or Clone** it, or **Delete** it. Deleting a running jail stops it first; its files, packages and settings are removed for good.

::::{only} html
![Server's Jails section: the base system, and two jails, nginx running and database stopped, each with its buttons](../images/server-jails-dark.png)
::::

::::{only} latex
![Server's Jails section: the base system, and two jails, nginx running and database stopped, each with its buttons](../images/server-jails-light.png)
::::

**Security options.** **Allow Raw Sockets** is for ping and other network tools. **Allow SysV IPC** lets programs share memory, which some databases such as PostgreSQL need; that memory is also shared with this computer and other jails that have it on. **Provide proc** is for programs that need `/proc`; if the jail has a `/compat/linux` folder, Linux programs also get what they need there. Restart the jail after changing an option. If you install Linux programs, such as Claude Code, in a jail that's already running, restart it once after that too.

::::{only} html
![A jail's security options: Allow Raw Sockets, Allow SysV IPC and Provide proc](../images/server-jail-security-dark.png)
::::

::::{only} latex
![A jail's security options: Allow Raw Sockets, Allow SysV IPC and Provide proc](../images/server-jail-security-light.png)
::::

Jails that weren't made by Server, defined in `/etc/jail.conf`, are listed too, but Server can do little with them.

Jails need a **wired Ethernet** connection. On a computer that only has WLAN, Jails says they aren't supported.

**After a restart.** Jails start by themselves when the computer starts, as soon as its Ethernet connection is up, however long that takes. If the cable is unplugged, they keep running and reach the network again when it's plugged back in. A jail you stop stays stopped until you start it or restart the computer. When the computer shuts down, its jails are stopped first.

### Moving and cloning jails

**Move or Clone**, or dragging a jail onto a computer in the sidebar, sends it to another NextBSD computer Server is connected to. Only the jail's own files and settings are sent, not the base system.

- **Move** keeps its name: it stops here, starts there, and is removed here only once it's running there.
- **Clone** leaves it running here and starts a copy there, which needs a new name. The clone gets its own SSH keys and its own address.

::::{only} html
![The Move or Clone panel: the computer to send the jail to, whether to move or clone it, and the clone's name](../images/server-move-jail-dark.png)
::::

::::{only} latex
![The Move or Clone panel: the computer to send the jail to, whether to move or clone it, and the clone's name](../images/server-move-jail-light.png)
::::

Both computers' base systems must be the same FreeBSD release. If they aren't, update the older computer to the same NextBSD release first.

Both computers must also have the same kind of processor: Intel or AMD (amd64), or ARM (arm64). What's installed in a jail is built for one kind and doesn't run on the other, so Server won't move or clone a jail between them. Make a new jail on the other computer and install its software there.

## Logs and crash dumps

**Crash dumps.** If a computer's kernel crashes, it can send what was in its memory to another computer over the network, so you can look at it even if the crashed computer's own disk is the problem.

- On the computer that should collect them, choose **Collect Them Here**.
- Then switch on **Sends here** for each computer that should send its crash dumps there. The computers listed are the others open in Server's sidebar.
- **Crash dumps received** lists each one with the reason the computer crashed. **Save** copies it, with its crash report, to your Downloads folder; **Delete** removes it.

::::{only} html
![Server's Logs section: a Sends here switch for each computer, the crash dumps received with the reason for each, who's connected now, and recent events](../images/server-logs-dark.png)
::::

::::{only} latex
![Server's Logs section: a Sends here switch for each computer, the crash dumps received with the reason for each, who's connected now, and recent events](../images/server-logs-light.png)
::::

Sending crash dumps needs a wired network interface that supports it.

**Who's connected now** and **Recent events** show who is signed in and the latest lines of the system log, newest first. Search finds lines with a word in them, and **Save** copies the whole system log to your Downloads folder.

## If something doesn't work

When a computer can't be opened, Server says why in place of its sections. Click **Try Again** once it's fixed.

- **"Remote Login is off"**: turn Remote Login on on that computer. Server manages this computer over Remote Login too, so it needs to be on here as well.
- **"isn't answering"**: the computer is asleep, off, or not on this network.
- **"The password wasn't accepted"**: click **Connect…** and type root's password on that computer again.
- **"isn't the computer Server knew by that name"**: its identity has changed. If it was reinstalled, remove its line from `~/Library/Server/known_hosts` and try again; if not, something else is answering to its name.
- **"isn't a NextBSD computer"**: Server only manages NextBSD.
- **"runs a newer NextBSD"**: update this computer to manage it.

**In the sections:**

- When a change can't be made, a message gives the reason, and the section shows things as they are.
- **Jails are not supported on this system**: jails need a connected wired Ethernet port; WLAN can't be shared with them.
- **A jail didn't start after a restart**: jails start as soon as the computer's Ethernet port has a connection, so check the cable. A jail you stopped yourself stays stopped until you click **Start**.
- **This download is slow**: setting up or upgrading the base system has stayed under 1 MB/s for 2 minutes. Click **Keep Waiting**, or **Cancel**; packages already downloaded are kept for next time.
- **Move or Clone** needs another NextBSD computer open in the sidebar, with Ethernet, the base system set up, and the same FreeBSD release.
- **Crash dumps over the network need netdumpd**: it isn't installed on that computer yet.
