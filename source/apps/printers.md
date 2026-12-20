<!-- Made from Printers's help book by tools/import-help.py. Edit the book, not this page. -->

# Printers

## Printers settings

Printers lists the printers set up on this computer, with a ✓ by the default one. Select one to see its status, where it is, what kind it is, its address, and the documents waiting to print, with their owner and status.

::::{only} html
![The Printers window](../images/help/printers-printers-window-dark.png)
::::

::::{only} latex
![The Printers window](../images/help/printers-printers-window-light.png)
::::

Printers follows the printing system as it goes: documents appear and leave the queue by themselves.

## Adding and removing a printer

Adding and removing a printer needs an administrator. Click the lock at the bottom left first, or Printers asks when you click + or −.

- Click **+**. Printers looks for printers nearby and lists them. Choose one, or type a printer's **Address**, such as printer.local, 192.168.1.20 or an ipp:// address. Change its **Name** if you like, give a **Location** if you want one, and click **Add**.
- To remove a printer, select it and click **−**. Documents waiting for it are cancelled.

::::{only} html
![Add Printer: the list of printers nearby, and the address, name and location of the one to add](../images/printers-add-dark.png)
::::

::::{only} latex
![Add Printer: the list of printers nearby, and the address, name and location of the one to add](../images/printers-add-light.png)
::::

The first printer you add becomes the default printer.

:::{note}
Only driverless printers can be added for now: those that work with IPP Everywhere or AirPrint. Others need drivers that aren't installed yet.
:::

## The default printer, paper size and two-sided

These settings are yours alone. They need no password, and work at once.

- **Default printer**, under the list, is the printer apps choose first when you print.
- **Paper size** and **Two-sided** set what the selected printer uses unless you choose otherwise when you print. They list only what that printer offers; when it offers just one, the menu is greyed out.

**Defaults** puts every printer's paper size and two-sided back to the printer's own. **Revert** puts the default printer, paper sizes and two-sided back to how they were when you opened Printers. Neither adds or removes printers.

## If something doesn't work

- **The printing system (cupsd) isn't answering**: printing may not be installed. It comes with the nextbsd-printing-support package.
- **No printers are set up**: click + to add one.
- **No driverless printers found nearby**: the printer may be off, or on another network. Type its address instead.
- A printer **couldn't be added**: check that it is on, and that it is a driverless (IPP Everywhere or AirPrint) printer.
- The default printer or a setting **couldn't be saved**: Printers couldn't write your printing settings in your home folder.
