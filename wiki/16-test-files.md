# Test files for your TV, box and soundbar

> One ZIP with all our test videos: HDR10, HDR10+, Dolby Vision, HLG, codecs, motion, upscaling and sound. Copy it to the TV, play a file and see at once whether that format really works. The labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

1. **[Download the test pack (ZIP)](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)** and unzip it.
2. **Put the folder on the TV or box:** by USB stick or [over Wi-Fi](#put-the-files-on-the-tv-or-box). The box's own memory is the better place.
3. **Start from the folder `0-start-here`.** Its files are the [ten steps](#check-your-settings-in-ten-steps), already in order. Each video says on the screen, in English and Italian, what to look for and what to change.
4. **Test on the device you watch films with.** The TV's USB port tests the TV. A box tests the box, the cable and the TV together.

Free to use and share (CC BY-SA 4.0). We computed every picture and sound; nothing is taken from films.

❓ **Not yet checked one by one on a real TV.** We checked every file on a computer: format, light levels, metadata, channels. If a file misbehaves on your TV, [tell us](../CONTRIBUTING.md) the model and the file name.

## Put the files on the TV or box

| Way | Good for | How |
|---|---|---|
| **USB stick** | Any TV | Format it as FAT32 (works almost everywhere) or exFAT (recent devices). Copy the folder, plug it in, open the media player |
| **LocalSend** | Google TV and Android boxes | Free app. Install it on the phone or computer **and** on the TV, on the same Wi-Fi. Choose *Send › Folder* and pick the TV |
| **Network** | TVs and boxes with Kodi or a similar player | Share the folder from a computer and open it in the player |
| **Link** | Boxes with a browser or the *Downloader* app | Type the address of a single file |

**Why the internal memory is better.** A slow stick can make a video jerk, and you would blame the codec. ✅ LocalSend saves on the internal memory of a TV, even when a disk is connected ([LocalSend, request 1299](https://github.com/localsend/localsend/issues/1299)). The pack is about 225 MB to download and 337 MB unpacked.

❓ On LG and Samsung TVs we found no official way to copy videos to the internal memory. Use a stick there: our files are small, and nearly any stick is fast enough.

⚠️ **Don't send the files through WhatsApp, Telegram photos or a video site.** They compress them again and remove the HDR. Screen mirroring doesn't work either.

### Which player to use

The player matters as much as the TV.

- **In a hurry, on a Google TV box?** Use Just Player for the ten steps, with *Auto frame rate matching* and *Repeat toggle* on. Use Kodi for the sound formats. 💬
- **The TV's own media player** is the right one for the TV's formats.
- **On an Android box, Kodi** is a good start: it decodes in hardware, passes sound on, and is free. Turn on *Allow passthrough* and the formats of your soundbar ([settings](15-audio-formats.md#when-the-format-does-not-arrive)), and *Adjust display refresh rate* for the motion files: *On start / stop*.
- **VLC** plays almost anything, but it often decodes by itself. A file that works in VLC may still not be supported by the device. 💬
- **Just Player** is a small free player for Android boxes. It stays open when a video ends, and then offers the next file of the folder.
- **Netflix, YouTube and the other apps** have players of their own. If a format works here, the TV can do it; the app must still offer it.

### Make it comfortable

Every video lasts long enough to read it and change a setting: one to three minutes where there is something to adjust, about half a minute to a minute where you only look or listen. Four habits save you from starting them again:

- **Use the TV's own remote for the TV's settings:** its menu opens on top of the video. For the settings of the box you must leave the video and start it again.
- **Pause only the still pictures:** *sdr-no-badge*, *hdr10-levels*, *pixel-exact*, *black-words*, *white-words*, *detail*. In all the others the change or the movement is the test. ❓ On some devices the controls cover the text, or the screen saver starts: then let the video repeat instead.
- **Let the video repeat.** Nearly all of them join up, so you hardly notice the start.
- **Wait for the picture.** When the format changes, the TV can go black for a few seconds. The videos show everything from the first picture to the last, so you lose little.

| Player | Repeat | When a video ends | Worth turning on |
|---|---|---|---|
| **[Just Player](https://github.com/moneytoo/Player)** | Hold down the gear to open the settings, turn on *Repeat toggle*, restart the app: a repeat button appears | It stays open | *Auto frame rate matching*: it is off at first |
| **[VLC](https://docs.videolan.me/vlc-user/android/3.X/en/video/video_player.html)** | *Repeat mode*, in the options of the player | It goes back to the list ❓ | – |
| **Kodi** | In the playlist window, not among the buttons of the video | It goes back to the list | *Delay after change of refresh rate*, about 5 seconds, if the start is always black (settings level *Advanced* or *Expert*) |

❓ We read this in the documents and in the code of the three players; we have not tried it on a TV.

## Check your settings in ten steps

First choose the picture mode you use for films, and dim the lights. Then play the folder `0-start-here` from top to bottom: each step relies on the ones before. Count on about half an hour.

| | Play | It is right if | If not, on the box | If not, on the TV |
|---|---|---|---|---|
| 1 | [sdr-no-badge](../assets/test-pack/0-start-here/01-sdr-no-badge.mp4) | No HDR or Dolby Vision badge | Turn on *Match content* (dynamic range) | Turn off *SDR to HDR* |
| 2 | [hdr10-levels](../assets/test-pack/0-start-here/02-hdr10-levels.mp4) | The HDR badge appears | Allow the HDR formats | [Enhanced HDMI format](../settings/settings-explained.md#enhanced-hdmi-format) on, for that port (*HDMI Ultra HD Deep Colour* on LG) |
| 3 | [pixel-exact-2160p](../assets/test-pack/0-start-here/03-pixel-exact-2160p.mp4) | From your seat, an even gray | Output at 2160p | *Just Scan*; lower *Sharpness* |
| 4 | [black-words](../assets/test-pack/0-start-here/04-black-words.mp4) | In the dark you read *4 %*, and if possible *2 %*, but not *BLACK TOO HIGH* | Color format on automatic | All the words missing, or the picture washed out: [HDMI black level](../settings/settings-explained.md#hdmi-black-level-range) on Auto first. Then the [black level](../settings/settings-explained.md#brightness-black-point) |
| 5 | [white-words](../assets/test-pack/0-start-here/05-white-words.mp4) | You read all three percentages | – | Lower [Contrast](../settings/settings-explained.md#contrast) |
| 6 | [pan-24](../assets/test-pack/0-start-here/06a-pan-24.mp4) · [pan-25](../assets/test-pack/0-start-here/06b-pan-25.mp4) | Small steps, all equal | *Match content frame rate* on *Always*, **and** in the player: *Auto frame rate matching* in Just Player, *Adjust display refresh rate* in Kodi | *Real Cinema* or *Film mode* on, [motion smoothing](../settings/settings-explained.md#motion-interpolation) off |
| 7 | [noise-reduction-24](../assets/test-pack/0-start-here/07-noise-reduction-24.mp4) | From close up you read *SOFT* and *STRONG* | AI picture functions off, if the box has them | *Noise reduction* and *MPEG noise reduction* off |
| 8 | [constant-center](../assets/test-pack/0-start-here/08-constant-center.mp4) | The center never changes | AI picture functions off, if the box has them | [Picture enhancements](../settings/settings-explained.md#picture-enhancements) and light sensor off |
| 9 | [local-dimming-hdr](../assets/test-pack/0-start-here/09-local-dimming-hdr.mp4) | *STARS* stays readable, with a small glow around the square | – | Try the levels of [Local dimming](../settings/settings-explained.md#local-dimming). Skip this step if your TV has none |
| 10 | [dolby-digital-plus-5.1](../assets/test-pack/0-start-here/10a-dolby-digital-plus-5.1.mp4) · [quiet-and-loud](../assets/test-pack/0-start-here/10b-quiet-and-loud.mp4) | Each speaker plays when it lights up on the screen; each step is louder than the one before | *Surround sound* on automatic | [eARC or ARC](06-audio.md#hdmi-arc-earc-or-optical) on; *night mode* and *automatic volume* off |

- **Step 4, LG TVs of 2020:** the item *Black Level* is the HDMI one. The black level is *Brightness*.
- **Step 4, *BLACK TOO HIGH* never appears, whatever you do?** Some boxes cut the signal below black. Lower the black level until *2 %* disappears, then go back one step.
- **Step 4, LCD TVs:** in the dark black always looks a little gray. That is the panel, not a setting.
- **Step 6 still uneven, but the TV's information screen says 24 Hz?** It may be the limit of the panel: there is nothing left to set.
- **Step 8 still changes with everything off?** It is probably the TV's own power or backlight control. 💬 There may be nothing left to set.
- **Step 10, only the TV's own speakers:** everything comes from two. Normal.
- **Then repeat for HDR.** The TV keeps separate settings for HDR. Play *hdr10-levels* again and, while it is on the screen, turn off motion smoothing, noise reduction and the picture enhancements there too. Leave brightness and contrast as they are.

**Using a box?** Do all ten through the box, then look at [what to expect from it](../settings/players.md#what-a-google-tv-streamer-can-play).

## Words that give the answer

Some videos hide words that appear only when a format is really decoded, or only when something is wrong. No need to trust a logo: read the screen.

| Words | File | What they mean |
|---|---|---|
| **DOLBY VISION OK**, green | [dolby-vision-8.1-hidden-text](../assets/test-pack/2-hdr/dolby-vision-8.1-hidden-text.mp4) · [dolby-vision-5-colors](../assets/test-pack/2-hdr/dolby-vision-5-colors.mp4) | Dolby Vision is really decoded |
| **HDR10 ONLY**, white | [dolby-vision-8.1-hidden-text](../assets/test-pack/2-hdr/dolby-vision-8.1-hidden-text.mp4) | The file plays as HDR10, whatever the logo says |
| **HDR10+ OK**, lights up every 3 seconds | [hdr10plus-hidden-text](../assets/test-pack/2-hdr/hdr10plus-hidden-text.mp4) | HDR10+ is really used |
| **NOT HDR** | [hdr10-hidden-text](../assets/test-pack/2-hdr/hdr10-hidden-text.mp4) | The file is shown as normal video |
| **10** and **BIT**, in the dark | [hdr10-hidden-text](../assets/test-pack/2-hdr/hdr10-hidden-text.mp4) | Equally faint: all 10 bits arrive. One clear, one missing: only 8 bits are left |
| **FILM GRAIN**, in moving sand | [av1-film-grain-4k24](../assets/test-pack/3-codecs/av1-film-grain-4k24.mp4) | The player draws the grain that AV1 asks for |
| **LOST FRAMES** | [hevc-10bit-4k60](../assets/test-pack/3-codecs/hevc-10bit-4k60.mp4) · [av1-10bit-4k60](../assets/test-pack/3-codecs/av1-10bit-4k60.mp4) · [motion-60](../assets/test-pack/4-motion/motion-60.mp4) | The device drops pictures |
| **BLACK TOO HIGH** | [black-words](../assets/test-pack/0-start-here/04-black-words.mp4) | The black level is too high: black is gray |
| **NOT 4K** | [pixel-exact-2160p](../assets/test-pack/0-start-here/03-pixel-exact-2160p.mp4) | Something scales or sharpens the picture: 1080p output, cut edges, or *Sharpness* too high |

⚠️ **From your seat, not with your nose on the screen.** *NOT HDR* and *NOT 4K* hide in a pattern of tiny dots that your eye must blend. A faint trace of them is normal. They count only if you read them easily.

❓ **HDR10+ is the least certain.** Each TV maker may apply the curve in its own way. If *HDR10+ OK* never lights up but the HDR10+ badge is on, play the [A/B file](#hdr-files) too before you decide.

**Where hidden words are not possible:**

- **HLG** is made to look right on old TVs too, so nothing can tell them apart.
- **Motion smoothing (MEMC)** is different on every TV. We tried, and the words broke up instead of appearing. Use the [fence](#motion-files).
- **H.264, VP9 and VVC:** if the video plays, the codec works. There is nothing more to discover.
- **Sound** cannot write on the screen. The display of the soundbar is the answer.

## Basic files

Folder `1-basics`: black, white, sharpness, grays and shape. Useful if you want to go beyond the ten steps. They are explained step by step in [Calibration](08-calibration.md#by-eye-patterns-for-black-level-and-sharpness).

Before you trust them, do **four checks**:

1. The picture mode is the same as for films.
2. In the sharpness pattern, the outer white line is visible on all four sides.
3. In the same pattern, the 1-pixel lines are separate lines and not flat gray.
4. In the black pattern, the bars −2 and −1 appear when you raise the black level. If they never do, use the 2 % bar.

## HDR files

Folder `2-hdr`; *hdr10-levels* is in `0-start-here`. All in 4K, 10 bits, 24 pictures per second.

| File | It works if | It doesn't if |
|---|---|---|
| [hdr10-levels](../assets/test-pack/0-start-here/02-hdr10-levels.mp4) | The HDR badge appears; in the dark you see the shadow bars from 0.5 nits up. On an OLED also the darker ones | No badge, pale gray picture |
| [hdr10-hidden-text](../assets/test-pack/2-hdr/hdr10-hidden-text.mp4) | The top box is an even gray; *10* and *BIT* are equally faint | You clearly read *NOT HDR*; only one of *10* and *BIT* is there |
| [hdr10-says-1000-nits](../assets/test-pack/2-hdr/hdr10-says-1000-nits.mp4) and [hdr10-says-10000-nits](../assets/test-pack/2-hdr/hdr10-says-10000-nits.mp4) | *Not a fault either way.* Photograph both with the phone, at the same exposure. Different brightness: your TV uses the HDR10 label. Same: it ignores it | |
| [hdr10plus-hidden-text](../assets/test-pack/2-hdr/hdr10plus-hidden-text.mp4) | *HDR10+ OK* lights up every 3 seconds | The screen stays almost black |
| [hdr10plus-a-b](../assets/test-pack/2-hdr/hdr10plus-a-b.mp4) | HDR10+ badge, and the brightness jumps when the letter changes | Only HDR10, and nothing moves |
| [dolby-vision-8.1-hidden-text](../assets/test-pack/2-hdr/dolby-vision-8.1-hidden-text.mp4) | *DOLBY VISION OK* in green | *HDR10 ONLY* in white |
| [dolby-vision-8.1-a-b](../assets/test-pack/2-hdr/dolby-vision-8.1-a-b.mp4) | Dolby Vision badge, and the brightness jumps with the letter | HDR badge, and nothing moves: it plays as HDR10 |
| [dolby-vision-5-colors](../assets/test-pack/2-hdr/dolby-vision-5-colors.mp4) | *DOLBY VISION OK* in green; skin, blue, green, red, yellow, gray, in this order | No words; purple, green, brown, violet, pink; only the gray is right |
| [hlg-levels](../assets/test-pack/2-hdr/hlg-levels.mp4) | HDR or HLG badge, steps without jumps | No badge, washed-out colors |

**How the A/B files work.** If your TV doesn't support the format, nothing jumps: that is normal. The picture never changes. Only the hidden notes do: scene A asks for a normal picture, scene B for a much darker one. If you see a jump, the notes are being used. We exaggerated them on purpose, so don't judge the beauty of the picture.

⚠️ A very bright TV may have little to adapt, and the jump may be small. A TV in *Dolby Vision Vivid* or with its own dynamic tone mapping can hide it: use the cinema mode.

**Bright strip in *hdr10-levels*.** Bars that melt into the strip are details that your TV cuts off. If you see them all, the TV squeezes the highlights instead of cutting them ([tone mapping](04-hdr.md#tone-mapping)).

What the formats are: [HDR formats, one by one](12-hdr-formats.md).

## Codec files

Folder `3-codecs`. The same scene in every format. The clips last from 25 seconds to a minute, and repeat without a visible jump.

| File | What it tells you |
|---|---|
| [mpeg2-1080p25](../assets/test-pack/3-codecs/mpeg2-1080p25.mpg) | Old TV recordings and DVD files |
| [h264-1080p24](../assets/test-pack/3-codecs/h264-1080p24.mp4) · [h264-4k24](../assets/test-pack/3-codecs/h264-4k24.mp4) | The first must work everywhere |
| [hevc-8bit-4k24](../assets/test-pack/3-codecs/hevc-8bit-4k24.mp4) · [hevc-10bit-4k24](../assets/test-pack/3-codecs/hevc-10bit-4k24.mp4) | Needed for 4K HDR |
| [hevc-10bit-4k60](../assets/test-pack/3-codecs/hevc-10bit-4k60.mp4) | The hardest HEVC a 4K TV has to play. *LOST FRAMES* must not be readable |
| [vp9-4k30](../assets/test-pack/3-codecs/vp9-4k30.webm) | YouTube in 4K |
| [av1-10bit-4k24](../assets/test-pack/3-codecs/av1-10bit-4k24.mp4) · [av1-10bit-4k60](../assets/test-pack/3-codecs/av1-10bit-4k60.mp4) | Netflix and YouTube on recent devices. In the 60 file, *LOST FRAMES* must not be readable |
| [av1-film-grain-4k24](../assets/test-pack/3-codecs/av1-film-grain-4k24.mp4) | *FILM GRAIN* appears: the grain of the film is drawn |
| [av1-hdr10-4k24](../assets/test-pack/3-codecs/av1-hdr10-4k24.mp4) | AV1 and HDR together |
| [vvc-4k24](../assets/test-pack/3-codecs/vvc-4k24.mp4) | The future: on most devices it will not play, and that is normal |

**It works if** the video starts and the white block runs smoothly. **Wide bands in the sky** in a 10-bit file mean that somewhere only 8 bits are left, or that the TV's processing adds them. In the 8-bit files some bands are normal.

⚠️ These clips are light: simple drawings need little data. A device that plays them may still struggle with a 4K disc at 80 Mbps. For that there are the heavy clips.

### Heavy clips: does the device keep up?

**What they are for.** A video is a stream of data. For a film in 4K, Netflix asks for a line of [15 Mbps](https://help.netflix.com/en/node/306); a 4K disc often needs 50 to 80 and more. 💬 A weak chip, a slow USB stick or a poor Wi-Fi may play the first and stumble on the second. Play the clip: if the blocks run smoothly, your device copes with that much data.

| Clip, 20 seconds | Size | If it runs smoothly |
|---|---|---|
| [HEVC 4K, 40 Mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/hevc-4k24-40mbps.mp4) | 96 MB | Streaming is no problem, nor are most films in files |
| [HEVC 4K, 80 Mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/hevc-4k24-80mbps.mp4) | 206 MB | It copes with most 4K discs too |

They are not in the ZIP, because of their size. Copy them next to the other files. Let them repeat. To test the Wi-Fi, play them over the network for a few minutes: a player stores the first seconds in its memory. To find the exact limit, [Jellyfin](#clips-made-by-others) has clips at many more data rates.

What the codecs are: [Video codecs, one by one](13-video-codecs.md).

## Motion files

Folder `4-motion`; *pan-24* and *pan-25* are in `0-start-here`.

**Slow pans**, for films: a street at dusk slides by slowly, as in a film shot. Look at the lamp posts.

| File | Good | What to change if it isn't |
|---|---|---|
| [pan-24](../assets/test-pack/0-start-here/06a-pan-24.mp4) | Small steps, all equal. They are visible, and that is how film looks | Uneven, or two small hitches a second: *match frame rate* on the box; *Real Cinema* or *Film mode* on the TV helps on some models. Too smooth: motion smoothing off |
| [pan-25](../assets/test-pack/0-start-here/06b-pan-25.mp4) | The same, for European series and TV channels | Uneven only here: the box sends 60 Hz. *Match frame rate*, or 50 Hz by hand |
| [pan-23.976-long](../assets/test-pack/4-motion/pan-23.976-long.mp4) | Three minutes at the speed of many streaming films | One single hitch every 40 seconds or so is harmless. Two a second mean a 50 Hz signal: *match frame rate* |
| [faults-60](../assets/test-pack/4-motion/faults-60.mp4) | *Nothing to pass here.* Five faults, 30 seconds each, with the remedy on the screen: uneven steps, 25 in 60, smoothed, blended, lost pictures | The fault that looks like your *pan-24* is yours |
| [sharp-motion-60](../assets/test-pack/4-motion/sharp-motion-60.mp4) | You read the moving words at 300 pixels a second | Blur comes from the screen. *LED Motion Clear* or *Clear Motion* helps for sport; for films leave it off |

⚠️ Play *faults-60* and *sharp-motion-60* with the TV receiving 60 Hz and motion smoothing off. At 50 Hz they lose pictures of their own. One single hitch now and then is harmless here too.

All the ways to adapt the frames, with a chart: [Every way to fit 24 pictures into a TV](02-frame-rate-and-motion.md#every-way-to-fit-24-pictures-into-a-tv).

**Six speeds of the same scene:** [23.976](../assets/test-pack/4-motion/motion-23.976.mp4), [24](../assets/test-pack/4-motion/motion-24.mp4), [25](../assets/test-pack/4-motion/motion-25.mp4), [30](../assets/test-pack/4-motion/motion-30.mp4), [50](../assets/test-pack/4-motion/motion-50.mp4) and [60](../assets/test-pack/4-motion/motion-60.mp4) pictures per second. Everything moves at the same speed in all of them.

| Look at | Good | Bad |
|---|---|---|
| **The cells** below the picture, filmed in slow motion with a phone | They light in order, each for the same time | One is skipped (a lost picture) or stays on longer (judder) |
| ***LOST FRAMES***, at the top of the 60 file | You can't read it | You read it: pictures are being lost |
| **The fence** in front of the moving strip | Clean edges around the posts | Broken or trembling edges: [motion smoothing](14-picture-processing.md#memc-motion-smoothing) is on |
| **24 against 60** | 24 is clearly less fluid | They look the same: motion smoothing is on |
| **The TV's information screen** | It follows the file: 24, 50, 60 Hz | Always 60: turn on [match frame rate](../settings/settings-explained.md#match-frame-rate-and-dynamic-range) |

## Processing files

Folder `5-processing`.

| File | What to do |
|---|---|
| [540p](../assets/test-pack/5-processing/detail-540p.mp4), [720p](../assets/test-pack/5-processing/detail-720p.mp4), [1080p](../assets/test-pack/5-processing/detail-1080p.mp4), [2160p](../assets/test-pack/5-processing/detail-2160p.mp4) | Play them with *Super Resolution* or *AI-SR* off, then on. Sharper letters are good. Outlines, and lines that the 2160p file doesn't have, are invented |

**In a hurry?** Play only 1080p, off and on, then 2160p as the reference.

*pixel-exact-2160p* and *constant-center*, in `0-start-here`, are steps 3 and 8 of [Check your settings](#check-your-settings-in-ten-steps).

What the functions do: [Picture processing](14-picture-processing.md).

## Settings files

*sdr-no-badge*, *black-words*, *white-words*, *noise-reduction-24* and *local-dimming-hdr* are steps 1, 4, 5, 7 and 9 of [Check your settings](#check-your-settings-in-ten-steps), in `0-start-here`. Each one answers a single question: is this setting right?

❓ **Local dimming only exists on some TVs.** Without it the whole screen brightens a little in the dark, whatever you choose: nothing to set. On an OLED there is no glow at all.

## Sound files

Folder `6-sound`; *dolby-digital-plus-5.1* and *quiet-and-loud* are in `0-start-here`. A soft noise comes from one speaker at a time, while the screen shows which one. The round repeats, because the start can get lost while the soundbar changes format.

| File | The soundbar or receiver should show |
|---|---|
| [pcm-2.0](../assets/test-pack/6-sound/pcm-2.0.mkv) · [pcm-5.1](../assets/test-pack/6-sound/pcm-5.1.mkv) · [pcm-7.1](../assets/test-pack/6-sound/pcm-7.1.mkv) | PCM, or *Multi PCM* |
| [dolby-digital-5.1](../assets/test-pack/6-sound/dolby-digital-5.1.mp4) | Dolby Digital |
| [dolby-digital-plus-5.1](../assets/test-pack/0-start-here/10a-dolby-digital-plus-5.1.mp4) | Dolby Digital Plus, DD+ |
| [dolby-truehd-5.1](../assets/test-pack/6-sound/dolby-truehd-5.1.mkv) | Dolby TrueHD |
| [dts-5.1](../assets/test-pack/6-sound/dts-5.1.mkv) | DTS |
| [dts-hd-ma-5.1](../assets/test-pack/6-sound/dts-hd-ma-5.1.mkv) | DTS-HD MA, or *DTS-HD Master*. If it shows only DTS, the lossless part is lost on the way |
| [aac-5.1](../assets/test-pack/6-sound/aac-5.1.mp4) · [flac-5.1](../assets/test-pack/6-sound/flac-5.1.mkv) | PCM: the player decodes them, and that is right |
| [lip-sync-pcm](../assets/test-pack/6-sound/lip-sync-pcm.mkv) · [lip-sync-dolby-digital](../assets/test-pack/6-sound/lip-sync-dolby-digital.mp4) | Flash and click together |
| [quiet-and-loud](../assets/test-pack/0-start-here/10b-quiet-and-loud.mp4) | *Listen.* First ten seconds to set the volume, then eight steps, 6 dB apart, twice. If the last ones sound alike, *night mode* or *automatic volume* is on |
| [bass-steps](../assets/test-pack/6-sound/bass-steps.mp4) | *Listen.* Ten steps from 200 down to 25 Hz. They fade at the bottom: normal. One missing in the middle: move the subwoofer or change its crossover |

**How to read the result:**

- **The name of the format appears:** passthrough works.
- **PCM appears and every speaker plays:** the TV or box decodes. Also fine, except for Atmos and DTS:X.
- **PCM appears and only left and right play:** the sound is reduced to stereo. Check the output setting, or [ARC and eARC](06-audio.md#hdmi-arc-earc-or-optical).
- **Silence:** the format is not supported. On many TVs this is normal for DTS and TrueHD. LG, for example, left DTS out of its 2020 to 2022 TVs and again from 2025 ([details](06-audio.md#hdmi-arc-earc-or-optical)).
- **The wrong speaker plays:** two cables are swapped, or the layout is set wrongly.

⚠️ **Start with the volume low.** A device that doesn't recognize a format can play it as loud noise.

**Lip sync:** read where the needle is when you hear the click. To the right of zero the sound is late by that many milliseconds. Test PCM and Dolby Digital separately, because decoding takes time.

What the formats are: [Audio formats, one by one](15-audio-formats.md).

### What the pack can't contain

**Dolby Atmos and DTS:X.** The good clips belong to Dolby and DTS, which don't let others hand them out. So here are the links:

| Format | Clip | How to get it |
|---|---|---|
| **Atmos** | [Voices that name each speaker, 1080p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1920x1080p_25fps_h265_6ch_640kbps_ddp_joc.mp4) (32 MB) · [the same in 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (32 MB) | Direct download from Dolby |
| **Atmos, lip sync** | [Picture and sound together, 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/AVSync_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (15 MB) | Direct download from Dolby |
| **Atmos in TrueHD** | [Dolby trailers](https://www.demolandia.net/cinema/dolby-demo-trailers-hd.html): *Amaze*, *Audiosphere* | Choose the clip on the page of Demolandia |
| **DTS:X** | [DTS trailers](https://www.demolandia.net/cinema/dts-demo-trailers-hd.html): *DTS X Object Emulator* (101 MB), *DTS:X Out of the Box* | Choose the clip on the page of Demolandia |

⚠️ Dolby allows its clips only for your own tests, and not to be passed on ([license](https://ott.dolby.com/spott_releases/eula.html)). An Atmos film on Netflix or Apple TV works too.

**Can't we make our own Atmos?** ⚠️ Free programs can write it, but devices may refuse it. Real Atmos in Dolby Digital Plus carries a sort of signature, made with a secret key. Without it the author of one of these programs got silence from an iPhone ([JOCForge](https://github.com/chyinan/JOCForge)), and the author of another warns that Dolby's decoders play the objects only with that signature ([ICL Forge](https://github.com/iainchesworthlabs/iclforge)). A test that fails on a healthy soundbar is worse than no test.

## Clips made by others

These are the collections most often used for such tests. ✅ Links checked on 1 January 2027. We did not test every file in them.

| Collection | What it has | Notes |
|---|---|---|
| [Kodi samples](https://kodi.wiki/view/Samples) | Nearly everything: Atmos, TrueHD 7.1, DTS-HD MA and HRA, DTS:X, HDR10+, Dolby Vision, VC-1, 3D | The reference list. Files are on Mega and Google Drive, collected by users; some come from discs |
| [Jellyfin test videos](https://repo.jellyfin.org/test-videos/) | H.264, HEVC, AV1, HDR10, HLG, Dolby Vision 5 and 8.1, from 3 Mbps up to very heavy 4K | The best for testing **how much data** a device can take. Free license (CC BY-SA 4.0) |
| [Demolandia](https://www.demolandia.net/cinema.html) | The Dolby, DTS and THX trailers shown in cinemas and shops; [4K videos](https://www.demolandia.net/4k-video-test.html) of TV makers | Property of their owners |
| [FF Pictures](https://ff.de/hdr10plus-metadata-test/) | One minute of HDR10+ with exaggerated notes | The same idea as our A/B file, with real pictures |
| [Netflix Open Content](https://opencontent.netflix.com/) | Short films in HDR, Dolby Vision and Atmos, at studio quality | Free license (CC BY 4.0). Very large files, for experts |
| [Trinnov trailers](https://hub.trinnov.com/trailers) | Atmos, DTS:X and Auro-3D trailers | By a maker of cinema processors |
| [The Digital Theater](https://thedigitaltheater.com/) | Atmos, DTS:X and IMAX trailers | Run by enthusiasts |

**For each format that is missing from our pack:**

| Format | Where | What should appear |
|---|---|---|
| **Atmos in Dolby Digital Plus** | Dolby's clips [above](#what-the-pack-cant-contain); Kodi samples, section on Atmos (*EAC3-JOC*) | *Dolby Atmos* |
| **Atmos in TrueHD** | Kodi samples or Demolandia (*Amaze*, *Audiosphere*) | *Dolby Atmos* or *Atmos/TrueHD* |
| **DTS-HD Master Audio, 7.1** | Kodi samples (*channel check*) | *DTS-HD MA* or *DTS-HD Master* |
| **DTS-HD High Resolution** | Kodi samples | *DTS-HD HRA* or *DTS-HD Hi Res* |
| **DTS:X** | Demolandia or Kodi samples (*object emulator*) | *DTS:X* |

## Keep a record

Results change with updates, so write them down with the date.

| | TV, own player | Box | Soundbar shows |
|---|---|---|---|
| HDR10 · HDR10+ · Dolby Vision 8.1 · Dolby Vision 5 · HLG | | | – |
| HEVC 60 · VP9 · AV1 · AV1 HDR10 · VVC | | | – |
| Dolby Digital · Dolby Digital Plus · TrueHD · DTS | | | |
| Atmos · DTS-HD MA · DTS:X | | | |

<details markdown="1">
<summary>For experts: how the files are made</summary>

- **Everything comes from one script**, [build_test_pack.py](https://github.com/NunzioLangiulli/home-cinema-guide/blob/main/tools/build_test_pack.py): pictures calculated from the formulas of BT.709, BT.2020 and BT.2100, and encoded with ffmpeg and the open tools [dovi_tool](https://github.com/quietvoid/dovi_tool) and [dcaxll](https://github.com/tinof/NuvioTV-Fork).
- **HDR10 levels:** PQ, BT.2020, limited range. Bars at 0.05, 0.1, 0.2, 0.5, 1, 2, 5 and 10 nits; 200 to 3,000 nits on a strip of 4,000; primary colors of BT.709, P3 and BT.2020. Mastering label 4,000 nits.
- **HDR10+:** profile B, target screen 400 nits, one set of data per picture. The curve of scene A follows the original up to the middle and then rolls off; that of scene B starts about five times lower.
- **Dolby Vision 8.1:** content mapping 2.9, HDR10 base. Scene A has neutral trims and a declared peak of 1,000 nits. Scene B declares 4,000 and carries a dark level 2 trim for screens of 100, 600, 1,000 and 2,000 nits. A TV that reads only one of the two still changes.
- **Dolby Vision 5:** the picture is converted to IPT-PQ-C2 with the matrices found in the metadata of a Jellyfin test file, and uses a copy of those metadata with our own light levels. Checked with the libplacebo decoder: patches and grays come back as intended.
- **Hidden words, Dolby Vision.** The metadata hold a curve for the light and two for the colors, which every decoder applies before anything else ([ETSI GS CCM 001](https://www.etsi.org/deliver/etsi_gs/CCM/001_099/001/01.01.01_60/gs_CCM001v010101p.pdf)). Ours send a few codes elsewhere: the green letters are 2 codes from their background (of 1,023) until the curve moves them to 560; the white ones, at 600, land on the background. The video is stored without loss, because one code of error would spoil the trick.
- **Hidden words, HDR10+.** Letters of 0.2 nits on black. Every second scene carries a curve that lifts the darkest 2.4 nits. With the formula of [SMPTE ST 2094-40](https://pub.smpte.org/latest/st2094-40/st2094-40-2020.pdf) as written in libplacebo, the letters reach 15 to 26 nits on screens from 300 to 3,000 nits.
- **Hidden words, HDR10.** *NOT HDR*: letters of 50 nits on a chessboard of 0 and 100. With the PQ curve the two give the same light; with gamma 2.4 the letters are 42 % brighter. *10 BIT*: codes 448 and 451, and 446 and 449. Cutting two bits cancels the first pair, rounding cancels the second.
- **Hidden words, 60 pictures per second.** The letters take two opposite colors in turn, at the same brightness: 60 times a second the eye sees gray. If every second picture is lost, one color remains.
- **Film grain.** The AV1 recipe gives strong grain to one shade of gray, that of the letters, and none to the background, less than 1 % darker.
- **Pixel by pixel.** A chessboard of single pixels at 20 % and 75 % of the signal, and letters in the one gray with the same average light. Any scaling averages signals instead of light, and the board gets darker than the letters.
- **Pans.** 288 pixels a second on a picture 1,920 wide: 12 pixels for each picture at 24. Each picture is blurred like a camera with a 180° shutter. Measured in the finished file: every step of *pan-24* is 12 pixels.
- **Faults.** All five are drawn into a 60 Hz file, so that they don't depend on the box; film mode or smoothing on the TV can still change them. Measured: pictures stay 3 and 2 frames in fault 1; 3, 2, 3, 2 and 2 in fault 2; the third moves at every frame; the last jumps by two steps once a second.
- **Words in the black and in the white.** Codes 20 and 25 on black 16, that is 2 % and 4 % of the signal, and the warning at code 5, below black, where a well set TV shows nothing. Codes 217, 224 and 231 on white 235.
- **Noise reduction.** The letters have the same average as the background; only their grain differs, with a spread of 5 and 10 codes. A strong noise filter (ffmpeg's *nlmeans* with s=3, p=5, r=9) cuts that of *SOFT* to 1.3 and that of *STRONG* to 6.6; a mild one (*hqdn3d*) cuts *SOFT* to 3.8. So compare with the function off and on.
- **Quiet and loud:** noise from −60 to −18 dBFS. **Bass:** narrow bands of noise, all within 2 dB of −20 dBFS.
- **DTS-HD Master Audio:** core by ffmpeg at 1,509 kbps, lossless part by dcaxll. Decoded with ffmpeg, all 1,728,000 samples of the six channels are identical to the original.
- **Heavy clips:** fine noise, which can't be compressed, at a constant rate. One second repeated twenty times: 38.6 and 82.5 Mbps measured.
- **HLG:** percentages of the signal from 2 to 100.
- **Sound:** pink noise from 500 to 2,000 Hz at −20 dBFS, 35 to 80 Hz for the subwoofer channel; 48 kHz; PCM in 16 bits, since here the channels are the test. ffmpeg's DTS encoder weakens the subwoofer channel, so there we made it 6.5 dB louder; after decoding it is within 2 dB of the other files from 35 to 65 Hz. Dolby Digital at 640 kbps, Dolby Digital Plus at 768, DTS at 1,509.
- ⚠️ The TrueHD and DTS encoders of ffmpeg are marked *experimental*. The files decode correctly on a computer, and the TrueHD comes back bit for bit. If a receiver refuses them, try a clip from the Kodi list before you blame the receiver.
- **Trademarks:** Dolby, Dolby Vision, Dolby Atmos, DTS, DTS:X and HDR10+ belong to their owners, who did not make or approve these files.

</details>
