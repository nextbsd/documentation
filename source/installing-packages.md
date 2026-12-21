# Installing Packages

NextBSD uses **`pkg(8)`** as its package manager, with its own package repository.
Everything NextBSD publishes comes from there: the OS itself and the optional base
packages.

NextBSD's packages are built for NextBSD's own ABI, **`NextBSD:27:<arch>`**. To find
and install apps, use [Software](apps/software.md). For programs from FreeBSD's
packages, see [FreeBSD packages](#freebsd-packages).

## Repositories

**Nothing to set up.** Every published `.img` and `.iso` ships the NextBSD repository
enabled, so `pkg` works the moment you boot:

| File | What it is |
|---|---|
| `/private/etc/pkg/NextBSD.conf` | The NextBSD repository: the OS and the optional base packages |
| `/private/etc/pkg.conf` | pkg's settings |

NextBSD's own configuration lives in `/private/etc`, like the rest of the system's
configuration. NextBSD publishes only base packages (the core OS and the optional
base packages below), and doesn't configure any other repository.

`NextBSD.conf` is a link to one of the files in `/private/etc/pkg/channels/`:
`continuous.conf`, `beta.conf` or `release.conf`, each pointing at that channel's
packages for the machine's architecture. The link is the channel the computer
follows, the one it was installed from unless you switched (see
[Channels](updates-and-boot-environments.md#channels)). Updates replace the files in
`channels/`, and never touch the link.

### How pkg works on NextBSD

The `pkg` you run is NextBSD's build of pkg 2.8.4, and it only ever comes from the
NextBSD repository:

- **ABI.** pkg works out the system's ABI, `NextBSD:27:<arch>`, by itself, and only
  installs packages built for it. `pkg config ABI` prints it.
- **Configuration** is read from `/private/etc/pkg.conf` and the repository in
  `/private/etc/pkg/`.
- **pkg itself** only ever comes from the NextBSD repository. `pkg upgrade` never
  replaces it from any other repository.

## Updating the OS

```sh
pkg update
pkg upgrade                       # rolling: picks up each new snapshot
```

On the Desktop, [Update](apps/update.md) does the same with a click. On a ZFS install
both put the new version in its own boot environment, so you can go back; see
[Updates and Boot Environments](updates-and-boot-environments.md).

### Server and Desktop

Two packages stand for the two kinds of NextBSD. Everything else comes with them.

| Package | What it brings |
|---|---|
| `NextBSD-server` | The operating system: `NextBSD-kernel`, `NextBSD-kernel-extensions`, `NextBSD-kernel-extensions-graphics`, `NextBSD-freebsd-compat` (the base), `NextBSD-userland` (launchd, configd and the other Darwin parts), `NextBSD-contrib` (sudo, zsh, pico and more), `NextBSD-bootloader` and `pkg` |
| `NextBSD-desktop` | `NextBSD-server`, plus the desktop and its apps (`NextBSD-desktop-apps`), `NextBSD-gnustep`, the display, X and printing packages, and the compiler (`NextBSD-toolchain`) |

To turn a Server into a Desktop:

```sh
pkg install NextBSD-desktop
```

Every `NextBSD-*` package, and `pkg`, is marked **vital**: `pkg delete` refuses to
remove it unless you add `-f`.

## Optional base packages

The Desktop already has all of these. On a Server they are optional: install the ones
you want by name. They're installed into `/usr` and `/usr/X11` (not `/usr/local`), and
upgraded by `pkg upgrade` with the rest.

| Package | What it gives you | Also installs | Size (amd64) |
|---|---|---|--:|
| `NextBSD-xlibre` | The X server (XLibre 25.1.9), drivers and tools | displayserver-support, xlibs, mesa, mesa-x11 | 23 MB |
| `NextBSD-mesa` | OpenGL, EGL and GBM without X (Mesa, libglvnd, GLU) | displayserver-support | 94 MB |
| `NextBSD-mesa-x11` | Mesa's X parts: GLX, `libGL` and the X11 EGL platform | mesa, xlibs | 2 MB |
| `NextBSD-xlibs` | X client libraries (libX11, libxcb, ...) | displayserver-support | 14 MB |
| `NextBSD-displayserver-support` | Libraries shared by display servers: libdrm, freetype, fontconfig, libxkbcommon, libinput | — | 11 MB |
| `NextBSD-gnustep-support` | Libraries GNUstep needs: image formats, GnuTLS, cairo, sound, SQLite, FFmpeg | displayserver-support, xlibs | 30 MB |
| `NextBSD-printing-support` | Printing (Apple's CUPS) | gnustep-support | 13 MB |
| `NextBSD-toolchain` | The on-machine compiler and build tools: clang/lld 19.1.7, gmake, pkgconf, Git, CMake, autoconf, automake, libtool | — | 287 MB |

Sizes are rounded installed sizes and don't include what a package also installs.

For example, to get a working X server:

```sh
pkg install NextBSD-xlibre
```

The X server is installed with a launchd agent, `org.nextbsd.xlibre`, that is
disabled by default.

To build software on the machine itself:

```sh
pkg install NextBSD-toolchain
```

Optional base packages are vital like the rest of the OS, so removing one takes
`-f`: `pkg delete -f NextBSD-toolchain`.

> **Packages are currently unsigned.** `NextBSD.conf` sets `signature_type: none`, so
> `pkg` can't verify authenticity. Signing is one of the remaining pre-production
> steps.

## Everyday package use

```sh
pkg update                        # refresh the repository catalogue
pkg search NextBSD-               # list what the NextBSD repository offers
pkg install NextBSD-printing-support
pkg info                          # what's installed
pkg info -l NextBSD-xlibre        # what files a package owns
pkg upgrade                       # update everything
pkg autoremove                    # drop orphaned dependencies
```

## Keeping a system current

27.0 is a beta. `pkg upgrade` follows the computer's channel: the **Public Beta**
if you installed from the Public Beta images, or **Continuous**, the latest packages,
published as they are built. `serveradmin update channel` shows which one, and
[Channels](updates-and-boot-environments.md#channels) explains how to switch.

Check what you are running:

```sh
sw_vers               # version and build
uname -r              # NextBSD's release, 27.0.0
uname -K              # NextBSD's version number, 2700000
```

## FreeBSD packages

FreeBSD's packages are built for FreeBSD, and don't belong in NextBSD's own system: one
can replace a library that NextBSD's programs need. Don't add FreeBSD's repository to
NextBSD's `pkg`. There are two places for them instead:

- **A program you use yourself:** install it in the FreeBSD root, and run it like any
  other. See [Running FreeBSD Applications](running-freebsd-applications.md).
- **A service, such as a web server:** give it a jail, with its own name on the network.
  See [Server](apps/server.md#jails).
