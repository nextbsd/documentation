# Hardware Support

Drivers on NextBSD arrive as **kernel extensions** — `.kext` bundles managed with
`kextload`, `kextunload` and `kextstat`, matched to hardware by the in-kernel
IOKit registry rather than by `devd` rules.

There is no `.ko` module tree to fall back on: `/boot/kernel` holds only the
kernel itself, so anything not compiled in must arrive as a kext. See
**[Filesystem Layout](filesystem-layout.md)** for why.

Raspberry Pi 5 family specifics (display resolution, `config.txt`) are on **[Raspberry Pi 5](raspberry-pi-5.md)**.

## What ships per architecture

Kexts come in four packages. The first two are part of every install; the
NVIDIA and audio packages are amd64 only.

| Package | amd64 | arm64 | Holds |
|---|:--:|:--:|---|
| `NextBSD-kernel-extensions` | 91 | 103 | Drivers built from FreeBSD's sources: Ethernet, WLAN, USB, HID, storage layers, the Bluetooth stack, sensors and board devices |
| `NextBSD-kernel-extensions-graphics` | 14 | 14 | The DRM core, its helpers and the GPU drivers |
| `NextBSD-kernel-extensions-nvidia` | 3 | — | NVIDIA's 595 driver, with its firmware and userland bundle |
| `NextBSD-kernel-extensions-audio` | 1 | — | Intel SOF and SoundWire laptop audio |

Each set also carries a codeless `System.kext` that describes the kernel itself.

## Beyond FreeBSD

Most drivers here are FreeBSD's own, repackaged as kexts. Four areas go further
than the FreeBSD release NextBSD is derived from:

