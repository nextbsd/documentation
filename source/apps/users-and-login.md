<!-- Made from Users & Login's help book by tools/import-help.py. Edit the book, not this page. -->

# Users & Login

## Users & Login settings

Users & Login lists the accounts on this computer and sets how the login window looks. It has two tabs, **Users** and **Login Options**.

::::{only} html
![The Users & Login window](../images/help/users-and-login-users-login-window-dark.png)
::::

::::{only} latex
![The Users & Login window](../images/help/users-and-login-users-login-window-light.png)
::::

**The lock**

Most changes need an administrator. Click the lock at the bottom left and give an administrator's name and password, or yours if you are one. An administrator whose account has no password just clicks **Allow**. Click the lock again when you're done.

With the lock closed you can still look at everything, and change your own password.

## Adding and changing accounts

The **Users** tab lists each account with its name, its short name and whether it is an **Administrator** or **Standard**. Yours is marked “(you)”. Select one to change it.

- **Add User…** asks for the person's full name, a short name, a password (typed twice) and whether they are an administrator. The short name uses the letters A to Z, digits, “.”, “\_” and “-”, and starts with a letter. Leave the password empty for an account without one. The new account's home folder is in **/Local/Users**.
- **Delete…** asks whether to keep the account's home folder or delete it too. Anything the account has running stops. You can't delete your own account, or the only administrator.
- **Change Password…** sets a new password. Leave it empty for no password. To change your own with the lock closed, you give your old password first.
- **Allow this user to administer this computer** makes the account an administrator, or takes that away.

::::{only} html
![Add a user: the full name, the short name, the password twice, and the Administrator box](../images/users-add-dark.png)
::::

::::{only} latex
![Add a user: the full name, the short name, the password twice, and the Administrator box](../images/users-add-light.png)
::::

## Login options

The **Login Options** tab sets what you see when the computer starts.

- **Automatic login** logs an account in at startup, with no login window, or is **Off**. Only an account without a password can log in automatically, so the others are greyed out.
- **Display login window as**: a **List of users** to click on, or empty **Name and password** fields.
- **Show the Restart and Shut Down buttons** on the login window.

![The login window with name and password fields, and the Restart and Shut Down buttons](../images/login-window.png)

::::{only} html
![The Login Options tab: Automatic login, how the login window is displayed, and the Restart and Shut Down buttons setting](../images/login-options-dark.png)
::::

::::{only} latex
![The Login Options tab: Automatic login, how the login window is displayed, and the Restart and Shut Down buttons setting](../images/login-options-light.png)
::::

**Defaults** sets the login window back to name and password, with the Restart and Shut Down buttons. **Revert** puts the login options back to how they were when you opened Users & Login. Neither changes the accounts.

:::{note}
Login options take effect the next time the login window opens.
:::

## If something doesn't work

- **Buttons are greyed out**: click the lock first. **Delete…** stays greyed out for your own account.
- **Only the user at the screen can unlock**: you're using Users & Login from another session, such as a remote login. Use it at the computer itself.
- **That's the only administrator**: make another account an administrator before you delete this one or take its administrator rights away.
- **That account is logged in at the computer's screen**: it can't be deleted while it's in use.
- **The old password wasn't right**: try again, or ask an administrator to unlock and set a new one.
- **This computer is joined to the directory server**: the accounts are managed on that server, so you can't add, delete or change them here.
- **The settings helper isn't available**: the part of NextBSD that makes these changes isn't running, so nothing can be changed.
