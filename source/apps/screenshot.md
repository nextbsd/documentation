<!-- Made from Screenshot's help book by tools/import-help.py. Edit the book, not this page. -->

# Screenshot

## Taking a screenshot

Screenshot takes pictures of the screen, of a window or of part of the screen, and records the screen as a movie. The keys work in every app.

`⇧⌘5`, or opening Screenshot, shows the Screenshot toolbar:

::::{only} html
![The Screenshot window](../images/help/screenshot-screenshot-window-dark.png)
::::

::::{only} latex
![The Screenshot window](../images/help/screenshot-screenshot-window-light.png)
::::

With `⇧⌘4`, the screen dims and you drag across the part you want. Press `Space` to pick a window instead, and click it.

A picture is saved on the Desktop, as a PNG file named with the date and time, such as “Screenshot 2026-11-27 at 21.04.07.png”. A thumbnail of it slides into the bottom right corner of the screen for a few seconds:

::::{only} html
![The thumbnail of a new screenshot in the bottom right corner of the screen](../images/screenshot-thumbnail-dark.png)
::::

::::{only} latex
![The thumbnail of a new screenshot in the bottom right corner of the screen](../images/screenshot-thumbnail-light.png)
::::

- Click it to open the picture.
- Drag it into a document or a folder to put the picture there.
- Or let it go: the picture is already saved.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⇧⌘3` or `Print Screen`
  - The whole screen, at once
* - `⇧⌘4`
  - Drag to choose part of the screen
* - `⇧⌘4` then `Space`
  - Choose a window instead
* - `⇧⌘5`
  - The Screenshot toolbar
* - `Control` with any of them
  - Copy the picture instead of saving it
* - `Esc`
  - Cancel
:::

:::{tip}
Menu shortcuts use the Command key. On a PC keyboard that is the Start (Windows) key.
:::

## The Screenshot toolbar

Press `⇧⌘5`, or open Screenshot, to show the toolbar over the dimmed screen.

From the left: **×** closes it. Then choose what to take: the **screen**, a **window** or a **selection**, or **record** the screen or a selection. Click **Capture** (or **Record**), or press `Return`.

A selection is a dashed rectangle with its size in the middle. Drag its handles to resize it, drag inside it to move it, or drag anywhere else to draw a new one.

::::{only} html
![The Screenshot toolbar under the dimmed screen, with a selection over part of a window and its size in the middle](../images/screenshot-selection-dark.png)
::::

::::{only} latex
![The Screenshot toolbar under the dimmed screen, with a selection over part of a window and its size in the middle](../images/screenshot-selection-light.png)
::::

**Options**

- **Save to**: the Desktop, Documents, the Clipboard, or another folder you choose.
- **Timer**: none, 5 or 10 seconds before the picture is taken.
- **Microphone**: the sound for recordings, or none.
- **Show the Pointer** in the picture, **Show the Thumbnail** after it, and **Remember the Last Selection** for next time.
- **Screenshot Help** closes the toolbar and opens this book.

::::{only} html
![The toolbar's Options menu: where to save, the timer, the microphone, and the pointer, thumbnail and last selection settings](../images/screenshot-options-dark.png)
::::

::::{only} latex
![The toolbar's Options menu: where to save, the timer, the microphone, and the pointer, thumbnail and last selection settings](../images/screenshot-options-light.png)
::::

Screenshot keeps your choices for next time.

## Recording the screen

- Press `⇧⌘5`, choose to record the screen or a selection, and click **Record**.
- While it records, a red dot, the time and a stop button show in the Dock (in the menu bar in the Mac style, on the taskbar in the Windows style). Click stop to end it. `⇧⌘5` while recording also shows **Stop**.
- The recording is saved as a QuickTime movie, such as “Screen Recording 2026-11-27 at 21.04.07.mov”, where pictures go, or on the Desktop when pictures go to the clipboard. It opens when you stop.
- To record sound too, choose a microphone in **Options**.

::::{only} html
![The Dock while the screen is recorded: a red dot, the time and the stop button](../images/screenshot-recording-dark.png)
::::

::::{only} latex
![The Dock while the screen is recorded: a red dot, the time and the stop button](../images/screenshot-recording-light.png)
::::

## If something doesn't work

- **Screen recording isn't allowed for Screenshot**: permission to capture the screen was refused. Installed in /System/Applications, Screenshot doesn't need to ask.
- **The screenshot couldn't be saved**: the folder in **Save to** can't be written to. Choose another one in Options.
- **The recording couldn't start** or **couldn't be saved**: the message says why. The recorder's messages are in Library/Logs/Screenshot.log in your home folder.
