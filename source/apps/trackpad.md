<!-- Made from Trackpad's help book by tools/import-help.py. Edit the book, not this page. -->

# Trackpad

## Trackpad settings

Trackpad sets how your laptop's trackpad clicks, drags and scrolls. The name of the trackpad is shown at the top of the window.

::::{only} html
![The Trackpad window](../images/help/trackpad-trackpad-window-dark.png)
::::

::::{only} latex
![The Trackpad window](../images/help/trackpad-trackpad-window-light.png)
::::

A change works at once, as soon as you click a box or let go of a slider. There is nothing to save: Trackpad keeps your settings, and they come back each time you log in.

- **Defaults** puts every setting back to how NextBSD comes.
- **Revert** puts them back to how they were when you opened Trackpad.

## Pointing and clicking

The settings under **Point & Click**:

- **Tap to click**: tap with one finger to click, and with two to secondary click (right-click), instead of pressing the trackpad down.
- **Tap and drag**, with tap to click on: tap, then keep the finger down to drag.
- **Three-finger drag**: drag windows and select text with three fingers, without clicking. The three-finger swipes then take four fingers.
- **Secondary click**: click with two fingers, click in the bottom-right corner, or off.
- **Tracking speed**: how far the pointer moves when you move your finger, from Slow to Fast.

## Scrolling and gestures

The settings under **Scroll & Zoom**:

- **Natural scrolling**: the content follows your fingers. This is also the mouse's scroll direction.
- **Momentum scrolling**: scrolling carries on for a moment after your fingers lift.
- **Scroll speed**, from Slow to Fast. It is the mouse's scroll speed too.

:::{note}
Pinch to zoom and smart zoom aren't available yet.
:::

**Swipes**

:::{list-table}
:header-rows: 0

* - **All windows**
  - Swipe up with three fingers
* - **App windows**
  - Swipe down with three fingers
:::

The swipes are always on. With three-finger drag on, they take four fingers instead. Swiping between workspaces isn't available yet.

## If something doesn't work

- **No trackpad found**: the computer has no trackpad, or it isn't connected. Its settings appear as soon as one is.
- **WindowServer isn't running**: the screen's server isn't there. Trackpad connects by itself when it starts.
- **This WindowServer can't change trackpad settings**: the WindowServer running is older than Trackpad and doesn't take these settings.
- **Only the user logged in at the display can change it**: the trackpad settings belong to the person using the screen, so another account can't change them.

When a change is refused, Trackpad says why, and the window shows the settings as they really are.
