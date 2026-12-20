# Project Repositories

NextBSD is assembled from a chain of repositories. Each publishes a rolling
`continuous` artifact that the next stage uses. The last two stages, the packages
and the images, are started by hand when a set of changes is ready.

This page is for people who want to contribute or understand the build. If you
just want to *use* NextBSD, [Getting Started](getting-started.md) is the page you
want.

## The chain

```
nextbsd-toolchain → nextbsd-freebsd-compat (base) ─┐
                                                   ├→ nextbsd-userland ─┐
                    nextbsd-kernel → extensions ───┘                    │
                                                                        ├→ nextbsd-pkg → nextbsd
                    GNUstep, theme and apps → nextbsd-desktop ──────────┘  (packages)    (images)
```

## What each repo owns

| Repository | Owns |
|---|---|
| **[nextbsd](https://github.com/nextbsd/nextbsd)** | Assembles the bootable image and ISO. Start here — its README and `PORTING.md` are the best overview. |
| **[nextbsd-kernel](https://github.com/nextbsd/nextbsd-kernel)** | The kernel, as patches plus an overlay on FreeBSD. The FreeBSD tree is never forked in place. Kernel config lives in `config/NEXTBSD`. |
| **[nextbsd-kernel-extensions](https://github.com/nextbsd/nextbsd-kernel-extensions)** | The FreeBSD drivers, filesystems and GEOM layers that ship as kexts instead of being compiled in: network and WLAN drivers, the `Wlan` family, AutoFS, `GeomEli` and the other GEOM layers. Built against the kernel SDK. |
| **[nextbsd-kernel-extensions-graphics](https://github.com/nextbsd/nextbsd-kernel-extensions-graphics)** | Graphics kexts (drm-kmod), built against the kernel SDK. |
| **[nextbsd-kernel-extensions-audio](https://github.com/nextbsd/nextbsd-kernel-extensions-audio)** | Audio kexts, including Intel SOF and SoundWire. |
| **[nextbsd-kernel-extensions-nvidia](https://github.com/nextbsd/nextbsd-kernel-extensions-nvidia)** | The NVIDIA kexts and their userland bundle (amd64). |
| **[nextbsd-userland](https://github.com/nextbsd/nextbsd-userland)** | The Darwin system layer — Mach, launchd, configd, CoreFoundation, IOKit and their daemons. Also the installer. |
| **[nextbsd-freebsd-compat](https://github.com/nextbsd/nextbsd-freebsd-compat)** | The curated FreeBSD-source base userland, built from a srclist. |
| **[nextbsd-pkg](https://github.com/nextbsd/nextbsd-pkg)** | Turns the above artifacts into `pkg(8)` packages and publishes a flat repo. |
| **[nextbsd-desktop](https://github.com/nextbsd/nextbsd-desktop)** | Gathers the desktop: GNUstep, the theme, WindowServer and the apps. |
| **[nextbsd-gnustep](https://github.com/nextbsd/nextbsd-gnustep)** | Builds GNUstep from the `libs-` and `tools-` repositories. |
| **[nextbsd-theme](https://github.com/nextbsd/nextbsd-theme)** | The desktop's theme, icons and fonts. |
| **[nextbsd-mesa](https://github.com/nextbsd/nextbsd-mesa)**, **[nextbsd-xlibs](https://github.com/nextbsd/nextbsd-xlibs)**, **[nextbsd-xlibre](https://github.com/nextbsd/nextbsd-xlibre)** | OpenGL and Vulkan, the X libraries, and the X server for X programs. |
| The `apps-` repositories | One for each app: Workspace, Dock, WindowServer, Settings, Software, Server and the rest. |
| **[nextbsd-contrib](https://github.com/nextbsd/nextbsd-contrib)** | Programs from other projects that are part of the base system, such as sudo and zsh. |
| **[nextbsd-ci](https://github.com/nextbsd/nextbsd-ci)** | The boot and install tests every repository shares. |
| **[nextbsd-overlays](https://github.com/nextbsd/nextbsd-overlays)** | System configuration: `/etc` and the loader's settings. The system's own files are packaged, so updates replace them; the rest is only added if it's missing. |
| **[nextbsd-toolchain](https://github.com/nextbsd/nextbsd-toolchain)** | Cross-build toolchain containers for every NextBSD build (renamed from nextbsd-kernel-toolchain; the image is still `ghcr.io/nextbsd/nextbsd-kernel-toolchain`). |

## How the build actually runs

Everything runs on GitHub Actions' **Linux runners** — there is no FreeBSD
hardware in the loop.

- The **kernel** and the **from-source base** are cross-compiled on Linux with a
  FreeBSD cross-toolchain (clang `-target …-freebsd`) in a prebuilt container, so
  those stages never need a FreeBSD host.
- **Image assembly** (`build.sh` in the `nextbsd` repo) runs inside a **FreeBSD
  VM** on that same Linux runner, because it needs a real FreeBSD userland for
  `makefs` and `mkimg`. That stage also boot-tests the result and refreshes the
  `continuous` release when `main` builds successfully.
- **`pkg` runs in a FreeBSD VM** too; the Linux runner only moves artifacts.

Because the kernel and base arrive as published artifacts, `build.sh` is a CI
orchestration step rather than a standalone local build command.

## Where the userland comes from

The userland is split deliberately:

**From Darwin source** (things with no FreeBSD equivalent) — `libmach`,
`libdispatch`, `libxpc`, `liblaunch`, `libCoreFoundation`, `launchd`, `configd`,
`libIOKit`, `kext_tools`, `Libnotify`, the syslog/ASL stack, `IPConfiguration`,
`mDNSResponder`, `DiskArbitration`, `hostnamed`.

**From FreeBSD source** (generic POSIX tools) — `file_cmds`, `shell_cmds`,
`text_cmds`, `adv_cmds`, `system_cmds`. Apple's versions buy nothing over
FreeBSD's for these, so they come from curated FreeBSD source synced to the
releng train.

## Versioning

NextBSD's version is the kernel release, **27.0.0** (`uname -r`). The matching
version number, **2700000**, is `__FreeBSD_version`, `kern.osreldate` and
`uname -K`, and NextBSD's packages are built for the package ABI
**`NextBSD:27:<arch>`**. The compiler triple stays `*-freebsd15.1`.

Kernel extensions are tied to the kernel's **ABI version**, 27.0, not to one exact
kernel build. Each kext's `Info.plist` carries `NBSDKernelABIVersion`, and
`kextload` and `kextd` load it only when that matches the running kernel's
release. The ABI version is raised by hand (27.1.0, ...) when a kernel change
needs every kext rebuilt.

Each image is also stamped with one UTC timestamp, `YYYYMMDD-HHMMSS`, shared by
the image name, `/etc/os-release` and `nextbsd-version`. The kernel and userland
build in separate repos at different times, so the exact kernel build is in
`uname -v` instead
(`root:nextbsd-kernel-<commit>~<attempt>/RELEASE_<ARCH>`).

## Contributing

- **[Discussions](https://github.com/orgs/nextbsd/discussions)** — design questions, ideas, help
- **[Issues](https://github.com/nextbsd/nextbsd/issues)** — bugs
- Pull requests go to the repository that owns the code — the table above says which.

Kernel and kext changes deserve testing on a real VM before merge, not just green
CI. The console and newbus paths fail in ways CI cannot observe.
