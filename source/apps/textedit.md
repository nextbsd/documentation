<!-- Made from TextEdit's help book by tools/import-help.py. Edit the book, not this page. -->

# TextEdit

## Writing in TextEdit

TextEdit writes and edits text: rich text, with fonts, colours, pictures and links, or plain text, such as notes, lists and settings files. When TextEdit opens on its own, it opens a new, untitled document.

::::{only} html
![The TextEdit window](../images/help/textedit-textedit-window-dark.png)
::::

::::{only} latex
![The TextEdit window](../images/help/textedit-textedit-window-light.png)
::::

Whether new documents start as rich text or plain text is set in [Preferences](#preferences). **Format › Make Plain Text** turns a document into plain text, after asking, since its fonts, colours and pictures are lost; **Make Rich Text** turns plain text into rich text.

In rich text, **Format › Text › Show Ruler** shows the ruler, for margins, tabs and alignment.

**Format › Wrap to Page** shows the document as the pages it will print on, with a zoom menu beside the scroller at the bottom. **Wrap to Window** goes back to text as wide as the window.

**Edit › Undo** and **Redo** take back and redo your changes, one at a time.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⌘N`
  - New document
* - `⌘O`
  - Open
* - `⌘S` `⇧⌘S`
  - Save, Save As
* - `⌘Z` `⇧⌘Z`
  - Undo, Redo
* - `⌘X` `⌘C` `⌘V`
  - Cut, Copy, Paste
* - `⌘A`
  - Select All
* - `⌘F`
  - Find
* - `⌘T`
  - Fonts
* - `⌘B` `⌘I` `⌘U`
  - Bold, Italic, Underline
* - `⇧⌘R`
  - Make Rich Text or Plain Text
* - `⌘P`
  - Print
* - `⌘W`
  - Close the window
:::

:::{tip}
Menu shortcuts use the Command key. On a PC keyboard that is the Start (Windows) key.
:::

## Opening, saving and printing

TextEdit opens plain text files (`.txt`, `.text`, `.md`, `.markdown`, `.log`, `.csv`, `.tsv`, `.conf`, `.cfg`, `.ini`), rich text (`.rtf`) and rich text with pictures and other files in it (`.rtfd`). Double-click one in File Viewer, or choose **Document › Open…**. **Open Recent** lists what you opened lately.

For plain text, the Open panel has a **Plain Text Encoding** menu. Leave it as it is and TextEdit tells UTF-8 and Unicode files by their first bytes, and reads others in the encoding set in Preferences.

**Saving**

- **Save** (`⌘S`) saves the document; the first time, it asks for a name and a place. **Save As…** (`⇧⌘S`) saves it under another name. **Save All** saves every document with changes.
- Rich text is saved as `.rtf`, or as `.rtfd` when it has pictures or files in it. Plain text is saved with the encoding you choose in the Save panel.
- **Revert To Saved** throws away your changes, after asking, and goes back to the saved file. **Reread** reads the file again from the disk, when it has no unsaved changes.
- Closing a window or quitting with unsaved changes asks whether to save them first.

**Printing**

**Page Layout…** (`⇧⌘P`) sets the paper size and orientation. **Print…** (`⌘P`) prints the document.

## Fonts, styles and formatting

In a rich text document, the **Format** menu changes the text you select, or what you type next.

- **Format › Font**: the Fonts panel, **Bold**, **Italic**, **Underline**, **Larger** and **Smaller**, **Colors…**, and **Kern**, **Ligature** and **Baseline** (superscript, subscript, raise and lower). **Copy Font** and **Paste Font** give one piece of text another's look.
- **Format › Text**: align left, centre or right, the ruler, and **Copy Ruler** and **Paste Ruler** for a paragraph's margins and tabs.
- **Allow Hyphenation** lets TextEdit split long words at the ends of lines.

::::{only} html
![The Font Panel beside a document: the families, typefaces and sizes](../images/textedit-fonts-dark.png)
::::

::::{only} latex
![The Font Panel beside a document: the families, typefaces and sizes](../images/textedit-fonts-light.png)
::::

**Links and attachments**

**Edit › Add Link…** (`⌘K`) makes the selected text a link: type the address and click **Set**, or click **Remove** to make it plain text again.

**Edit › Attach Files…** puts files or folders into the document where the cursor is. A plain text document becomes rich text. You can also drag files into a rich text document. Save it as `.rtfd` to keep them; double-click one in a saved document to open it.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⌘T`
  - Fonts panel
* - `⇧⌘C`
  - Colours panel
* - `⌘=` `⌘-`
  - Larger, Smaller
* - `⌘{` `⌘\|` `⌘}`
  - Align left, centre, right
* - `⌘K`
  - Add a link
* - `⌘0` to `⌘9`
  - The first ten styles
:::

### Styles

A style is a set of fonts, sizes and colours with a name. TextEdit starts with three: **Body**, **Header** and **Footer**, with nothing set in them yet. They are listed in **Format › Styles**, and the first ten have the shortcuts `⌘0` to `⌘9`.

**Format › Styles › Styles Panel…** lists them, each drawn in its own look:

- **Set** gives the chosen style the look of the selected text.
- **Apply** gives the selected text the chosen style, or, with nothing selected, what you type next.
- **Clear** takes all formatting off the selected text.
- **Add** adds a style named “New Style”; double-click a name to change it. **Remove** deletes the chosen style.

Styles are kept for you, not in the document: they are there in every document you open.

## Finding text and spelling

**Edit › Find › Find Panel…** (`⌘F`) looks for text in the document and can replace it.

::::{only} html
![The Find Panel over a document: the text to find, the text to replace it with, the options, and the Replace All, Replace, Replace & Find, Previous and Next buttons](../images/textedit-find-dark.png)
::::

::::{only} latex
![The Find Panel over a document: the text to find, the text to replace it with, the options, and the Replace All, Replace, Replace & Find, Previous and Next buttons](../images/textedit-find-light.png)
::::

- **Find Next** and **Find Previous** go to the next or the last place the text is, without the panel.
- **Enter Selection** puts the selected text in the panel's search field, ready for Find Next.
- **Jump To Selection** scrolls back to the selected text.

**Spelling**

**Edit › Check Spelling** (`⌘;`) selects the next word it doesn't know. **Edit › Spelling…** (`⌘:`) opens the Spelling panel, with suggestions to choose from.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⌘F`
  - Find panel
* - `⌘G`
  - Find Next
* - `⌘D`
  - Find Previous
* - `⌘E`
  - Look for the selected text
* - `⌘J`
  - Scroll to the selection
* - `⌘:`
  - Spelling panel
* - `⌘;`
  - Check Spelling
:::

## Preferences

**Info › Preferences…** sets how new documents start and how files are saved.

- **New Document Format**: **Rich text** (at first) or **Plain text**.
- **Fonts**: the font for rich text and the one for plain text. Click **Set…** and choose one in the Fonts panel.
- **Window Size**: how wide new windows are in characters and how tall in lines; 80 by 30 at first.
- **Plain Text Encoding**: the encoding plain text is read and saved in when nothing else says. **Append BOM** starts UTF-8 files with a byte-order mark.
- **Save Options**: with **Don't delete backup file**, saving keeps the last saved version beside the file, with `~` after its name. With **Delete backup file** (at first), saving removes such a file. **Save files writable** makes a file you save writable by you, even if it was read-only.

::::{only} html
![TextEdit's Preferences: the new document format, fonts, window size, plain text encoding and save options](../images/textedit-preferences-dark.png)
::::

::::{only} latex
![TextEdit's Preferences: the new document format, fonts, window size, plain text encoding and save options](../images/textedit-preferences-light.png)
::::

Click **Set Default** to keep your changes. **Revert** puts back what was there before you changed it.

## If something doesn't work

- **Couldn't open file.** TextEdit couldn't read it: you may not be allowed to, or it isn't text. A folder opens only if it is an `.rtfd` document.
- **Couldn't save document.** You may not be allowed to write in that folder, or the disk is full. TextEdit asks again for a name and place.
- **Document can no longer be saved using its original encoding.** You typed characters that the file's encoding can't hold. Choose another encoding in the Save panel; UTF-8 holds them all.
- **Unable to open attachment.** Save the document first, then double-click the attachment again.
- **Couldn't revert to saved version.** The saved file has been moved, deleted or can't be read.
