# The wikis, once these docs are live

A list for the cleanup. Nothing is changed in any wiki until the documentation is on www.nextbsd.org.

## nextbsd/nextbsd: replaced by these docs

Every page has a page here. Replace `Home` with a link to the documentation, and remove the rest.

| Wiki page | Page here |
| --- | --- |
| Home, _Sidebar, _Footer | `index.md` |
| Apple-Silicon-Mac-(UTM)-Guide | `apple-silicon-mac-utm-guide.md` |
| Running-FreeBSD-Applications, Running-Linux-Applications, serveradmin, and every other page | the same name in small letters |
| Installing-Gershwin-Desktop | none: the website links to Gershwin |

Links to the wiki from READMEs, the website, the release pages and the apps need to be changed at the same time.

## Other wikis: for developers

These explain how parts were designed. They aren't user documentation and aren't part of these docs.

| Wiki | Keep | Archive: plans and audits for finished work |
| --- | --- | --- |
| nextbsd-userland | Home, How-Sound-Works, SettingsHelper, Source-Repo-Conventions, Linux-chroot-glibc-nss-module, Linux-users-in-chroot, Settings-Apps-Design | The `E…` pages (audits, plans, directions, designs) |
| nextbsd-kernel | Home, Kernel-Event-Socket-PF_SYSTEM, Linux-pty-ptmx | Mach-Stage-2-Plan |
| nextbsd-kernel-extensions-graphics | All | |
| nextbsd-kernel-extensions-audio | Home, E39-Audio-Design | E39-Audio-Plan |
| nextbsd-pkg | All | |
| nextbsd-ci | Home | Test-Infrastructure-Assessment |
| apps-software | All | |
| apps-xlibre | Home | XLibre-on-WindowServer-Plan |
| apps-browser | | All: Browser moved to webkit-on-gnustep |
