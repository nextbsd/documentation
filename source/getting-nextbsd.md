# Getting NextBSD

NextBSD comes as a ready-made image. Boot it and you have a working system, with nothing installed yet. Install it from there when you want to keep it.

## Desktop or Server

Both are the same operating system.

| | What it is | Choose it for |
|---|---|---|
| **Desktop** | NextBSD with its graphical desktop, settings and apps | A computer you sit at |
| **Server** | NextBSD with a text console, and no desktop | A computer you reach over the network, or a small virtual machine |

You can turn a Server into a Desktop later with `pkg install NextBSD-desktop`.

## Which file to download

- [**Desktop images**](https://github.com/nextbsd/nextbsd/releases/tag/beta-desktop)
- [**Server images**](https://github.com/nextbsd/nextbsd/releases/tag/beta-server)

| Your computer | File |
|---|---|
| PC with an Intel or AMD processor, or a virtual machine on one | `NextBSD-Desktop-amd64-….iso` |
| Virtual machine on an Apple silicon Mac or another 64-bit ARM computer | `NextBSD-Desktop-arm64-….iso` |
| Raspberry Pi 5, 500 or 500+ | `NextBSD-Desktop-rpi5-….img.zip` |

The Server files have `Server` in place of `Desktop`. The numbers at the end are the version and the build, for example `27.0.0-290`.

Check [System Requirements](system-requirements.md) if you aren't sure your computer is supported.

## Public Beta or Continuous

The images above are the **Public Beta**: tested builds, updated now and then. NextBSD also has **Continuous** builds, made as changes land. They're newer, and they may break.

- [Continuous Desktop images](https://github.com/nextbsd/nextbsd/releases/tag/continuous-desktop)
- [Continuous Server images](https://github.com/nextbsd/nextbsd/releases/tag/continuous-server)

A computer keeps getting updates from the channel it was installed from. You can switch later: see [Channels](updates-and-boot-environments.md#channels).

## Check the download

Download `SHA256SUMS` from the same page into the same folder, then compare. `OK` beside the file means it arrived intact.

```sh
shasum -a 256 --ignore-missing -c SHA256SUMS      # macOS
sha256sum --ignore-missing -c SHA256SUMS          # Linux, NextBSD
```

On Windows, run `certutil -hashfile NextBSD-Desktop-amd64-….iso SHA256` and compare the result with the line in `SHA256SUMS`.

## Write it to a USB stick or card

Skip this for a virtual machine: give it the `.iso` file as its CD.

| Image | Goes on |
|---|---|
| `.iso`, for a PC | A USB stick |
| `.img.zip`, for a Raspberry Pi | A microSD card, a USB stick or an NVMe drive |

**Everything on the stick or card is erased.**

### With an app

[balenaEtcher](https://etcher.balena.io/) writes both kinds on macOS, Windows and Linux, and unzips the Pi image by itself. Raspberry Pi Imager also works for the Pi image: choose **Use custom**.

### In a terminal

On macOS, find the stick with `diskutil list`, then (with `disk4` as the example):

```sh
diskutil unmountDisk /dev/disk4
sudo dd if=NextBSD-Desktop-amd64-27.0.0-277.iso of=/dev/rdisk4 bs=4m
diskutil eject /dev/disk4
```

On Linux, find it with `lsblk`, then (with `sdX` as the example):

```sh
sudo dd if=NextBSD-Desktop-amd64-27.0.0-277.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

For the Pi, `unzip` the file first and write the `.img` the same way. Check the disk's name twice: `dd` overwrites whatever you point it at.

## Start from it

- **PC:** choose the USB stick in the computer's boot menu, often F12, F10, F9 or Esc as it starts. If it doesn't start, turn off Secure Boot in the firmware settings.
- **Raspberry Pi:** insert the card, stick or drive while the Pi is off, then turn it on. A Pi with NextBSD already on its NVMe drive may start that instead. To choose, hold **Space** as you turn it on: the Pi's startup menu lets you pick the SD card, USB or NVMe for that one start. Every Pi 5, 500, 500+ and Compute Module 5 has the menu, with Pi firmware (EEPROM) from October 2024 or newer.
- **Virtual machine:** see [Getting Started](getting-started.md), or [Apple Silicon Mac (UTM)](apple-silicon-mac-utm-guide.md).

When you're ready to keep it, go on to [Installing NextBSD](installing-nextbsd.md).
