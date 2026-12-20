<!-- Made from Workspace and files's help book by tools/import-help.py. Edit the book, not this page. -->

# Workspace and files

## File Viewer windows

Workspace is the NextBSD file manager. Each File Viewer window shows one folder: the Locations list at the left, the folder's path above the files, and a status line at the bottom.

::::{only} html
![Workspace and files: file viewer windows](../images/help/workspace-file-viewer-dark.png)
::::

::::{only} latex
![Workspace and files: file viewer windows](../images/help/workspace-file-viewer-light.png)
::::

- The **Locations list**: your home folder and its folders, Favorites, the domains and your disks.
- The **path** of the folder. Click a part of it to go there.
- The **search field** finds names in this folder, or in every folder inside it.
- The **status line** counts the items and what's selected.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⌘N`
  - New window
* - `⌘[` `⌘]`
  - Back, Forward
* - `⌘U`
  - Parent folder
* - `⌘G`
  - Go to a folder by its path
* - `⌘F`
  - Search
* - `⌘W`
  - Close the window
:::

:::{tip}
Menu shortcuts use the Command key. On a PC keyboard that is the Start (Windows) key.
:::

### Moving around

- Double-click a folder to open it. Back, Forward, Up and Home are at the left of the toolbar, and in the **Go** menu.
- Click the path above the files to jump to any folder that contains this one.
- **Go → Go to Folder…** takes a path. `Tab` completes folder names, and the field's menu remembers recent folders.
- **File → New Window** and **Open Folder in New Window** give you another viewer with its own history.

### List, Columns and Icons

The **View** menu shows a folder three ways.

| View | Shows |
|---|---|
| **List** `⌘1` | Name, size, kind and date. Click a column title to sort by it. |
| **Columns** `⌘2` | The folders that hold this one, side by side. |
| **Icons** `⌘3` | Large icons. **Larger Icons** `⌘+` and **Smaller Icons** `⌘-` change their size. |

