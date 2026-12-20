<!-- Made from Date & Time's help book by tools/import-help.py. Edit the book, not this page. -->

# Date & Time

## Setting the date and time

Date & Time sets the computer's clock and time zone, and how the clock in the Dock looks. Its window has three tabs: **Date & Time**, **Time Zone** and **Clock**.

::::{only} html
![The Date & Time window](../images/help/date-and-time-datetime-window-dark.png)
::::

::::{only} latex
![The Date & Time window](../images/help/date-and-time-datetime-window-light.png)
::::

The date, time and time zone are the whole computer's, so they are locked. To change them, click the lock at the bottom left, then enter an administrator's name and password. If you are an administrator without a password, Date & Time only asks you to allow the change.

With **Set date and time automatically** on, the computer keeps its clock right by asking a **time server** on the internet. Choose one of the servers in the list, or type the name of another and press `Return`. Choosing a server turns this on.

To set the clock by hand, turn **Set date and time automatically** off. Type the **Date** as year-month-day (2026-11-18) or the **Time** as hours:minutes:seconds on a 24-hour clock (14:05:00), then press `Return`.

## Choosing your time zone

The **Time Zone** tab shows the time zone in use and how far it is from UTC. Below it is every time zone, with its country and region.

To change it, open the lock, then click your time zone in the list. Type a city, country or region in the search field to find it quickly. The clock changes at once.

::::{only} html
![The Time Zone tab: the time zone in use, the search field, and the list of time zones with their country and region](../images/date-time-zone-dark.png)
::::

::::{only} latex
![The Time Zone tab: the time zone in use, the search field, and the list of time zones with their country and region](../images/date-time-zone-light.png)
::::

## The clock in the Dock

The **Clock** tab sets how the Dock shows the time. These settings are your own and need no password. The Dock's clock changes at once.

- **Show date and time in Dock** shows or hides the clock.
- **Style**: **Digital** or **Analog**.
- **Use a 24-hour clock**, **Show the seconds** and **Show the date** change what a digital clock shows.

::::{only} html
![The Clock tab: Show date and time in Dock, the style, and the 24-hour, seconds and date settings](../images/date-time-clock-dark.png)
::::

::::{only} latex
![The Clock tab: Show date and time in Dock, the style, and the 24-hour, seconds and date settings](../images/date-time-clock-light.png)
::::

**Defaults** puts the clock back to its own settings, shows it in the Dock and turns **Set date and time automatically** on. The time zone stays as it is. **Revert** puts everything back to what it was when you opened Date & Time.

## If something doesn't work

- **The controls are dimmed**: the lock is closed. Click it and enter an administrator's name and password.
- **You can't type a date or time**: **Set date and time automatically** is on. Turn it off to set the clock by hand.
- **"… isn't a time server's name or address"**: check the name you typed, or choose one from the list.
- **"Type the date as year-month-day"**: the date or time wasn't written the way Date & Time reads it. Use 2026-11-18 and 14:05:00.
- **"Only the user at the screen can unlock"**: change these settings from the account logged in at the computer's screen.
- **"The Dock's clock isn't installed"**: your clock settings are kept for when it is.
- **"The settings helper isn't available"**: the part of NextBSD that makes the changes isn't running, so the date, time and time zone can't be changed.
