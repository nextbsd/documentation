<!-- Made from Update's help book by tools/import-help.py. Edit the book, not this page. -->

# Update

## Updating NextBSD

Update keeps NextBSD itself up to date. NextBSD is updated as a whole: an update is a new version of NextBSD, with nothing to choose piece by piece.

::::{only} html
![The Update window](../images/help/update-update-window-dark.png)
::::

::::{only} latex
![The Update window](../images/help/update-update-window-light.png)
::::

The window shows the version of NextBSD you have. Click **Check for Updates** (or choose it in the Update menu): Update asks NextBSD's package repository what's new. **Stop** stops the check.

If there's nothing new, Update says **No updates available**. If there is, it shows the new version and how much there is to download, with a **Download** button.

::::{only} html
![Update has found a new version: its number, the size of the download and the Download button](../images/update-available-dark.png)
::::

::::{only} latex
![Update has found a new version: its number, the size of the download and the Download button](../images/update-available-light.png)
::::

**Good to know**

- Update checks only when you ask. It never downloads or installs anything on its own.
- Every update needs a restart.
- Apps you installed with Software are updated in Software.

## Downloading and installing

**Download** fetches the update. The bar shows how much has come and about how long is left; you can keep working. **Cancel** stops it. Nothing is installed while it downloads.

When the download is done, Update says the update is ready. Click **Install Now…** and have an administrator approve it. Installing takes a few minutes.

::::{only} html
![The update is ready: the Install Now button](../images/update-ready-dark.png)
::::

::::{only} latex
![The update is ready: the Install Now button](../images/update-ready-light.png)
::::

How it installs depends on how NextBSD was installed on your computer:

- **With Installed Versions** (Update has an **Installed Versions…** button): the update goes into a new copy of the system, alongside the one you're using. You can keep working; nothing you're using changes until you restart, and the version you have now stays installed.
- **Otherwise**, the update is installed over the running system. Don't turn off your computer while it installs.

:::{note}
Quitting Update stops a check or a download; what was already downloaded is kept. An install goes on after you quit, and Update shows it again when you open it.
:::

## Restarting after an update

When the update is installed, Update says a restart is required.

- **Restart Now** asks you to confirm: open apps will quit, so save your work first. Then the computer restarts into the new version.
- **Later** leaves it for now. You keep using the version you had until you restart; Update shows **Restart…** whenever you open it, until you do.

::::{only} html
![Restart required: the Later and Restart Now buttons](../images/update-restart-dark.png)
::::

::::{only} latex
![Restart required: the Later and Restart Now buttons](../images/update-restart-light.png)
::::

After the restart, Update says **Updated successfully**.

If Update can't restart the computer itself, it says **Restart your computer to finish updating**. The update is installed: log out, then click **Restart** in the login window.

## Installed Versions

On computers where every update goes into a new copy of the system, **Installed Versions…** lists the versions of NextBSD on the computer, newest first, with the space each one takes. Your accounts, files and settings are the same in all of them; only apps and system files differ.

- **Running** marks the version you're using, and **Starts next** the one the computer starts the next time.
- **Restart Into…** restarts the computer into that version. The one you're using stays installed, and you can come back to it the same way.
- **Remove…** removes a version to free its space. You can't go back to it afterwards. The running version and the one that starts next can't be removed.
- **Keep the … most recent versions** says how many an update keeps (2, 3, 5 or 10; 3 unless you change it). Older ones are removed after an update.

::::{only} html
![Installed Versions: 27.0.0-277 is running; 27.0.0-276 and 27.0.0-275 each have Restart Into and Remove buttons](../images/installed-versions-dark.png)
::::

::::{only} latex
![Installed Versions: 27.0.0-277 is running; 27.0.0-276 and 27.0.0-275 each have Restart Into and Remove buttons](../images/installed-versions-light.png)
::::

Each of these needs an administrator's approval. **Done** goes back to the update.

:::{tip}
If something goes wrong after an update, restart into the version you had before.
:::

## If something doesn't work

| What it says | What to do |
|---|---|
| Can't check for updates | Update couldn't reach the package repository. Check your WLAN or Ethernet connection, then click **Try Again**. Nothing was changed. |
| The download stopped | The connection was lost. What was downloaded is kept, so **Retry** continues where it stopped. Nothing was installed. |
| The update couldn't be installed | Click **Try Again…**. The window says whether your system was changed. |
| Restart your computer to finish updating | Log out, then click **Restart** in the login window. |

**If the install stopped**

- **Your system was not changed:** you're still using the version you had, exactly as before. With Installed Versions, Update removes the incomplete copy itself.
- **NextBSD is only partly updated:** the update stopped while installing over the running system, and can't be undone. Click **Try Again…** to finish it. Until then, some apps may not work correctly.

**Other problems**

- If Update shows a warning instead of your version, it can't reach the settings helper that does its work. The message says why; click **Try Again**.
- If the administrator's approval is cancelled, nothing is installed, restarted or removed.
