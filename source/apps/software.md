<!-- Made from Software's help book by tools/import-help.py. Edit the book, not this page. -->

# Software

## Finding apps

Software is where you find GNUstep apps for NextBSD, install them, keep them up to date and remove them. Its catalog comes with Software, so it opens straight away, even without a network connection.

::::{only} html
![The Software window](../images/help/software-software-window-dark.png)
::::

::::{only} latex
![The Software window](../images/help/software-software-window-light.png)
::::

The toolbar's buttons go to **Featured**, **Categories**, **Installed** and **Updates**; the arrows at its left go back and forward. The list at the left has the same places, every category, **All Apps**, and **Libraries**; the numbers beside them count the apps in each.

**Featured** shows a few apps in turn at the top (the dots switch between them, **See Details** opens one), then New & Noteworthy, Games and the categories.

To **search**, type in the search field at the right of the toolbar. The list shows the apps that match; empty the field to go back.

In a list of apps, click one to see its details below: what it does, where its source comes from, the libraries it needs, and, once it's installed, where it is. An installed app has a ✓ after its name. Click a column's title to sort by it.

::::{only} html
![The Games category: the list of apps, each with its category and source](../images/software-category-dark.png)
::::

::::{only} latex
![The Games category: the list of apps, each with its category and source](../images/software-category-light.png)
::::

:::{tip}
Apps that come with NextBSD, such as Workspace and Terminal, aren't in the catalog: they're already on your computer.
:::

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⌘1`
  - Featured
* - `⌘2`
  - Categories
* - `⌘3`
  - Installed
* - `⌘4`
  - Updates
* - `⌘[` `⌘]`
  - Back, Forward
* - `⌘F`
  - Search
* - `⌘,`
  - Preferences
:::

## Installing an app

Choose an app, then click **Install**. Software builds the app from its source on your computer: it downloads the source, builds any library the app needs, builds the app and installs it. The progress bar under the app's icon says which step it's on, and **Show Log** shows everything the build writes. **Cancel** stops it.

::::{only} html
![An app's details under the list: its icon, the Install button and the Install for menu at the left, and what it does and where its source comes from at the right](../images/software-app-dark.png)
::::

::::{only} latex
![An app's details under the list: its icon, the Install button and the Install for menu at the left, and what it does and where its source comes from at the right](../images/software-app-light.png)
::::

::::{only} html
![The same app being built: the progress bar and the step under its icon, with Show Log and Cancel](../images/software-installing-dark.png)
::::

::::{only} latex
![The same app being built: the progress bar and the step under its icon, with Show Log and Cancel](../images/software-installing-light.png)
::::

Under **Install**, the **Install for** pop-up says who the app is for, and the folder it goes in. For **This computer** and **Network**, Software builds the app first and then asks an administrator to approve putting it in place. If no one approves, the app isn't installed.

To change where new apps go unless you say otherwise, choose **Software › Preferences…** and pick **User**, **This computer** or **Network**. You can still choose another place for each app.

::::{only} html
![Software Preferences: install new apps for User or This computer, with the folder each one uses](../images/software-preferences-dark.png)
::::

::::{only} latex
![Software Preferences: install new apps for User or This computer, with the folder each one uses](../images/software-preferences-light.png)
::::

Building takes a while; you can keep using Software, and install other apps at the same time. If you quit while an app is being built, Software asks first: quitting stops the build.

**Libraries**

The libraries an app needs are built and installed with it, in the same place. **Libraries**, in the list at the left, shows each one and the apps that use it. A library stays installed when you remove the last app that uses it.

::::{only} html
![Libraries: each library in the catalog and the apps that use it](../images/software-libraries-dark.png)
::::

::::{only} latex
![Libraries: each library in the catalog and the apps that use it](../images/software-libraries-light.png)
::::

**Apps with the same name**

- Software never installs an app over one that comes with NextBSD. It says **Can't Install** instead.
- If there's already an app with that name in the folder that Software didn't install, it asks before replacing it.

**Who it's for**

:::{list-table}
:header-rows: 0

* - **User**
  - Just you, in your Applications folder (~/Applications). No password.
* - **This computer**
  - Every user of this computer, in /Local/Applications. An administrator approves it.
* - **Network**
  - Every computer that shares /Network/Applications. An administrator approves it.
:::

:::{note}
**Network** is offered only when this computer is joined to a server.
:::

## Opening and removing apps

**Installed** lists the apps from the catalog that are in your, this computer's and (when there is one) the network's Applications folders, with their version and where they are.

- **Open** starts the app, or brings it forward if it's already running. You can also open an installed app from its details, or from your Applications folder in Workspace.
- **Show in Store** goes to the app's details.
- **Remove…** asks first, then removes the app.

::::{only} html
![Installed: one app with its version and where it is, and the Open, Show in Store and Remove buttons](../images/software-installed-dark.png)
::::

::::{only} latex
![Installed: one app with its version and where it is, and the Open, Show in Store and Remove buttons](../images/software-installed-light.png)
::::

**Removing an app**

An app installed just for you is moved to the Trash, so you can put it back from there. An app installed for this computer or the network needs an administrator's approval, and is removed for everyone; it doesn't go to your Trash.

Either way, documents you made with the app, and its preferences, stay. Apps that come with NextBSD can't be removed.

## Updating apps

When Software opens, it checks whether there's newer source for the apps it installed. **Updates** lists the apps that have an update, with when the installed copy was built and what's available. The number beside **Updates** in the list at the left counts them.

- **Check Now** checks again.
- **Update** updates the selected app (double-clicking it does the same).
- **Update All** updates every app in the list.

Updating builds the app again from its newest source, the same way as installing it, and puts it back where it is. An app installed for this computer or the network needs an administrator's approval again.

If an app's source couldn't be reached, the bottom of the list says how many apps couldn't be checked.

:::{tip}
NextBSD itself is updated with the Update app; Software updates only the apps it installed.
:::

## If something doesn't work

When an app doesn't install, the reason shows in red under its icon, and the status line at the bottom of the window says it too.

| What it says | What to do |
|---|---|
| Couldn't download … | Check your network connection, then click **Install** again. |
| Couldn't build …, which … needs | A library the app needs didn't build. The log has the details. |
| … built, but didn't install | The log has the details. |
| Not installed: installing for … needs an administrator's approval | The app was built, but no one approved it. Click **Install** again and have an administrator approve, or install it for **User**. |
| Built, but it couldn't be copied into … | The app was built, but couldn't be put in place. The message says why. |
| Cancelled. | You stopped the build. Click **Install** to start again. |

When a build fails, the folder it was built in is kept, and the end of the log says where it is.

**Other problems**

- **Can't Install:** the app would take the place of an app that comes with NextBSD, so Software doesn't install it.
- **An app couldn't be checked for updates:** its source couldn't be reached. Click **Check Now** later.
- **An installed app won't open:** Software says if it can't find the app's program. Try installing it again.

**The build log**

**Show Log**, under the app's icon, shows everything the last build wrote. Each app's log is also kept in `~/Library/Logs/Software`, named after the app.