::::{only} html
![A File Viewer in List view: each file's name, size, kind and date, sorted by name](../images/file-viewer-list-dark.png)
::::

::::{only} latex
![A File Viewer in List view: each file's name, size, kind and date, sorted by name](../images/file-viewer-list-light.png)
::::

::::{only} html
![A File Viewer in Columns view: Documents and the Trip folder inside it, side by side](../images/file-viewer-columns-dark.png)
::::

::::{only} latex
![A File Viewer in Columns view: Documents and the Trip folder inside it, side by side](../images/file-viewer-columns-light.png)
::::

- **View → Show Hidden Files** shows names that start with a dot. **Folders First** keeps folders at the top.
- Pictures and movies show thumbnails, which you can turn off in Workspace's Preferences.

### The Locations list

- **Local User** holds your home folder and its standard folders, plus the Trash. **Favorites** holds the folders you add. **Domains** holds Local, Network and System. **Volumes** lists the disks that are connected.
- **File → Add to Favorites** `⌃⌘T` adds the selected folders to Favorites, or the folder you are in when nothing is selected. Favorites appears below Local User once it has a folder in it.
- Drag folders onto the Favorites heading, or between favorites where a line shows, to add them there. Drag a favorite up or down to change the order. A folder is only listed once.
- A favorite whose folder is gone, or on a disk that isn't connected, is greyed out until the folder is back. Right-click a favorite to remove it from the list.
- Dropping files onto a location, favorites included, copies them there.

::::{only} html
![The Locations list with the Trip folder under Favorites, between Local User and Domains](../images/file-viewer-favorites-dark.png)
::::

::::{only} latex
![The Locations list with the Trip folder under Favorites, between Local User and Domains](../images/file-viewer-favorites-light.png)
::::

## Working with files

**Selecting and opening**

- Click to select. `Shift`-click selects a range, and `⌘`-click adds or removes one item. **Edit → Select All** `⌘A` selects everything.
- Double-click a file, or choose **File → Open** `⌘O`, to open it in its application. `⌘↓` opens too, and so does `Return` in the NeXT and Windows styles. When no application is saved for that kind of file, Workspace asks which one to use.
- **File → Open With…** lists the applications with their icons; those that open this kind of file come first. Check **Always open … files with this application** to remember the choice. **Other…** finds an application that isn't listed.

::::{only} html
![Open With: the applications for Notes.txt, with Other…, the box to always use the chosen one, and Cancel and Open](../images/open-with-dark.png)
::::

::::{only} latex
![Open With: the applications for Notes.txt, with Other…, the box to always use the chosen one, and Cancel and Open](../images/open-with-light.png)
::::

**Return opens or renames, by style**

The window style in **Preferences → Desktop** decides what `Return` does, as each system does it:

| Style | `Return` | Also opens | Also renames |
|---|---|---|---|
| **NeXT** | Opens | Double-click, `⌘O`, `⌘↓` | A second click on the name, `F2`, **File → Rename** |
| **Mac** | Renames | Double-click, `⌘O`, `⌘↓` | A second click on the name, `F2`, **File → Rename** |
| **Windows** | Opens | Double-click, `⌘O`, `⌘↓` | `F2`, a second click on the name, **File → Rename** |

The same keys work for the files and disks on the desktop.

**Renaming and new folders**

- Select an item and click its name a second time, press `F2`, or choose **File → Rename**, to edit the name in place. In the Mac style `Return` renames too. While you edit, `Return` keeps the new name and `Esc` keeps the old one.
- Some items can't be renamed, and **Rename** is greyed out for them: the startup disk, other disks, ZFS datasets (such as a home folder of its own), and anything in a folder you can't change, such as **/System**. In a shared folder like **/tmp** you can rename only your own items.
- **File → New Folder** makes a folder called New Folder and lets you name it at once.

### Copying and moving

- Dragging copies. **Edit → Copy** and **Paste** copy too. To move, use **Edit → Cut** and then **Paste**, or **Edit → Move To…** and pick the folder.
- **Duplicate** `⌘D` makes a copy next to the original, called “notes copy.txt”, then “notes copy 2.txt”.
- A copy or move that takes more than a moment shows the Processes window: what is happening, a progress bar, the item being handled, and a Stop button. **Edit → Cancel Work** `⌘.` stops it from the keyboard. Stopping keeps the items already finished, and leaves the item in progress as it was.

::::{only} html
![The Processes window while a large file is copied: the file being copied, how much of it is done, and the Stop button](../images/copy-progress-dark.png)
::::

::::{only} latex
![The Processes window while a large file is copied: the file being copied, how much of it is done, and the Stop button](../images/copy-progress-light.png)
::::

**When the name is taken**

When an item with the same name is already there, Workspace shows both, with their sizes and dates, and asks what to do.

:::{list-table}
:header-rows: 0

* - **Keep Both**
  - The new one gets a number.
* - **Skip**
  - The new one is left out.
* - **Replace**
  - The new one takes its place; the old one is kept beside it.
* - **Stop**
  - Ends the copy or move.
:::

::::{only} html
![The question when the name is taken: the existing Notes.txt and the one being copied, with their sizes and dates, and Stop, Skip, Replace and Keep Both](../images/copy-conflict-dark.png)
::::

::::{only} latex
![The question when the name is taken: the existing Notes.txt and the one being copied, with their sizes and dates, and Stop, Skip, Replace and Keep Both](../images/copy-conflict-light.png)
::::

:::{tip}
Check **Apply to all** to answer once for the rest.
:::

### The Trash and deleting

- **Edit → Move to Trash** moves items to the Trash in your home folder. Open the Trash in the Locations list, or click the Recycler in the Dock, to get them back by moving them out.
- **Edit → Empty Trash** deletes everything in the Trash, after asking. It can't be undone. **Empty Recycler**, in the Recycler's menu in the Dock, does the same.
- **Delete Permanently** removes items at once, after asking. It can't be undone.
- **Edit → Undo** `⌘Z` reverses the last rename, move within the same disk, or new empty folder, as long as nothing has changed since.

## Searching for files

- Type in the search field at the top right. With **This Folder** chosen beside it, it narrows the list to names that contain what you typed. With **Subfolders**, it searches every folder inside this one and lists what it finds with its location.
- **View → Search** `⌘F` puts the cursor in the field. Press `Esc` or clear the field to see the folder again.

::::{only} html
![A search for notes in Documents: the one file found](../images/file-search-dark.png)
::::

::::{only} latex
![A search for notes in Documents: the one file found](../images/file-search-light.png)
::::

:::{note}
Search matches names only, not what is inside files.
:::

## Get Info

- **File → Get Info** `⌘I` opens the Inspector, which follows whatever you select. It shows the icon, name, kind, size, location and dates. Type a new name and press `Return` to rename.
- Its owner, group and Read, Write and Execute boxes change who may use the item; click **Apply** to make the change. Only an item's owner may change its permissions, and only an administrator may change its owner.
- Select several items for a summary of them all.

::::{only} html
![The Inspector for the Trip folder: its icon, name, kind, size, location and dates, then the owner, group and permission boxes with the Apply button](../images/get-info-dark.png)
::::

::::{only} latex
![The Inspector for the Trip folder: its icon, name, kind, size, location and dates, then the owner, group and permission boxes with the Apply button](../images/get-info-light.png)
::::

## Desktop preferences

**Workspace → Preferences… → Desktop** sets how the whole desktop looks and behaves. Changes apply at once, in every app.

**Choose your style** picks a set of settings in one click:

| Style | Gives you |
|---|---|
| **NeXT** | Floating menus at the top left and the Dock down the right, as on NeXTSTEP. |
| **Mac** | A menu bar across the top and a see-through Dock along the bottom. |
| **Windows** | Menus inside each window and a taskbar along the bottom. |

::::{only} html
![Workspace's Preferences, the Desktop tab: the three styles, with Mac chosen, and a menu for each setting below them](../images/styles-dark.png)
::::

::::{only} latex
![Workspace's Preferences, the Desktop tab: the three styles, with Mac chosen, and a menu for each setting below them](../images/styles-light.png)
::::

You can then change any one setting on its own:

- **Dock position**: right, left, top or bottom. With the Mac menu bar the Dock can't be at the top.
- **Menu style**: NeXT's floating menus, a Mac menu bar, or menus in each window.
- **Minimize windows**: into NeXT miniwindows, into the Dock, or as previews.
- **Dock style**, **Scroller style** and **Window style**: the NeXT, Mac or Windows look of each. The window style also decides what `Return` does to a selected file: the Mac style renames it, NeXT and Windows open it.
- **Appearance**: Dark or Light.
- **Desktop icons**: what's in your Desktop folder is always on the desktop. **Files, folders and disks** adds the startup disk, NextBSD, and each disk you connect. The Mac style shows the disks; NeXT and Windows show **Files and folders** only. Icons line up from the top corner, disks first, and move up when one goes away. An icon you drag stays where you put it, until **Clean Up** or **Sort By** lines them all up again.

::::{only} html
![Icons at the right of the desktop, the NextBSD disk first, and the menu that opens when you right-click a file](../images/desktop-icons-dark.png)
::::

::::{only} latex
![Icons at the right of the desktop, the NextBSD disk first, and the menu that opens when you right-click a file](../images/desktop-icons-light.png)
::::

Each setting starts at **Use theme default** (Desktop icons at **Use style default**). Choosing that again goes back to the theme's or the style's choice.

## How Workspace keeps your files safe

- Workspace never replaces an item silently. When you choose **Replace**, the old item is kept beside the new one, named “Workspace replaced item…”, until you remove it. Folders are replaced, never merged.
- A copy is written somewhere private first and only appears when it is complete, so a stopped or failed copy never leaves half a file behind.
- Moving to another disk copies first, checks the copy, and only then removes the original. If anything changed in the meantime, the original is kept and Workspace tells you where.
- When something can't be done, one message lists each item and the reason. When everything works, Workspace says nothing.
