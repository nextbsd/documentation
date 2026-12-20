<!-- Made from Bluetooth settings's help book by tools/import-help.py. Edit the book, not this page. -->

# Bluetooth settings

## Bluetooth on this computer

Bluetooth connects wireless devices, such as headphones, keyboards and mice, to your computer. The window has three parts: **Bluetooth** itself, **My Devices** (the ones you have paired) and **Nearby Devices** (the ones in range).

::::{only} html
![The Bluetooth settings window](../images/help/bluetooth-bluetooth-window-dark.png)
::::

::::{only} latex
![The Bluetooth settings window](../images/help/bluetooth-bluetooth-window-light.png)
::::

Click **Turn Bluetooth On** or **Turn Bluetooth Off**. With Bluetooth on, the top of the window shows the name other devices see this computer as. While the window is open, other devices can find the computer, so they can ask to pair with it.

**Show Bluetooth in Dock** shows or hides Bluetooth in the Dock.

::::{only} html
![The menu of the Dock's Bluetooth item: Turn Bluetooth Off, the keyboard and mouse ticked with their battery levels, the headphones, and Open Bluetooth Settings](../images/bluetooth-dock-dark.png)
::::

::::{only} latex
![The menu of the Dock's Bluetooth item: Turn Bluetooth Off, the keyboard and mouse ticked with their battery levels, the headphones, and Open Bluetooth Settings](../images/bluetooth-dock-light.png)
::::

No password is needed: anyone using the computer can pair and connect devices.

## Pairing a new device

A device must be paired once before it can be used.

1. Put the device in pairing mode. Its instructions say how; often you hold down its power or Bluetooth button until a light flashes.
2. Wait for it to appear under **Nearby Devices**. Bluetooth searches when the window opens; click **Search Again** to look again.
3. Choose the device and click **Pair**, or double-click it.
4. If Bluetooth asks, check that the code matches the one on the device, type the code the device shows, or type the code Bluetooth shows on the device. For a PIN, headsets often use 0000 or 1234.

::::{only} html
![The Bluetooth window: a keyboard, a mouse and headphones under My Devices, and a speaker chosen under Nearby Devices, ready to pair](../images/bluetooth-devices-dark.png)
::::

::::{only} latex
![The Bluetooth window: a keyboard, a mouse and headphones under My Devices, and a speaker chosen under Nearby Devices, ready to pair](../images/bluetooth-devices-light.png)
::::

The device then moves to **My Devices**.

When a device asks to pair with this computer by itself, Bluetooth asks you whether to allow it.

## Using your devices

**My Devices** lists your paired devices, with their kind, battery level when they report it, and whether they are connected. Choose one to:

- **Connect** or **Disconnect** it. Double-clicking it does the same.
- **Remove** it. You'll have to pair it again to use it.
- Turn **Connect automatically** on or off.

For headphones and headsets:

- **Play sound on this device** sends the computer's sound to it.
- **Use it as**: **Stereo headphones** gives the best sound. **Headset with microphone** also uses its microphone, for calls, with lower sound quality. This can be chosen while a headset that has a microphone is connected.

## If something doesn't work

- **"Bluetooth: No Controller"**: this computer has no Bluetooth hardware that NextBSD can use. A USB Bluetooth adapter may help.
- **"Bluetooth: Unavailable"**: the part of NextBSD that runs Bluetooth isn't running. Bluetooth connects by itself when it starts.
- **"Bluetooth: Not Working"**: the Bluetooth hardware failed to start. Restarting the computer may help.
- **"No devices found"**: make sure the device is in pairing mode and close by, then click **Search Again**.
- **"Couldn't pair"**: the device refused, or didn't answer in time. Put it in pairing mode again and try once more.
- **A device won't connect**: check that it is on and nearby. If it still won't, remove it and pair it again.
