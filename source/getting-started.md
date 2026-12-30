# Getting Started

The fastest way to see NextBSD is to boot an image in a virtual machine. Nothing
is installed, and you can throw it away afterwards.

- **On an Apple silicon Mac**, follow [Apple Silicon Mac (UTM)](apple-silicon-mac-utm-guide.md).
- **On FreeBSD/amd64**, see [FreeBSD (bhyve)](freebsd-bhyve.md).
- **On a Raspberry Pi 5 or 500**, follow [Raspberry Pi 5](raspberry-pi-5.md).
- **On a real computer**, write the image to a USB stick or card first: [Getting NextBSD](getting-nextbsd.md).

## 1. Download an image

Get the `.iso` for your processor from [Getting NextBSD](getting-nextbsd.md#which-file-to-download).

## 2. Boot it

### VirtualBox, VMware and others

Create a 64-bit virtual machine with UEFI, 4 GB of memory, a 32 GB disk and the `.iso` as its CD. In VirtualBox, keep the default display adapter (VMSVGA); see [Virtual GPUs](hardware-support.md#virtual-gpus).

### amd64 under QEMU

```sh
qemu-img create -f qcow2 nextbsd.qcow2 32G
qemu-system-x86_64 \
  -accel kvm -cpu host -smp 2 -m 4096 \
  -bios /usr/share/OVMF/OVMF_CODE.fd \
  -cdrom NextBSD-Desktop-amd64-27.0.0-277.iso \
  -drive file=nextbsd.qcow2,if=virtio \
  -device virtio-vga -device qemu-xhci -device usb-tablet \
  -nic user,model=e1000
```

### arm64 under QEMU

The machine type is `virt`, and the firmware is the ARM build of EDK2. The network
card needs its boot ROM turned off with `romfile=`, because the arm64 QEMU
packages don't ship one.

```sh
qemu-img create -f qcow2 nextbsd.qcow2 32G
qemu-system-aarch64 \
  -accel kvm -cpu host -smp 2 -m 4096 -machine virt \
  -bios /usr/share/qemu-efi-aarch64/QEMU_EFI.fd \
  -drive file=NextBSD-Desktop-arm64-27.0.0-277.iso,format=raw,if=none,id=cd \
  -device qemu-xhci -device usb-storage,drive=cd \
  -drive file=nextbsd.qcow2,if=virtio \
  -device virtio-gpu-pci -device usb-kbd -device usb-tablet \
  -netdev user,id=net0 -device virtio-net-pci,netdev=net0,romfile=
```

> `-accel kvm -cpu host` only works on Linux, when your processor matches the
> image. On a Mac use `-accel hvf`. Without either, QEMU emulates the processor,
> which works but is slow.

For a **Server** image, add `-nographic` to use the console in your terminal.

## 3. Sign in

**The Desktop** signs in by itself, as `admin`, and opens **Welcome**. It asks how you'd like the desktop to look and work (like NeXTSTEP, a Mac or Windows), then your language, time zone and network. Everything can be changed later.

![Welcome, on the NextBSD desktop: the list of steps at the left, and the Dock at the right edge](images/welcome.png)

[Finding your way around](apps/desktop-basics.md) explains what's on the screen.

**The Server** signs in on the console, also as `admin`:

![The NextBSD console after booting the live image: the getty line, the Welcome to NextBSD! banner, a "Running from live media" note with four first steps, and the admin prompt](images/server-console.png)

`admin` is the one account a new system has. It has no password yet and can use
`sudo` for anything that needs root. Remote Login (SSH) is on, so **set a password before
you connect it to a network you don't trust**: in **Users & Login** on the
Desktop, or with `passwd` on the Server. Once `admin` has a password, or there's a
second account, NextBSD asks who you are. See [User Management](user-management.md).

![The login window: Name and Password, with Restart, Shut Down and Log In buttons](images/login-window.png)

## 4. See what you're running

In Terminal:

```sh
sw_vers             # NextBSD's version and build
uname -a            # the kernel: it says NextBSD, not FreeBSD
pkg config ABI      # the package ABI, NextBSD:27:amd64 or NextBSD:27:aarch64
```

`sw_vers -freebsdRelease` prints the FreeBSD release that NextBSD's base is built from.

## 5. Networking

Wired networks set themselves up. For WLAN, use the menu or Dock extra, **Network** in
the settings apps, or `sudo wlan` on the Server.

::::{only} html
![The WLAN menu in the Dock: the networks nearby with the one in use ticked, Scan Again and Open Network Settings](images/wlan-dock-dark.png)
::::

::::{only} latex
![The WLAN menu in the Dock: the networks nearby with the one in use ticked, Scan Again and Open Network Settings](images/wlan-dock-light.png)
::::

```sh
ipconfig getifaddr em0   # the interface's IP address
ipconfig getsummary em0  # method, addresses, router, DHCP state
```

`ipconfig(8)` here is **Darwin's** tool, not FreeBSD's `ifconfig(8)`. Both are
there, and they aren't interchangeable. For a fixed address and more, see
[Network Configuration](network-configuration.md).

## Where next

- Put it on a disk: [Installing NextBSD](installing-nextbsd.md)
- Find and install apps: [Software](apps/software.md)
- Explore the command line: [Command Reference](command-reference.md)
