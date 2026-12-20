<!-- Made from Video's help book by tools/import-help.py. Edit the book, not this page. -->

# Video

## Playing video and sound

Open a video or a sound file from File Viewer, or with **File › Open**. When Video starts with nothing to open, it asks what to open. The window is the video, with its controls floating over it; they fade when the pointer rests and come back when it moves.

::::{only} html
![The Video window](../images/help/video-video-window-dark.png)
::::

::::{only} latex
![The Video window](../images/help/video-video-window-light.png)
::::

- The controls: the **volume**, **skip back** and **skip forward** 10 seconds, **play and pause**, the **speed**, **full screen**, and below them the **scrubber**, with the time played and the length. Drag the scrubber to go anywhere.
- The **speed** goes from 0.5× to 2×, also in **View › Speed**. The pitch stays about the same.
- **File › Get Info** shows the file's kind, size and length, the picture's dimensions and frame rate, and how the video and sound are encoded.
- **File › Save…** `⌘S` saves a copy somewhere else.
- **File › Open Recent** lists the last ten files you played.

::::{only} html
![Video's Info panel: the file's kind, size and length, and how the picture and sound are encoded](../images/video-info-dark.png)
::::

::::{only} latex
![Video's Info panel: the file's kind, size and length, and how the picture and sound are encoded](../images/video-info-light.png)
::::

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `Space`
  - Play, pause
* - `←` `→`
  - Back, on 5 seconds
* - `↑` `↓`
  - Volume up, down
* - `⌘F`
  - Full screen
* - `Esc`
  - Leave full screen
* - `⌘I`
  - Get Info
:::

## What Video plays

Video plays the common kinds of video and sound, and File Viewer opens them in Video:

- **Video:** .mov, .mp4, .m4v, .mkv, .webm, .avi, .mpg, .ts, .ogv and others, with H.264, HEVC, VP8, VP9, MPEG-4, Theora or MJPEG pictures.
- **Sound:** .mp3, .m4a, .aac, .flac, .ogg, .opus, .wav, .aiff and others. A song's cover picture isn't shown as a video.

## Recording

**File › New Camera Recording**, **New Sound Recording** or **New Screen Recording** opens the recording window. Along the bottom are the sources, **Screen**, **Selection**, **Camera** and **Sound only**; the microphone, with its level as you speak; the red record button; and the time and size, counting up as you record.

::::{only} html
![The recording window: the sources Screen, Selection, Camera and Sound only, the microphone and the record button](../images/video-recording-dark.png)
::::

::::{only} latex
![The recording window: the sources Screen, Selection, Camera and Sound only, the microphone and the record button](../images/video-recording-light.png)
::::

- Click the microphone to choose another one, or **None** to record without sound. Video remembers your choice.
- Click the record button to start, and again to stop. The recording then opens, ready to play.
- Camera and sound recordings are saved in the **Videos** folder in your home folder, named for when they were made, such as “Camera Recording 2026-12-05 at 10.30.00.mov”.
- Closing the window, or quitting Video, while recording stops and keeps the recording.
- Screen recordings are made by **Screenshot**. Choosing **Screen** or **Selection** and clicking record opens Screenshot's toolbar, ready to record the whole screen or, for Selection, the part you drag over. The recording opens in Video when it stops.

Only one New Recording window is open at a time.

**From the keyboard**

:::{list-table}
:header-rows: 0

* - `⇧⌘N`
  - New camera recording
* - `⌃⌥⌘N`
  - New sound recording
* - `⌥⌘N`
  - New screen recording
* - `⌘R`
  - Start or stop recording
:::

## If something doesn't work

- **“… can't be opened”**: the reason is given. “It isn't a kind of video Video can open” means the file isn't one Video knows; “It has no video or sound” means there is nothing in it to play.
- **No sound**: if this computer has no sound output, or Video can't play the file's kind of sound, the video plays silently, in time. **Get Info** says why under Sound.
- **No camera**: the recording window says so in place of the picture. Plug a camera in, then choose **Camera** again. “The camera stopped” means it was unplugged or failed while in use; a recording under way is stopped and kept.
- **“No microphone is connected”** or **“The microphone can't be used”**: Sound only needs a microphone. A camera recording can still be made without one, with no sound.
- **“Screen recordings are made by Screenshot, which isn't installed”**: Video can't record the screen without Screenshot.
- **“The recording couldn't be started”** or **“couldn't be saved”**: the reason is given. Check there is space on the disk and that you can write in your Videos folder.
