<!-- Made from Keyboard's help book by tools/import-help.py. Edit the book, not this page. -->

# Keyboard

## Keyboard layouts

Keyboard sets which keyboard layouts you type with, how keys repeat, and what some keys do. Its window has three tabs: **Input Sources**, **Keyboard** and **Shortcuts**. Each change takes effect at once.

::::{only} html
![The Keyboard window](../images/help/keyboard-keyboard-window-dark.png)
::::

::::{only} latex
![The Keyboard window](../images/help/keyboard-keyboard-window-light.png)
::::

The **Input Sources** list shows your layouts, up to four. A check mark shows the one in use. The **Input Menu** column shows the short name the Dock uses for it.

- To **add** a layout, click **+**. Choose a layout, and a variant of it if you want one, then click **Add**. Type in the search field to find a layout by name.
- To **remove** one, select it and click **−**. One layout always stays.
- To **use** one, double-click it, or select it and click **Switch To**.
- To **change the order**, drag a layout up or down.

::::{only} html
![Adding a layout: the list of layouts, narrowed by the search field, with the variants of the chosen one](../images/keyboard-add-layout-dark.png)
::::

::::{only} latex
![Adding a layout: the list of layouts, narrowed by the search field, with the variants of the chosen one](../images/keyboard-add-layout-light.png)
::::

## Switching layouts

**Switch layouts with** picks the keys that go to the next layout in the list: **Control+Space**, **Command+Space**, **Option+Shift** or **Caps Lock**, or **None**.

**Show Input menu in Dock** puts the Input menu in the Dock, where you can see and change the layout in use. It shows only when you have two layouts or more.

::::{only} html
![The Dock's Input menu: two layouts, with a check mark beside the one in use](../images/input-menu-dark.png)
::::

::::{only} latex
![The Dock's Input menu: two layouts, with a check mark beside the one in use](../images/input-menu-light.png)
::::

:::{tip}
When Caps Lock switches layouts, it no longer locks capitals, and the Caps Lock setting on the Keyboard tab can't be changed.
:::

## Key repeat and modifier keys

On the **Keyboard** tab:

::::{only} html
![The Keyboard tab: the key repeat and delay sliders, the Try it field, what Caps Lock does, and Swap Command and Option](../images/keyboard-keys-dark.png)
::::

::::{only} latex
![The Keyboard tab: the key repeat and delay sliders, the Try it field, what Caps Lock does, and Swap Command and Option](../images/keyboard-keys-light.png)
::::

- **Key repeat rate** sets how fast a key you hold down repeats. At **Off**, keys don't repeat.
- **Delay until repeat** sets how long you hold a key before it starts repeating.
- **Try it**: hold down a key in this field to feel the new settings.
- **Caps Lock key** makes Caps Lock work as a **Control** or an **Escape** key, or do nothing at all.
- **Swap Command and Option** is for PC keyboards: the Alt key beside the space bar becomes Command, and the Windows key becomes Option, as on a Mac keyboard.

The **Shortcuts** tab lists the keys the whole system uses, such as `⌘Tab` to go to the next app and `⌘Q` to quit one. They can't be changed yet. While you use a layout that isn't Latin, Command shortcuts type as if the first Latin layout in your list were in use.

::::{only} html
![The Shortcuts tab: the keys the whole system uses and what each one does](../images/keyboard-shortcuts-dark.png)
::::

::::{only} latex
![The Shortcuts tab: the keys the whole system uses and what each one does](../images/keyboard-shortcuts-light.png)
::::

**Defaults** puts every setting back to NextBSD's own. **Revert** puts them back to what they were when you opened Keyboard.

## If something doesn't work

- **"WindowServer isn't running"**: the controls are dimmed. Keyboard connects by itself when WindowServer starts.
- **"Only the user logged in at the display can change the keyboard settings"**: change them from the account that is logged in at the screen, not from another login.
- **"WindowServer couldn't make a keymap of that layout"**: that layout can't be used. Choose another one.
- **The + button is dimmed**: you already have four layouts. Remove one first.
- **Show Input menu in Dock is dimmed**: the Dock has no Input menu to show.
