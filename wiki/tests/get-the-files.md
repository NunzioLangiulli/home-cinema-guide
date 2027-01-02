# Copying and playing the files

> How to bring the test files to your TV or box, which player to use, and how to keep a video on the screen while you change a setting. The tests are explained in [Test files](../16-test-files.md); the labels in the [README](../../README.md#reliability-labels).

## What to do

1. **[Download the ZIP](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)** and unzip it.
2. Copy the folder to a USB stick, or send it over Wi-Fi into the memory of the box. The memory is the better place.
3. Open the files with the player you use for films, and turn on its frame rate match and its repeat.

## Copying the files

| Way | Good for | How |
|---|---|---|
| **USB stick** | Any TV | Format it as FAT32 (works almost everywhere) or exFAT (recent TVs and boxes). Copy the folder, plug it in, open the media player |
| **LocalSend** | Google TV and Android boxes | Free app. Install it on the phone or computer **and** on the TV, on the same Wi-Fi. Choose *Send › Folder* and pick the TV |
| **Network** | TVs and boxes with Kodi or a similar player | Share the folder from a computer and open it in the player |
| **Link** | Boxes with a browser or the *Downloader* app | Type the address of a single file |

**Why the internal memory is better.** A slow stick can make a video jerk, and you would blame the codec. ✅ LocalSend saves in the internal memory of a TV unless you choose another folder ([LocalSend, request 1299](https://github.com/localsend/localsend/issues/1299)). The pack is about 217 MB to download and 337 MB unpacked.

❓ On LG and Samsung TVs we found no official way to copy videos to the internal memory. Use a stick there: our files are small, and nearly any stick is fast enough.

⚠️ **Don't send the files through WhatsApp, Telegram photos or a video site.** They compress them again and remove the HDR. Screen mirroring doesn't work either.

## Player apps

The player matters as much as the TV.

- **In a hurry, on a Google TV box?** Use Just Player for the ten steps, with *Auto frame rate matching* and *Repeat toggle* on. Use Kodi for the sound formats. 💬
- **The TV's own media player** is the right one for the TV's formats.
- **On an Android box, Kodi** is a good start: it decodes in hardware, passes sound on, and is free. Turn on *Allow passthrough* and the formats of your soundbar ([settings](../15-audio-formats.md#if-the-format-does-not-arrive)), and *Adjust display refresh rate* for the motion files: *On start / stop*.
- **VLC** plays almost anything, but it can decode with the processor, without the video chip. A file that works in VLC may still not be supported by the TV or box. For the motion files turn on *Match display refresh rate*. 💬
- **Just Player** is a small free player for Android boxes. It stays open when a video ends, and then offers the next file of the folder.
- **Netflix, YouTube and the other apps** have players of their own. If a format works here, the TV can do it; the app must still offer it.

## Playback tips

Every video lasts long enough to read it and change a setting: one to three minutes where there is something to adjust, about half a minute to a minute where you only look or listen. Four habits save you from starting them again:

- **Use the TV's own remote for the TV's settings:** its menu opens on top of the video. For the settings of the box you must leave the video and start it again.
- **Pause only the still pictures:** 0.1 to 0.5, 1.3 to 1.5, 2.1 to 2.4, 2.7, 2.9, 2.10 and 5.1 to 5.4. In all the others the change or the movement is the test. ❓ On some TVs and boxes the controls cover the text, or the screen saver starts: then let the video repeat instead.
- **Let the video repeat.** Nearly all of them join up, so you hardly notice the start.
- **Wait for the picture.** When the format changes, the TV can go black for a few seconds. The videos show everything from the first picture to the last, so you lose little.

| Player | Repeat | When a video ends | Worth turning on |
|---|---|---|---|
| **[Just Player](https://github.com/moneytoo/Player)** | Hold down the gear to open the settings, turn on *Repeat toggle*, restart the app: a repeat button appears | It stays open | *Auto frame rate matching*: it is off at first |
| **[VLC](https://docs.videolan.me/vlc-user/android/3.X/en/video/video_player.html)** | *Repeat mode*, in the options of the player | It goes back to the list ❓ | *Match display refresh rate*, in the *Video* settings: it is off at first. From version 3.5.4 |
| **Kodi** | In the playlist window, not among the buttons of the video | It goes back to the list | *Delay after change of refresh rate*, about 5 seconds, if the start is always black (settings level *Advanced* or *Expert*) |

❓ We read this in the documents and in the code of the three players; we have not tried it on a TV.
