# System Requirements

| | Server | Desktop |
|---|---|---|
| **Memory, at least** | 512 MB | 1 GB |
| **Memory, recommended** | 1 GB or more | 4 GB or more |
| **Disk** | 32 GB | 32 GB |
| **Processor** | 64-bit Intel or AMD, or a supported 64-bit ARM computer | The same |

The minimums are what it takes to start and sign in. Browsing the web, building apps in Software and running [jails](apps/server.md#jails) all need more.

## Processor

- **amd64:** any 64-bit Intel or AMD PC, starting with UEFI or BIOS.
- **arm64:** the Raspberry Pi 5, 500 and 500+, and virtual machines, for example on an Apple silicon Mac. NextBSD doesn't run directly on Apple silicon, or on earlier Raspberry Pi models.

## Memory

These were measured on build 277 (arm64) in a virtual machine, just after signing in, with nothing else open:

| | Memory given | Free |
|---|--:|--:|
| Server, installed | 512 MB | 249 MB |
| Server, installed | 1 GB | 745 MB |
| Desktop, installed | 1 GB | 399 MB |
| Desktop, installed | 2 GB | 1.4 GB |

NextBSD has no swap unless you turn it on, so a computer that runs out of memory has to quit something. See [Memory, Swap and Crash Dumps](memory-swap-and-crash-dumps.md).

When you run from the live image, files you change and packages you install are kept in memory. Install to a disk before installing anything large.

## Disk

The installer needs a disk of at least 32 GB. The system itself is much smaller. On build 277 (arm64), a new install took:

| | Space used |
|---|--:|
| Server | 340 MB |
| Desktop | 670 MB |

That is the space on disk, after ZFS compresses it. Each update you keep to go back to takes about as much again. See [Updates and Boot Environments](updates-and-boot-environments.md#space).

## Graphics and other hardware

The desktop runs on Intel, AMD and NVIDIA graphics, on the Raspberry Pi 5 family, and in virtual machines. [Hardware Support](hardware-support.md) lists the drivers, and what doesn't work yet.
