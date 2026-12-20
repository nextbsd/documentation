<!-- Made from Terminal's help book by tools/import-help.py. Edit the book, not this page. -->

# Terminal

## Terminal windows

Each Terminal window is a session of its own: a shell, started in your home folder, that runs the commands you type. The window's title shows the folder the shell is in and, while a command runs, its name.

::::{only} html
![The Terminal window](../images/help/terminal-terminal-window-dark.png)
::::

::::{only} latex
![The Terminal window](../images/help/terminal-terminal-window-light.png)
::::

**Session › New Terminal** opens another window with its own shell. **New Terminal in Directory…** asks for a folder and starts the shell there.

New windows are 80 columns by 25 rows. Drag a window's edge to resize it: while you drag, the middle of the window shows how many columns and rows it will have, and what is running is told the new size.

**Session › Close Terminal** puts the last window you used away without ending its shell; the same item, now named **Open Terminal**, brings it back. Minimizing or hiding Terminal also keeps every shell running.

The shell is the one in your `SHELL` setting, else your account's shell, else `/bin/sh`.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⌘N`
  - New Terminal
* - `⌘O`
  - New Terminal in a folder you choose
* - `⌘T`
  - Close or open the last Terminal window, keeping its shell
* - `⌘W`
  - Close Session
* - `⌘C` `⌘V`
  - Copy, Paste
* - `⌘A`
  - Select All
* - `⌘M`
  - Minimize
* - `⌘,`
  - Preferences
* - `⇧Page Up` `⇧Page Down`
  - Scroll back and forward a screen
:::

:::{tip}
Menu shortcuts use the Command key. On a PC keyboard that is the Start (Windows) key. Control keys, such as `Control-C`, go to the shell.
:::

## Scrolling, selecting and copying

Lines that scroll off the top are kept, 5,000 of them unless you change it in Preferences. The scroller beside the text, the mouse wheel or trackpad, and `⇧Page Up` and `⇧Page Down` go back through them. The scroller is at the left with the NeXT scroller style and at the right with the Mac or Windows style (Workspace Preferences).

While you read back, new output doesn't move what you are reading. Typing or pasting takes you back to the bottom.

**Selecting and copying**

- Drag across text to select it, then choose **Edit › Copy** (`⌘C`). Copy leaves out spaces at the ends of lines and joins lines that were only wrapped to fit the window.
- **Edit › Paste** (`⌘V`) types what you copied into the shell. Pasting several lines can run several commands.
- Clicking with the middle button pastes the text you last selected, without copying it first.
- Click with the right button for **Copy**, **Paste**, **Select All** and **Restart Terminal**.

:::{note}
Some programs, such as editors and `top`, use the mouse themselves. Hold `Shift` to select, scroll or use the right-click menu in Terminal instead.
:::

## Closing sessions and quitting

**Session › Close Session** (`⌘W`), or the window's close button, ends that window's shell and whatever it is running. **Quit** (`⌘Q`) ends every session.

When a command is still running, Terminal asks first: **Close terminal session?** or **Quit Terminal?** A shell waiting for a command doesn't count. You can turn this question off in a profile.

**When the shell ends**

When you type `exit`, what was on the screen stays, with **\[Shell exited. Press Return to start a new shell.\]** Press `Return` for a new shell in the same window. To close the window instead, turn on **Close terminal session when process exits** in Preferences.

**Session › Restart Shell** ends the shell, clears the window and its history, and starts a new shell in the folder the window began in.

## Preferences and profiles

**Terminal › Preferences…** (`⌘,`) keeps its settings in **profiles**. Your settings start in the profile named **Default**. Choose a profile from the list to change it: changes are saved at once, and windows using that profile follow straight away.

::::{only} html
![Terminal's Preferences: the Default profile's font, colours, cursor and window size, and the profile list with its buttons](../images/terminal-preferences-dark.png)
::::

::::{only} latex
![Terminal's Preferences: the Default profile's font, colours, cursor and window size, and the profile list with its buttons](../images/terminal-preferences-light.png)
::::

Each profile has:

- **Font**: a fixed-pitch font from 6 to 72 points, chosen in the Fonts panel. Other fonts are refused with a beep.
- **Foreground**, **Background** and **Cursor color**. Colours that programs ask for themselves are kept.
- **Cursor shape**: filled block, outline block, vertical line, underline, or **Program controlled**. **Blink active cursor** lets programs make it blink.
- **History lines**: how many lines are kept to scroll back to, 0 to 50,000.
- **Audible bell**.
- **New window size** in columns and rows, 2 to 1,000 each, for windows opened from now on.
- **Close terminal session when process exits**, off at first.
- **Confirm closing sessions with running jobs** and **Show running process in window title**, both on at first.
- The see-through background settings: see [See-through windows](#see-through-windows).

**Restore Defaults** puts the chosen profile's settings back as they were at first.

**Profile buttons**

:::{list-table}
:header-rows: 0

* - **Save Copy…**
  - A new profile, named in the field below the list, with this one's settings
* - **Rename**
  - Gives it the name in the field
* - **Delete…**
  - Removes it; its windows go back to Default
* - **Use as Default**
  - New windows use this profile
* - **Open New Terminal**
  - A window with this profile, once
* - **Apply to Current Terminal**
  - The last window you used switches to it
:::

:::{tip}
Default can't be renamed or deleted.
:::

### See-through windows

A profile can let the desktop and the windows behind Terminal show through its background. Text, the cursor, selections and colours that programs set stay solid.

- **Enable transparency** turns it on or off. Turning it off keeps the amount you chose.
- **Background transparency**: left is a solid background, right shows more of what's behind. The **Background** colour tints it.

::::{only} html
![A see-through Terminal window with a File Viewer showing through its background](../images/terminal-transparent-dark.png)
::::

::::{only} latex
![A see-through Terminal window with a File Viewer showing through its background](../images/terminal-transparent-light.png)
::::

On NextBSD's own desktop, transparency is on at first, a little. Where Terminal has to take a picture of what's behind it (on X11), it is off at first, and two more settings decide how often:

- **Sample interval**: every 1 to 10 seconds, 5 at first.
- **Sample only when window moves**: once at the start, then only after you move the window.

## What Terminal can show

Terminal understands what VT100 and VT220 terminals did and much of xterm's: moving the cursor, full-screen programs such as `vim`, `less` and `top`, function keys, the mouse, 256 colours and full colour, bold, italic, underlined and struck-through text, and UTF-8, wide and combining characters. Programs are told the terminal is `xterm-256color`.

It doesn't show pictures in the terminal (sixel and the like), make links clickable, let programs change the window's title or size, or read the clipboard for them. Right-to-left text and scripts that need shaping may not come out right; how much of Unicode shows depends on your fonts.

If Terminal can't start a shell, it says why and closes the window.
