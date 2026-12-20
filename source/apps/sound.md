<!-- Made from Sound's help book by tools/import-help.py. Edit the book, not this page. -->

# Sound

## Sound settings

Sound chooses where sound plays and records, and how loud. It has three tabs, **Sound Effects**, **Output** and **Input**, and opens on Output.

::::{only} html
![The Sound window](../images/help/sound-sound-window-dark.png)
::::

::::{only} latex
![The Sound window](../images/help/sound-sound-window-light.png)
::::

Below the tabs, whichever one is showing:

- **Output volume** sets how loud the output device plays. Moving it turns **Mute** off.
- **Mute** silences the output.
- **Show volume in Dock** puts a volume control in the Dock.

Everything works at once; there is nothing to save.

## Choosing a speaker or microphone

**Output** lists the devices that can play sound, with their type: built-in, Bluetooth or virtual. Click one to play through it. Sound that's already playing moves to it at once. If the device is unplugged, the built-in output plays until it's back. The line under the list says which device is playing, and for a Bluetooth headset, its battery.

**Input** lists the devices that can record. Click one to record from it. **Input volume** sets how loud it records, and **Input level** moves as it hears you, so you can check the microphone works.

**Bluetooth headsets**

- A connected headset shows in Output. Its volume is the headset's own, as when you use its buttons.
- A headset's microphone shows in Input while it is connected for calls (hands-free). Choosing it opens the microphone; the headset then plays in headset quality, not stereo. Choose another input to hear it in stereo again.
- A headset's microphone level is set on the headset, so Input volume is greyed out for it.

## The alert sound

**Sound Effects** lists the sounds you can hear when something needs your attention. Click one to choose it; it plays so you hear it. **Alert volume** sets how loud it is, and plays it again.

::::{only} html
![The Sound Effects tab: the list of alert sounds and the alert volume](../images/sound-effects-dark.png)
::::

::::{only} latex
![The Sound Effects tab: the list of alert sounds and the alert volume](../images/sound-effects-light.png)
::::

The list holds the sounds in the **Sounds** folders of your Library and the system's Library. To add one of your own, put a WAV, AIFF or AU file in the Sounds folder of your home folder's Library.

:::{note}
With no output device, you can still choose an alert sound. It is kept, and plays once a device is connected.
:::

## If something doesn't work

- **No sound output device**: nothing to play to is connected. Headphones or a headset show in the list when they connect.
- **A device isn't answering**: its volume can't be changed until it comes back, for example a headset that went out of range.
- **Choosing another output needs audiod**: the system mixer isn't running, so Sound can show the devices but not switch between them.
- **Couldn't switch**: the message says why, for example that only the person at the computer's screen can change this.
- **Couldn't open the microphone** of a headset: it isn't connected for calls. Reconnect it in Bluetooth and try again.
- **Show volume in Dock** is greyed out when the Dock's volume control isn't installed.
