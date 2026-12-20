<!-- Made from Energy's help book by tools/import-help.py. Edit the book, not this page. -->

# Energy

## Saving energy

Energy sets when the display turns off and when the computer goes to sleep. On a laptop it also shows the battery, and keeps separate settings for when it runs on the battery and on the power adapter.

::::{only} html
![The Energy window](../images/help/energy-energy-window-dark.png)
::::

::::{only} latex
![The Energy window](../images/help/energy-energy-window-light.png)
::::

These settings are for the whole computer, so they are locked. To change them, click the lock at the bottom left, then enter an administrator's name and password. If you are an administrator without a password, Energy only asks you to allow the change. Click the lock again when you're done.

::::{only} html
![Allow changes?: an administrator without a password clicks Allow, or Cancel](../images/allow-changes-dark.png)
::::

::::{only} latex
![Allow changes?: an administrator without a password clicks Allow, or Cancel](../images/allow-changes-light.png)
::::

## Display and sleep timers

A laptop has an **On Battery** group and an **On Power Adapter** group; a computer without a battery has one, **Sleep**. In each:

- **Turn the display off after**: how long the computer can sit unused before the screen goes dark.
- **Put the computer to sleep after**: how long before the whole computer sleeps.
- **Wake for network access**: lets the computer wake up when another one reaches it over the network. It is shown only when the computer can do this.

Choose **Never** to turn a timer off. A change takes effect as soon as you make it.

**Defaults** puts the timers back to NextBSD's own, and shows the battery in the Dock again. **Revert** puts everything back to what it was when you opened Energy. Both need the lock open, and ask for it if it isn't.

## The battery

On a laptop, the **Battery** group shows:

- how full the battery is, whether it's charging, and how long until it's full or empty;
- whether the computer is running on the battery or the power adapter;
- the battery's **Condition**: **Normal**, or **Service recommended** when it holds much less than it did when new, with its maximum capacity and cycle count when the battery reports them.

**Show battery in Dock** shows or hides the battery in the Dock. It needs no lock.

::::{only} html
![Energy on a laptop, unlocked: the battery's charge and condition, and the timers for the battery and for the power adapter](../images/energy-battery-dark.png)
::::

::::{only} latex
![Energy on a laptop, unlocked: the battery's charge and condition, and the timers for the battery and for the power adapter](../images/energy-battery-light.png)
::::

## If something doesn't work

- **The menus are dimmed**: the lock is closed. Click it and enter an administrator's name and password.
- **"That account isn't an administrator's"** or **"The name or password wasn't right"**: ask an administrator of this computer to unlock it.
- **"Only the user at the screen can unlock"**: change these settings from the account logged in at the computer's screen, not from another login.
- **"This computer can't sleep yet"**: NextBSD can't put this computer to sleep, so the sleep timer and Wake for network access are dimmed. The display timer still works.
- **"The settings helper isn't available"**: the part of NextBSD that makes the changes isn't running, so nothing can be changed. Restarting the computer usually starts it again.
