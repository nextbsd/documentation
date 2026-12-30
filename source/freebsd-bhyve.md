# FreeBSD (bhyve)

You can try NextBSD Desktop in a window on a FreeBSD computer with an Intel
or AMD processor. You can also install it and keep using it. The disk is a
file in the folder you start from.

This is experimental. The instructions here were tested on FreeBSD
16.0-CURRENT/amd64 with the NextBSD 27.0 Public Beta (build 290). The
script builds a copy of bhyve with a Bochs display adapter so the desktop
can use [BochsGraphics](hardware-support.md#virtual-gpus). It leaves
FreeBSD's bhyve and the NextBSD image alone.

## On the FreeBSD computer

You need hardware virtualization turned on, the FreeBSD sources that go
with your system in `/usr/src`, and a user who can run `sudo`. The sources
must be readable by that user. If you keep them elsewhere, set `SRCTOP` to
the full path to the source tree.

Download the **amd64 Desktop** ISO and `SHA256SUMS` from the same page
([Getting NextBSD](getting-nextbsd.md#which-file-to-download)). Put them in
a new folder of your own and open a terminal there. Check the download.
You should see `OK` beside the name of the ISO.

```sh
sha256sum --ignore-missing -c SHA256SUMS
```

Install the firmware, networking library, VNC viewer and `xrandr`. Get
the script and its patch in the same folder as the ISO.

```sh
sudo pkg install edk2-bhyve libslirp tigervnc-viewer xrandr
files=https://raw.githubusercontent.com/nextbsd/documentation/main/tools/bhyve
fetch "$files/nextbsd.sh"
fetch "$files/bochs.patch"
```

Read the script and patch before running them. The script builds as you,
then uses `sudo` to load `vmm` and run the copy of bhyve. Use it with a
NextBSD image you trust.

## Start NextBSD

Use the name of the file you downloaded.

```sh
sh nextbsd.sh NextBSD-Desktop-amd64-27.0.0-290.iso
```

Leave that terminal open. When the script asks you to connect, open another
terminal on the same computer. This runs TigerVNC under X11 or XWayland.

```sh
env -u WAYLAND_DISPLAY FLTK_BACKEND=x11 vncviewer 127.0.0.1::5901
```

The two colons tell TigerVNC that 5901 is a port number. Only one viewer
can connect at a time. The viewer connects over the loopback interface.
There's no password, so other users on the FreeBSD computer can connect
when you aren't connected.

**Welcome** opens. Choose **Keep Trying** at the end to look around.
Closing the viewer leaves NextBSD running. Use the same command to see it
again. Shut down from inside NextBSD when you're done.

## Check the connection

The Ethernet connection uses bhyve's slirp backend. NextBSD gets an
address by DHCP and can reach the internet, even when the FreeBSD computer
is on Wi-Fi. There's no bridge to set up.

In NextBSD, open **Terminal** in `/System/Applications`. These commands
show the version you booted, the address NextBSD got and whether it can
reach the NextBSD website. The last one prints `online` if it can.

```sh
sw_vers
ipconfig getifaddr em0
fetch -qo /dev/null https://www.nextbsd.org/ && echo online
```

![Terminal in bhyve showing NextBSD 27.0.0 build 290, the address 10.0.2.15 and a successful download](images/freebsd-bhyve.png)

## Keep it

Choose **Install** in Welcome or open **Installer** later. Choose
**BHYVE SATA DISK**. The 64 GiB disk appears as 69 GB. Installing erases that
virtual disk. See [Installing NextBSD](installing-nextbsd.md#on-the-desktop).

When Installer finishes, choose **Shut Down**. Wait for the first terminal
to return to the shell. In the same folder, start from the disk:

```sh
sh nextbsd.sh --disk
```

Connect the viewer as before. Keep `nextbsd-demo.img`. It's a sparse file,
so it takes up space as you put things on the disk. The script won't
replace it. To try another image, start in a new folder with the script,
patch and ISO.

## Change the size

The defaults are four virtual processors, 4 GiB of memory and a 64 GiB
disk. Here's how to start with two processors, 3 GiB of memory and a 48 GiB disk.

```sh
CPUS=2 MEMORY_GB=3 DISK_GB=48 sh nextbsd.sh NextBSD-Desktop-amd64-27.0.0-290.iso
```

`DISK_GB` applies only when the disk is created. Allow at least 32 GiB.
You can change the processors, memory and display each time you start.

The script asks `xrandr` for the primary display's size, or the first
active display if there's no primary. If it can't get a usable size it
uses 1280 × 800. To pick a size yourself, set `RESOLUTION` (640 × 480 to 3840 × 2160).

```sh
RESOLUTION=1600x900 sh nextbsd.sh --disk
```

The adapter tells NextBSD that's the monitor's preferred size. The same setting works on the live system
and after installation. The guest draws on the CPU.
