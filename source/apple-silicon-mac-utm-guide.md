# Apple Silicon Mac (UTM)

Running NextBSD on an M-series Mac using [UTM](https://mac.getutm.app/), from
download to an installed system. For QEMU on other platforms, see [Getting Started](getting-started.md).

## Download the image

Download the **arm64** Desktop or Server `.iso`; see [Getting NextBSD](getting-nextbsd.md).

## Create the VM

* Click + to open the VM creation wizard

* Click Virtualize on the first screen named Start

* Click Linux under Preconfigured

* Leave the default settings and click Continue on the Hardware screen

* On the virtualization screen also leave the default settings but click Browse to choose the ISO, select the ISO, and click continue

* On the storage screen leave the default settings and click Continue

* On the Shared Directory screen leave the default settings and click Continue

* Name the VM NextBSD or whatever you like and click Save


### Optionally enable bridged mode (needed to reach it by SSH)

* Right click the new VM

* Click edit and select Network

* On the Network screen select Bridged (Advanced) for network mode
  * On WLAN, Automatic may not work and an adapter may need to be chosen for bridged interface on this screen!

![UTM's settings for the VM: Network at the left, with Bridged (Advanced) chosen as the network mode](images/utm-bridged-network.png)

## Installing NextBSD

* Start the VM. The Desktop opens by itself; the Server signs in on its console as `admin`.

![The desktop after the first start, with Welcome open](images/welcome.png)

* On the Desktop, open **Installer** in Applications. On the Server, type `sudo nextbsd-installer`.

* Choose the disk, normally `vtbd0`, and install to it. See [Installing NextBSD](installing-nextbsd.md).

* Shut down when it's done. Then, with the VM off, click **CD/DVD** in UTM and choose **Clear**, so the VM starts from its disk.

## Where next

- [Finding your way around](apps/desktop-basics.md) — the desktop
- [Command Reference](command-reference.md) — the Darwin-derived commands worth trying first
- [Service Management with launchd](service-management-with-launchd.md) — there is no `rc.conf` here
- [Installing Packages](installing-packages.md) — NextBSD's packages