| Hardware | What NextBSD adds |
|---|---|
| **Intel laptops with SoundWire audio** | `IntelSOFAudio.kext` drives the audio DSP (Sound Open Firmware) and the SoundWire bus behind it, so the speakers and microphones appear as an ordinary `/dev/dsp`. See [Audio](#audio). |
| **Raspberry Pi 5, 500 and 500+** | Display and 3D (vc4 and V3D), Ethernet through the RP1, the onboard BCM43455 WLAN, and onboard Bluetooth. See [Raspberry Pi 5 family](#raspberry-pi-5-family). |
| **Bluetooth LE devices and headsets** | LE keyboards, mice and trackpads, and the headset microphone over SCO/eSCO links, with controller firmware loaded automatically. See [Bluetooth](#bluetooth). |
| **Virtual GPUs** | Real KMS drivers for Bochs, virtio-gpu, VirtualBox and VMware SVGA adapters, which `drm-kmod` does not ship. See [Virtual GPUs](#virtual-gpus). |

## Graphics (KMS)

Kernel mode-setting drivers, built from Linux 6.12 DRM sources layered on
`drm-kmod`.

### Virtual GPUs

The best-supported path today, because it is what CI boot-tests on every change.

| Kext | Binds | amd64 | arm64 |
|---|---|:--:|:--:|
| `VirtIOGraphics.kext` | virtio-gpu — QEMU, KVM, UTM | ✓ | ✓ |
| `BochsGraphics.kext` | QEMU / Bochs VGA | ✓ | — |
| `VBoxGraphics.kext` | VirtualBox VBoxSVGA and VBoxVGA (`80ee:beef`) | ✓ | — |
| `VMwareGraphics.kext` | VMware SVGA: VirtualBox VMSVGA, VMware (`15ad:0405`, `15ad:0406`) | ✓ | ✓ |

`BochsGraphics` is the reference driver: CI boots a VM and verifies it binds.
`VirtIOGraphics` is the one that matters on Apple Silicon, since virtio-gpu is
what UTM gives an arm64 guest.

`VMwareGraphics` drives VirtualBox's default adapter, VMSVGA, on both
architectures. It is Linux's `vmwgfx` driver and has been run on VirtualBox
only: on VMware Workstation, Fusion and ESXi it is untested.

Most people run NextBSD in a VM, and one of these is what puts a console on the
screen when they do.

### Which display adapter to choose

The Desktop needs one of the adapters below. On any other adapter the system
still boots and answers `ssh`, but the screen stays on the boot picture, because
WindowServer waits for a KMS display.

| Virtual machine | Adapter | Works |
|---|---|---|
| VirtualBox, amd64 guest | VMSVGA (the default) | ✓ from image 27.0.0-230 |
| VirtualBox, amd64 guest | VBoxSVGA | ✓ |
| VirtualBox, arm64 guest (Apple silicon host) | VMSVGA | ✓ from image 27.0.0-230 |
| QEMU, KVM | virtio-gpu (`-device virtio-gpu-pci`), or the standard VGA on amd64 | ✓ |
| UTM | virtio-gpu | ✓ |
| VMware Workstation, Fusion, ESXi | VMware SVGA | untested |
| Hyper-V | synthetic video | no driver |

On VirtualBox:

- Resizing the VM window does not change the guest's resolution yet. Change it
  from the guest with Displays, or as root:
  `/usr/libexec/WindowServer/wsctl displays 1 mode 1600x900`
  (`wsctl displays modes 1` lists the modes).
- Both network adapters work: Intel PRO/1000 (VirtualBox's default on amd64)
  and virtio-net (its default on arm64). virtio-net needs image 27.0.0-231 or
  later; on an older image, use the Intel adapter, or stop at the loader prompt
  and enter `set hw.virtio.pci.transitional=1` before `boot`.

### Physical GPUs

On amd64:

| Kext | Hardware |
|---|---|
| `IntelGraphics.kext` | Intel integrated (i915) |
| `AMDGraphics.kext` | AMD (amdgpu) |
| `RadeonGraphics.kext` | older AMD/ATI (radeon) |
| `NVIDIAGraphics595.kext`, `NVIDIACore595.kext`, `NVIDIAModeset595.kext` | NVIDIA, 595 series (595.84), Turing and newer |

On arm64, for the Raspberry Pi 5 family:

| Kext | Hardware |
|---|---|
| `VideoCore6KMS.kext` | The display pipeline and HDMI outputs (vc4) |
| `V3D.kext` | The VideoCore 3D accelerator (v3d) |
| `BcmDVP.kext`, `BcmPM.kext`, `RpiFirmwareClocks.kext` | The clock, reset and power-domain providers those two need |

### Shared support kexts

The small virtual-GPU drivers rest on a helper layer that `drm-kmod` does not
ship, vendored and built as its own kexts so two drivers cannot collide on
exported symbols:

These ship on **both** architectures.

| Kext | Provides |
|---|---|
| `IOGraphics.kext` | The DRM core |
| `IOGraphicsExtras.kext` | Simple-KMS, VRAM GEM and shadow-plane helpers |
| `IOGraphicsShmem.kext` | shmem GEM plus fbdev-over-shmem |
| `IOGraphicsDMA.kext` | The DMA GEM helpers |
| `TTM.kext` | The TTM memory manager |
| `DMABuf.kext` | Buffer sharing between drivers |
| `LinuxVirtIO.kext` | The LinuxKPI virtio shim — FreeBSD's LinuxKPI has no virtio at all |

As the graphics work puts it: *the cost of a small virtual-GPU driver is the
helper layer, not the driver.*

## Networking

Network drivers are kexts, apart from `if_vtnet` (virtio-net) and the arm64
board NICs, which stay in the kernel.

### Ethernet

| Kext | Hardware | amd64 | arm64 |
|---|---|:--:|:--:|
| `IntelEM.kext`, `Igc.kext` | Intel gigabit and 2.5 GbE (em, igc) | ✓ | ✓ |
| `IntelIX.kext`, `IntelIXL.kext`, `IntelIXV.kext`, `Iavf.kext` | Intel 10/40 GbE and their virtual functions | ✓ | — |
| `Ice.kext` | Intel E800 series | ✓ | ✓ |
| `RealtekRE.kext` | Realtek PCIe Ethernet (Realtek's own driver, vendored) | ✓ | ✓ |
| `BroadcomBGE.kext`, `Bnxt.kext` | Broadcom BCM57xx and NetXtreme-C/E | ✓ | ✓ |
| `AtherosALC.kext` | Atheros / Killer AR81xx | ✓ | ✓ |
| `IfVmx.kext`, `ENA.kext`, `Gve.kext` | VMware vmxnet3, Amazon ENA, Google gVNIC | ✓ | ✓ |
| `ENIC.kext`, `Mana.kext` | Cisco VIC, Microsoft Azure MANA | ✓ | — |
| `ENETC.kext` | NXP ENETC | — | ✓ |
| `IfAxe.kext`, `IfAxge.kext`, `IfCdce.kext`, `IfCdceem.kext`, `IfUrndis.kext`, `IfIpheth.kext` | USB Ethernet (ASIX, CDC, RNDIS) and iPhone tethering | ✓ | ✓ |
| `IfUre.kext`, `IfSmsc.kext`, `IfMuge.kext` | USB Ethernet (Realtek, SMSC, Microchip) | ✓ | — |

### WLAN

The net80211 stack is the `Wlan.kext` family kext. Each radio is published in
the IORegistry as an `IO80211Controller` entry, which `wland` matches. See
**[WLAN Administration](wireless-networking.md)**.

| Kext | Hardware | amd64 | arm64 |
|---|---|:--:|:--:|
| `IntelIwlwifi.kext` | Intel wireless (iwlwifi), with its firmware | ✓ | — |
| `Rtw88.kext`, `Rtw89.kext` | Realtek 802.11ac and 802.11ax | ✓ | ✓ |
| `RtwnPci.kext`, `RtwnUsb.kext` | Realtek RTL8188E / 8192C / 8812A | ✓ | ✓ |
| `Ath10k.kext` | Qualcomm Atheros 802.11ac | ✓ | ✓ |
| `IfRun.kext`, `IfMtw.kext` | Ralink and MediaTek USB adapters | ✓ | ✓ |
| `BroadcomFMAC.kext` | The Raspberry Pi 5 family's onboard BCM43455 on SDIO, with Raspberry Pi's firmware | — | ✓ |

Every kext's IOKit matching table is generated from the driver's own metadata
at build time, so the device list the in-kernel matcher reads cannot drift from
the driver it binds.

Beyond these, everything the FreeBSD-derived kernel supports natively still
works; kexts are for drivers that are loadable rather than compiled in.

## Audio

HDA codecs and USB audio are handled by the FreeBSD-derived sound drivers.

**Intel SOF with SoundWire codecs** is NextBSD's own work, amd64 only. On Intel
laptops from Tiger Lake on, the speakers and microphones sit on a SoundWire bus
behind the audio DSP instead of on an HDA codec, and the HDA driver finds the
controller and no sound device. `IntelSOFAudio.kext` boots the DSP firmware,
runs the SoundWire bus and drives the codecs, and the result is an ordinary
`/dev/dsp`.

| Machine | Hardware | State |
|---|---|---|
| Dell XPS 13 9320 (Alder Lake, `8086:51c8`) | Two Realtek RT1316 speaker amplifiers, a Realtek RT714 microphone codec | Speakers and microphones work |

Other SoundWire machines (Tiger Lake, Raptor Lake), the mixer, HDMI audio
through the DSP, and suspend and resume are not done yet.

## Bluetooth

USB Bluetooth controllers are driven by `NgUbt.kext`, which IOKit matches like
any other driver. Intel and Realtek controllers need firmware first;
`bluetoothd` loads it for them from inside that kext, so there is nothing to
install. The Raspberry Pi 5 family's onboard controller is on a UART instead:
`bluetoothd` uploads Broadcom's firmware and speaks HCI to it over that line.

Classic and LE keyboards, mice and trackpads, and headphones (stereo playback,
media keys and the microphone) are supported. The LE connection handling and
the SCO/eSCO links headsets use for the microphone are NextBSD's changes to the
netgraph Bluetooth stack (`NgHCI`, `NgL2cap`, `NgBtsocket`). Each Bluetooth
keyboard, mouse and trackpad becomes a HID device through
`IOHIDUserDevice.kext`, so the same HID drivers attach as for USB.

`bluetoothd` and `bluetooth(8)` are the only Bluetooth programs on the system,
the same daemon-and-CLI split `wland` and `wlan(8)` use for wireless. See
**[Bluetooth Administration](bluetooth.md)** for pairing, audio and troubleshooting.

## Cameras

USB (UVC) webcams work through `camerad`, NextBSD's camera daemon: it matches
cameras in the IORegistry, drives them over libusb and serves them to apps over
Mach. Webcam, Video and the Browser use it.

Built-in MIPI cameras on recent Intel laptops (Intel IPU6, as on the XPS 13
9320) have no driver yet.

## Input, storage and other devices

Also shipped as kexts, and loaded when the device appears:

| Kind | Kexts |
|---|---|
| Mice, media and system keys, trackpads | `Ums`, `Uhid`, `Hcons`, `Hsctrl`; Apple trackpads (`Wsp`, `Bcm5974`); USB multitouch (`Wmt`) |
| Game controllers and security keys | `HIDGame`, `Ps4dshock`, `Xb360gp`, `U2f` |
| USB serial and modems | `Ucom`, `Uftdi`, `Uplcom`, `Uslcom`, `Uchcom`, `Umodem`, `U3g` |
| USB printers | `Ulpt` |
| Card readers | `Rtsx` (Realtek PCI SD/MMC) |
| Storage layers | `GeomEli`, `GeomMirror`, `GeomStripe`, `GeomConcat`, `GeomMultipath`; `AutoFS` |
| Sensors and platform (amd64) | `AppleSMC`, `AmdTemp`, `AmdSMN`, `AmdSMU`, `PchTherm`, `ACPIWMI`, `Ichsmb`, `Intpm` |
| Board devices (arm64) | I2C and SPI controllers, GPIO, real-time clocks, 1-Wire, PWM backlight and SAS controllers (`Mps`, `Mpr`, `Mpi3mr`) |
| Virtual machines | `VirtioRandom`, `VirtioBalloon` (arm64), `VirtioConsole` (amd64), `Vmci` (amd64), `HvHID` |

`kextstat` shows what loaded on your machine, and `ls /System/Library/Extensions`
shows everything installed.

## Raspberry Pi 5 family

NextBSD runs on the Pi 5, Pi 500 and Pi 500+ (BCM2712) as a desktop machine:

| Part | Driver |
|---|---|
| Display and 3D | `VideoCore6KMS.kext` and `V3D.kext`, at up to 4K |
| Ethernet | The RP1's Ethernet, compiled into the Pi kernel |
| WLAN | `BroadcomFMAC.kext` (BCM43455 on SDIO) |
| Bluetooth | The onboard controller, over UART |
| Storage | SD card, NVMe and USB |
| USB | Through the RP1 |

The drivers the Pi needs to reach its root disk are compiled into its own
kernel (`NEXTBSD-RPI5`); the rest are kexts like everywhere else. The Pi image
boots from an SD card, a USB stick or an NVMe drive. See
**[Raspberry Pi 5](raspberry-pi-5.md)**.

## How drivers load

**You do not configure drivers.** There is no `loader.conf` entry, no
`rc.conf` line, no module list — FreeBSD's `if_em_load="YES"` and `kld_list`
have no equivalent, and neither does anything in `rc.conf`, which does not exist
at all. A supported card works because it is present, not because you declared
it.

The chain, from build to boot:

1. Each kext carries **IOKitPersonalities** — the table of devices it claims:
   PCI vendor, device and class, USB, ACPI `_HID`, device-tree names, HID usages,
   virtio and VMBus. They are generated from the driver's own metadata at build
   time rather than hand-written, so they cannot drift from the driver.
2. `kextd(8)` starts from launchd and pushes those personalities into the
   **in-kernel IOKit catalogue**.
3. On every push the kernel actively **rescans the live PCI tree** and requests
   a load for any device that is present, driver-less, and claimed by the
   catalogue.
4. The kext loads and the device attaches.

::::{only} html
![kextd reads the kernel extensions in /System/Library/Extensions and gives their device lists to the IOKit catalogue in the kernel. The kernel compares the catalogue with the devices it found. For a device with no driver yet it asks kextd for the matching extension, kextd loads it, and the driver attaches.](images/diagrams/driver-loading-dark.png)
::::

::::{only} latex
![kextd reads the kernel extensions in /System/Library/Extensions and gives their device lists to the IOKit catalogue in the kernel. The kernel compares the catalogue with the devices it found. For a device with no driver yet it asks kextd for the matching extension, kextd loads it, and the driver attaches.](images/diagrams/driver-loading-light.png)
::::

Step 3 matters more than it looks. An earlier design only re-checked devices
that a `device_nomatch` event had queued at boot, which was unreliable on real
chipsets — a laptop could boot with its Ethernet and WLAN both present and
neither driver loaded, while qemu worked fine and CI stayed green. The present
scan is authoritative: it looks at what is actually on the bus.

### Storage layers load from the disk

The GEOM layers that FreeBSD loads with `geom_eli_load="YES"` and the like are
kexts too: `GeomEli`, `GeomMirror`, `GeomStripe`, `GeomConcat` and
`GeomMultipath`. Their personalities match the metadata a disk carries rather
than a PCI ID, so when a disk with `geli` or `gmirror` metadata appears, the
matching layer loads by itself. See
**[Disks and Removable Media](disks-and-removable-media.md#encrypted-and-mirrored-disks)**.

### Graphics work the same way

This is worth stating separately, because on FreeBSD graphics is the one driver
everybody configures by hand: install `drm-kmod` from ports, then
`kld_list="i915kms"` in `rc.conf` or `i915kms_load="YES"` in `loader.conf`.

**None of that applies.** The DRM core and the GPU drivers are kexts with
generated IOKitPersonalities like any other, and they go through the same
match → `kextd` → load → bind path. In a VM, `card0` appears with nothing
loaded by hand — the CI boot test asserts exactly that, failing if the device
only shows up after a manual `kextload`.

One consequence to expect: **autoload is asynchronous.** The kernel matcher
hands `kextd` a load request and `kextd` services it on its own schedule, so a
GPU may take a second or two after boot to appear rather than being present the
instant userland starts. That is normal, not a fault.

And the display server usually needs no setup either — for a reason specific to
this project. `drm-kmod` builds the DRM core plus i915, amdgpu and radeon, but
ships **no** bochs, virtio-gpu or vmwgfx driver. On FreeBSD that means a VM has
no KMS driver for its virtual GPU at all, and X falls back to `scfb` or VESA,
usually with a hand-written `xorg.conf` to say so.

NextBSD vendors those missing drivers, so a virtual GPU gets **real KMS** with a
`card0` DRM node. A display server can take the ordinary modesetting path
instead of a fallback, which in practice means no `xorg.conf` to write and no
driver to name — the same "it just works" the physical-GPU case gets on FreeBSD,
extended to the virtual GPUs that are how most people actually run this.

So the diagnostic question is never "did I load the module?" but "does anything
claim this device?":

```sh
pciconf -lv | grep -B3 none     # devices with no driver attached
kextstat                        # what did load
```

If your card shows as `none` and `kextstat` has nothing for it, there is no kext
claiming that device ID — see the tables above for what exists.

## Working with kexts

Loading by hand is for development and debugging; normal operation needs none of
it.

```sh
kextstat                                        # what's loaded right now
kextload   /System/Library/Extensions/Foo.kext
kextunload /System/Library/Extensions/Foo.kext
```

Remember that `kldload` and `kldstat` do **not** exist here — they were
deliberately removed.

## Current limits

Worth knowing before you plan around any of this:

- **The graphics kext series is explicitly experimental.** It builds and boot-tests
  in CI, and `BochsGraphics` is verified binding inside a booted VM, but it is
  young code under active development.
- **arm64 physical graphics means the Raspberry Pi 5 family.** The Intel, AMD,
  Radeon and NVIDIA kexts, and the Bochs and VBoxSVGA drivers, are amd64 only.
  Other arm64 machines get the virtio-gpu and VMware SVGA drivers.
- **SoundWire audio covers one machine**, the Dell XPS 13 9320, and does not
  survive suspend yet.
- **Built-in MIPI laptop cameras have no driver.** USB webcams work.
- **`VMwareGraphics` is untested on VMware's own products**, and Hyper-V has no
  video driver.
- **A driver ships as a kext only if it can load by itself** on the hardware it
  supports. FreeBSD drivers that cannot yet be matched are held back, so some
  hardware FreeBSD supports has no kext here.
- Kexts are built against the exact kernel config and source they will load into,
  so stock FreeBSD `kmod` packages will not load reliably.

## See also

- **[Command Reference](command-reference.md)** — `kextstat`, `kextload`, `ioreg`
- **[Filesystem Layout](filesystem-layout.md)** — why `/boot/kernel` is empty
- **[Raspberry Pi 5](raspberry-pi-5.md)**, **[WLAN Administration](wireless-networking.md)** and **[Bluetooth Administration](bluetooth.md)**
- **[Project Repositories](project-repositories.md)** — [nextbsd-kernel-extensions](https://github.com/nextbsd/nextbsd-kernel-extensions), [nextbsd-kernel-extensions-graphics](https://github.com/nextbsd/nextbsd-kernel-extensions-graphics), [nextbsd-kernel-extensions-nvidia](https://github.com/nextbsd/nextbsd-kernel-extensions-nvidia) and [nextbsd-kernel-extensions-audio](https://github.com/nextbsd/nextbsd-kernel-extensions-audio) build all of the above
