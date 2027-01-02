# Test files

> Videos made by us to check your TV, box and soundbar: HDR, 4K, motion, black, sound. Play them on the TV and keep these pages open on your phone or computer: they explain what you see, why, and what to change. The labels are explained in the [README](../README.md#reliability-labels).

## What to do

1. **[Download the ZIP](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)**, unzip it and [copy the folder to the TV or box](tests/get-the-files.md).
2. **On the TV,** start from the folder `0-start-here` and go in order.
3. **On your phone,** scan the QR code of the video. It opens the explanation of that very test.

**No phone at hand?** Each video has its number at the top left: *0.4* is file 04 of folder 0. Find the same number in these pages.

| Folder on the TV | Page to keep open | Play it if you want to know |
|---|---|---|
| `0-start-here` | **[0 · Settings in ten steps](tests/0-start-here.md)** | Are the main settings right? About half an hour: for most people it is enough |
| `1-basics` | [1 · Black, white and sharpness](tests/1-basics.md) | Can I set black, white and sharpness more finely? |
| `2-hdr` | [2 · HDR](tests/2-hdr.md) | Do HDR10, HDR10+, Dolby Vision and HLG really work? Do 10 bits arrive? |
| `3-codecs` | [3 · Video codecs](tests/3-codecs.md) | Which files can my TV or box play? |
| `4-motion` | [4 · Motion](tests/4-motion.md) | Why do films jerk, and how do I cure it? |
| `5-processing` | [5 · Picture processing](tests/5-processing.md) | What do upscaling and AI functions do to the picture? |
| `6-sound` | [6 · Sound](tests/6-sound.md) | Which sound formats arrive, and is the sound in time with the picture? |

Also: [Copying and playing the files](tests/get-the-files.md) · [Atmos and other clips](tests/other-clips.md)

## How to read a video

Every video has the same layout. The words at the left say what each line is for:

| Word on the screen | What it tells you |
|---|---|
| **LOOK** or **LISTEN** | Where to look, or what to listen for |
| **GOOD** | What you find if all is well |
| **IF NOT** | What to change first. The page has the whole list |
| **NORMAL** | Something that looks wrong but isn't |
| **MEANS** | What your answer says about the TV |
| **TRY** | A setting to switch off and on while you look |
| **SEE**, **SAME?** | Only in 4.8: what the example shows, and what to do if your films look like it |

The videos are in English only, to keep the words large. These pages say the same things, and more, in English and Italian.

## TV or box

**Play the files with what you use for films.** The TV's USB port tests only the TV. A box tests the box, the cable and the TV together.

If something fails through the box, play the same file with the TV's own player:

- **It works there:** the fault is in the box, the cable, the HDMI port or the player app.
- **It fails there too:** the TV can't do it, or one of its settings is wrong.

Which setting is where: [TV or box](../settings/tv-or-box.md).

## Hidden words

Some videos hide words that appear only when a format is really decoded, or only when something is wrong. So you don't have to trust a logo. The one exception is 0.2: there you need both, *HDR ON* and the logo.

| Test | If it works | If it doesn't |
|---|---|---|
| [0.2](tests/0-start-here.md#t0-2) HDR | *HDR ON* | *NOT HDR* |
| [0.3](tests/0-start-here.md#t0-3) Every pixel of 4K | *4K OK* | *NOT 4K* |
| [2.2](tests/2-hdr.md#t2-2) 10 bits | *10 BITS*, twice | *10 BITS*, once |
| [2.5](tests/2-hdr.md#t2-5) HDR10+ ❓ | *HDR10+ OK* lights up for 3 seconds, every 6 | Nothing |
| [2.7](tests/2-hdr.md#t2-7) Dolby Vision 8.1 | *DOLBY VISION OK*, in green | *HDR10 ONLY* |
| [2.9](tests/2-hdr.md#t2-9) Dolby Vision 5 | *DOLBY VISION OK*, and natural colors | Purple and green colors |

⚠️ **From your seat, not with your nose on the screen.** *NOT HDR* and *NOT 4K* hide in a pattern of tiny dots that your eye must blend. A faint trace of them is normal. They count only if you read them easily.

## How far to trust them

❓ **Not yet checked one by one on a real TV.** We checked every file on a computer: format, light levels, metadata, channels. If a file misbehaves on your TV, [tell us](../CONTRIBUTING.md) the model and the number of the test.

Free to use and share (CC BY-SA 4.0). We computed every picture and sound; nothing is taken from films.

## Your results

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
- ⚠️ The TrueHD and DTS encoders of ffmpeg are marked *experimental*. The files decode correctly on a computer, and the TrueHD comes back bit for bit. If a receiver refuses them, try a clip from the Kodi list before you blame the receiver.
- **Hidden words** use differences that only the right path keeps: a curve, one bit, one pixel, every second picture. How each one works is in the entry of its test.
- **QR codes:** version 4, error correction M, as bright as the text next to them and no brighter, so that they don't disturb the tests in the dark. Each one holds only the address of this site and the number of the test.
- **Pictures in these pages:** taken from the finished files. Where two are shown, the lower one is calculated: what the file looks like when something goes wrong.
- **Trademarks:** Dolby, Dolby Vision, Dolby Atmos, DTS, DTS:X and HDR10+ belong to their owners, who did not make or approve these files.

</details>
