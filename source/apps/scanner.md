<!-- Made from Scanner's help book by tools/import-help.py. Edit the book, not this page. -->

# Scanner

## Scanning

Scanner scans documents and photos. The scanners it finds, connected with USB or on your network, are listed at the left; it keeps looking for as long as it is open, so one you turn on later appears by itself. The glass is in the middle, and the settings are at the right.

::::{only} html
![The Scanner window](../images/help/scanner-scanner-window-dark.png)
::::

::::{only} latex
![The Scanner window](../images/help/scanner-scanner-window-light.png)
::::

1. Put what you want to scan on the glass and click **Overview** for a quick look at it.
2. To scan only part of the glass, drag a box over it in the overview. **View › Whole Glass** scans all of it again. You can also choose a paper size, such as A4 or US Letter, under **Size**.
3. Choose the **Kind**: **Colour**, **Grey** or **B&W** (black and white, for text), and the **Resolution**. 300 dpi suits most documents.
4. Click **Scan**. While it scans, the button says **Cancel**.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `Return`
  - Scan
* - `⌘W`
  - Close the window
:::

## Where scans are saved

Each scan is saved as soon as it is made, with the settings at the right:

- **Format**: PDF, PNG, JPEG or TIFF.
- **Save to**: Documents, your pictures folder or Desktop, or **Other…** to choose another folder, which is then added to the list.
- **Name**: “Scan” with the date and time, unless you type a name of your own.
- **Open in Preview when done** opens each scan once it is saved.

Scanner remembers the kind, resolution, format and folder for next time.

## Several pages in one PDF

With **Format** set to PDF and **Combine pages into one PDF** on, the first scan starts a document instead of saving it:

1. Put the next page on the glass and click **Add Page**. Do this for each page.
2. Drag the pages to put them in another order.
3. Click **Done: Save PDF** `Return` to save them as one PDF, or **Cancel** `Esc` to throw them away.

Each page is the size the paper was. If you quit with pages not yet saved, Scanner asks first.

## Network scanners

Scanner lists the network scanners it can find by itself. For one that isn't listed, choose **File › Add a Network Scanner…** and type the address of the scanner, or of a computer that shares its scanners, such as `scanner.local`.

A scanner you add is added for your account only.

## If something doesn't work

- **“No scanner found”**: connect the scanner with USB and turn it on, or make sure a network scanner is on the same network. Scanner keeps looking and lists it when it appears. For a network scanner that still isn't listed, click **Add a Network Scanner…**.
- **“An administrator needs to allow USB scanners”**: Scanner can use a USB scanner when an administrator is signed in at this computer. Sign in as an administrator to scan with it.
- **“Scanner couldn't open …”**: the scanner was found but didn't answer. Turn it off and on again, then choose it in the list.
- **“The scan stopped”**, with the reason, or **“The scanner sent no picture”**: click **Scan** to try again.
- **“Scanner couldn't save the scan”**: the folder couldn't be made, or the file couldn't be written there. Choose another folder under **Save to**.
