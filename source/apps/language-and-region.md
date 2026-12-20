<!-- Made from Language & Region's help book by tools/import-help.py. Edit the book, not this page. -->

# Language & Region

## Choosing your languages

Language & Region sets the languages apps use and how dates, times, numbers and units are written. Its window has three tabs: **Languages**, **Region** and **System**.

::::{only} html
![The Language & Region window](../images/help/language-and-region-languageregion-window-dark.png)
::::

::::{only} latex
![The Language & Region window](../images/help/language-and-region-languageregion-window-light.png)
::::

**Preferred languages** lists your languages in order, each with its name in that language. Apps use the first one in the list that they're translated into; the first is marked **Primary**.

- To **add** a language, click **+**, choose one, and click **Add**. Type in the search field to find it quickly.
- To **remove** one, select it and click **−**. One language always stays.
- To **change the order**, drag a language up or down.

::::{only} html
![Adding a language: the list of languages, each with its name in that language, and the search field](../images/language-add-dark.png)
::::

::::{only} latex
![Adding a language: the list of languages, each with its name in that language, and the search field](../images/language-add-light.png)
::::

Your languages are your own, so no password is needed.

## Region and formats

On the **Region** tab, choose where you are. The region brings its own way of writing dates, times, numbers and money. You can then change any of these on its own:

- **First day of week**, for calendars.
- **Calendar**, such as Gregorian.
- **24-hour time**, or the 12-hour clock with AM and PM.
- **Measurement units**: Metric, US or UK.
- **Temperature**: Celsius or Fahrenheit.

The **Preview** shows a date, a time, numbers, money and units the way they will look. Choosing another region puts all of these back to that region's own.

::::{only} html
![The Region tab: the region, the format settings, and a preview of a date, a time, numbers, money and units](../images/region-formats-dark.png)
::::

::::{only} latex
![The Region tab: the region, the format settings, and a preview of a date, a time, numbers, money and units](../images/region-formats-light.png)
::::

**Defaults** goes back to the system's language and formats. **Revert** puts everything back to what it was when you opened Language & Region.

## The terminal and the system language

The **System** tab shows the language and formats that Terminal and other command-line programs use. They follow your choices on the other tabs, and take effect the next time you log in.

**System language** is the language of every account that hasn't chosen its own, new accounts included. It is the whole computer's, so it is locked: click the lock at the bottom left and enter an administrator's name and password, then choose a language. It takes effect at each account's next login.

::::{only} html
![The System tab: the language and formats the terminal uses, and the system language](../images/language-system-dark.png)
::::

::::{only} latex
![The System tab: the language and formats the terminal uses, and the system language](../images/language-system-light.png)
::::

## If something doesn't work

- **An app is still in the old language**: apps that are open keep their language, and may keep their formats, until you quit and reopen them.
- **Terminal hasn't changed**: the terminal's language changes at your next login.
- **An app isn't in your language at all**: it isn't translated into it, so it uses the next language in your list that it has.
- **The system language can't be chosen**: the lock is closed. Click it and enter an administrator's name and password.
- **"The terminal's language couldn't be saved"**: Language & Region couldn't write the file in your home folder that holds it.
