<!-- Made from XLibre's help book by tools/import-help.py. Edit the book, not this page. -->

# XLibre

## Running X11 programs

XLibre runs X11 programs, written for Linux and BSD desktops, beside NextBSD's own apps. Open XLibre and it opens an **xterm**: programs you start from there, such as `xclock` or `firefox`, open their windows on the desktop.

::::{only} html
![The XLibre window](../images/help/xlibre-xlibre-windows-dark.png)
::::

::::{only} latex
![The XLibre window](../images/help/xlibre-xlibre-windows-light.png)
::::

**Applications › xterm** (`⌘N`) opens another xterm. Other programs you add are listed below it: see [Preferences](#preferences).

To open an X11 program from File Viewer, open it with XLibre: XLibre starts if it isn't running, and runs that program instead of an xterm.

:::{note}
Start X11 programs from an xterm, not from Terminal. Only XLibre and the programs it starts know where its X server is.
:::

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⌘N`
  - New xterm
* - `⌘,`
  - Preferences
* - `⌘H`
  - Hide every X11 window
* - `⌘Q`
  - Quit XLibre and its X11 programs
:::

:::{tip}
Menu shortcuts use the Command key. On a PC keyboard that is the Start (Windows) key. They work while an X11 window is in front, too.
:::

## X11 windows

X11 windows get NextBSD title bars, drawn in the desktop's style, and move, stack and tile with your other windows.

- The **close** button asks the program to close the window.
- The **minimize** button minimizes the window as other apps' windows are, into the Dock unless you chose otherwise in Workspace Preferences. Click it there to bring it back.
- The **zoom** button makes the window fill the screen, but for the Dock; click it again for its size before.

All of them belong to XLibre, so its menu stays while you work in one, and **Hide** (`⌘H`) hides them all together.

A program that goes full screen, such as a video player, fills the display it is mostly on. With several displays, X11 programs see each one as its own monitor.

**Quit** (`⌘Q`) asks first while X11 windows are open: **All X11 applications will close.**

## Copy and paste

XLibre passes copied text, rich text and pictures both ways between X11 programs and NextBSD apps:

- What you copy in an X11 program pastes in NextBSD apps with `⌘V`, and what you copy in a NextBSD app pastes in X11 programs.
- Text you select in an X11 program, which X11 pastes with the middle button, is shared with NextBSD apps' middle-button paste too.
- In xterm, just selecting text copies it, so `⌘V` pastes it in other apps. Turn this off in Preferences.

## Preferences

**Info › Preferences…** (`⌘,`):

- **Run when XLibre starts**: the command XLibre runs when it opens, `/usr/X11/bin/xterm` at first. Add options after it, such as `xclock -digital`. Leave it empty to start nothing.
- **Copy xterm selections to the clipboard**, on at first. xterms opened after you change it follow it.
- **Open in low resolution**, off at first. On a HiDPI display, X11 programs normally draw at its full sharpness. With this on, they draw at the ordinary size and are scaled up, which some older programs need. It takes effect the next time XLibre opens.

**More programs in the Applications menu**

The `XLibreApplications` setting adds programs below xterm. Each one is a command, or a name, a command and a shortcut key. In an xterm:

```text
defaults write org.nextbsd.XLibre XLibreApplications '("xclock", {Name = "Clock"; Command = "xclock -digital"; Key = "k";})'
```

They are listed the next time XLibre opens. The command replaces any you added before.

## If something doesn't work

- **There is no X server at …** XLibre.app is missing its X server, `Xnextbsd`, which belongs in its Resources folder.
- **xauth isn't installed.** XLibre needs `xauth` in `/usr/X11/bin` to keep its X server private to you.
- **The X server quit while starting.** Its messages are in XLibre's log. Try again; if it keeps happening, report it with those messages.
- **XLibre quits by itself.** When its X server stops, XLibre quits, and its X11 programs close.
- **A program says it can't open the display.** It was started from Terminal or another app. Start it from an xterm or the Applications menu.
- **Screen sharing shows black.** An X11 program that shares or records the screen, such as Firefox in a video call, is asked about first, by its own name. Allow it in the Screen Recording question.
