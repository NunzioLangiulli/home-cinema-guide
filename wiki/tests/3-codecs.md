# 3 · Codec tests

> Keep this page open while you play the folder `3-codecs`. It tells you which kinds of video your TV or box can read, and how well. The labels are explained in the [README](../../README.md#reliability-labels).

## What to do

1. Play the files with **the player you use for films**. Another player on the same box can give another result.
2. Start from the ones you need: 3.5 and 3.6 for 4K films in files, 3.7 for YouTube, 3.8 and 3.9 for streaming today.
3. If one fails, try it with a second player before you blame the TV or box.

| Test | The question |
|---|---|
| [3.1](#t3-1) | Old TV recordings and DVD files? |
| [3.2](#t3-2) · [3.3](#t3-3) | The most common video, in HD and in 4K? |
| [3.4](#t3-4) · [3.5](#t3-5) | The video of 4K films, in 8 and 10 bits? |
| [3.6](#t3-6) | The same at 60 pictures a second? |
| [3.7](#t3-7) | YouTube in 4K? |
| [3.8](#t3-8) · [3.9](#t3-9) | The newest streaming, at 24 and 60? |
| [3.10](#t3-10) · [3.11](#t3-11) | The same with HDR, and with film grain? |
| [3.12](#t3-12) | The codec of the future? |
| [3.13](#t3-13) · [3.14](#t3-14) | A lot of data, as on a 4K disc? |

## How to read the codec videos

![A dark blue sky that gets lighter, six groups of fine lines, and a white block that crosses the screen](../../assets/test-stills/3-5.webp)

A **codec** is the method that shrinks a film. Your TV or box needs a chip that knows it: an update can't add it. The same scene is stored here in eleven files, with six codecs, so any difference comes from the player. Only 3.11 has a drawing of its own.

| What you see | What it means, and what to do |
|---|---|
| **The white block moves in small, equal steps** | Right: this format works. At 24, 25 and 30 pictures a second you see the steps. Only 3.6 and 3.9 look fluid |
| **The block stops and leaps**, or the picture freezes | The player decodes with the processor, which is too slow. In the player, turn *hardware decoding* on. If it doesn't help, this format is not for this box |
| **Black screen, or an error** | The format or the kind of file is not supported. A file with the same codec as MP4 or MKV may still work ([codec, container, format](../13-video-codecs.md#codec-container-format)) |
| **Sound missing** | There is none: these videos are silent |
| **Wide bands in the sky**, in a 10-bit file | Only 8 bits arrive, or the processing of the TV makes them. [2.2](2-hdr.md#t2-2) answers this for HDR, where it matters. For normal video a box may send 8 bits, and that is harmless. In the 8-bit files (3.1 to 3.4 and 3.7) some bands are normal |
| **The 1-pixel lines are an even gray**, seen from half a meter | Something scales the picture: [0.3](0-start-here.md#t0-3) |
| ***LOST FRAMES*** in the gray box (3.6 and 3.9) | The player drops pictures: see [3.6](#t3-6) |

**If a format fails, do you lose anything?** Not with streaming: each service sends the format your TV or box can play. You lose only with files of your own, and there you can look for another version.

These clips need little data, because the drawings are simple. For the weight of a real 4K film there are [3.13](#t3-13) and [3.14](#t3-14).

History and comparison: [Video codecs](../13-video-codecs.md).

<a id="t3-1"></a>

## 3.1 · MPEG-2

**File:** [01-mpeg2-1080p25](../../assets/test-pack/3-codecs/01-mpeg2-1080p25.mpg) · 34 seconds · 8 bits, 1080p, 25 a second

**What it is for.** DVDs and recordings of older TV channels. Practically every TV plays it.

**If it fails:** the box may lack the license, or the player may not accept `.mpg` files. Try VLC, which decodes it with the processor: at this size that is enough. More: [MPEG-2](../13-video-codecs.md#mpeg-2).

<a id="t3-2"></a>

## 3.2 · H.264 in HD

**File:** [02-h264-1080p24](../../assets/test-pack/3-codecs/02-h264-1080p24.mp4) · 1 minute 8 seconds · 8 bits, 1080p, 24 a second

**What it is for.** HD Blu-ray and most of the video on the web.

**If it fails:** the fault is not the format. This one must work everywhere: check that the file was copied whole, and try another player. Look at it first whenever something else doesn't work. More: [H.264](../13-video-codecs.md#h264-avc).

<a id="t3-3"></a>

## 3.3 · H.264 in 4K

**File:** [03-h264-4k24](../../assets/test-pack/3-codecs/03-h264-4k24.mp4) · 1 minute 8 seconds · 8 bits, 4K, 24 a second

**What it is for.** 4K videos of cameras, drones and some phones.

**If it fails** while 3.2 works: the chip reads H.264 only up to HD. It matters little for films, because 4K films use HEVC ([3.5](#t3-5)).

<a id="t3-4"></a>

## 3.4 · HEVC, 8 bits

**File:** [04-hevc-8bit-4k24](../../assets/test-pack/3-codecs/04-hevc-8bit-4k24.mp4) · 1 minute 8 seconds · 8 bits, 4K, 24 a second

**What it is for.** 4K video without HDR. It is the easier half of HEVC: compare its sky with that of 3.5, and you see what the two extra bits are for.

**If it fails:** HEVC is missing altogether, which is rare on a 4K TV. On a computer it can be a matter of an extra component of the system. More: [HEVC](../13-video-codecs.md#hevc-h265).

<a id="t3-5"></a>

## 3.5 · HEVC, 10 bits

**File:** [05-hevc-10bit-4k24](../../assets/test-pack/3-codecs/05-hevc-10bit-4k24.mp4) · 1 minute 8 seconds · 10 bits, 4K, 24 a second

**What it is for.** The video of 4K discs and of most 4K HDR streaming. **The most important file of this folder.**

**If it fails** while 3.4 works: the chip reads only 8 bits, so 4K HDR films in files won't play. Use another box for them.

**If the sky has wide bands:** turn off *Dynamic contrast* and lower *Sharpness*, because both make bands stronger. This file is normal video, and some boxes send that with 8 bits. Whether 10 bits arrive in HDR, where they count, is a question for [2.2](2-hdr.md#t2-2) ([banding](../01-image-pipeline.md#banding)).

<a id="t3-6"></a>

## 3.6 · HEVC, 10 bits, 60 a second

**File:** [06-hevc-10bit-4k60](../../assets/test-pack/3-codecs/06-hevc-10bit-4k60.mp4) · 25 seconds · 10 bits, 4K, 60 a second

![Above, all pictures arrive: in the gray box there is only a faint trace. Below, every second picture is lost: LOST FRAMES appears in color](../../assets/test-stills/3-6.webp)

**What it is for.** Sport, some concerts and 4K TV channels. It is the hardest HEVC that a 4K TV has to play: two and a half times the pictures of a film.

| What you see in the gray box | What it means, and what to do |
|---|---|
| **Nothing**, or a faint trace that shimmers | Right. All 60 pictures arrive |
| ***LOST FRAMES*** in red or green | Every second picture is lost. **On the box:** output at 60 Hz, not 30 or 24; enhanced HDMI format on, **on the TV**; no other app open |
| **The words flash** now and then | Single pictures get lost: copy the file into the memory of the box |

**If it fails but 3.5 works,** films are safe: they have 24 pictures a second.

<details markdown="1">
<summary>For experts: how the words work</summary>

The letters have one color in the even pictures and the opposite one in the odd ones, at the same brightness. Sixty times a second the eye mixes them into the gray of the box. If every second picture is missing, only one color is left. A function that inserts black frames or invents pictures can also make them show.

</details>

<a id="t3-7"></a>

## 3.7 · VP9

**File:** [07-vp9-4k30](../../assets/test-pack/3-codecs/07-vp9-4k30.webm) · 1 minute 8 seconds · 8 bits, 4K, 30 a second

**What it is for.** YouTube in 4K.

**If it fails:** the player may refuse only the *WebM* file. Open a 4K video in the YouTube app and turn on *Stats for nerds*: if it says *vp09* and 2160p, the chip knows it. More: [VP9](../13-video-codecs.md#vp9).

<a id="t3-8"></a>

## 3.8 · AV1, 10 bits

**File:** [08-av1-10bit-4k24](../../assets/test-pack/3-codecs/08-av1-10bit-4k24.mp4) · 1 minute 8 seconds · 10 bits, 4K, 24 a second

**What it is for.** The newest streaming: Netflix, YouTube and Prime Video use it when the TV or box can read it. Usual on TVs and boxes from about 2021 on; on the Apple TV 4K only from the 2026 model ([Apple](https://www.apple.com/apple-tv-4k/specs/)).

**If it fails:** normal on an older TV. The services send you HEVC or VP9 instead, and you lose no quality that you would notice. 💬 When you choose a new box, it is worth having. More: [AV1](../13-video-codecs.md#av1).

<a id="t3-9"></a>

## 3.9 · AV1, 10 bits, 60 a second

**File:** [09-av1-10bit-4k60](../../assets/test-pack/3-codecs/09-av1-10bit-4k60.mp4) · 25 seconds · 10 bits, 4K, 60 a second

**What it is for.** AV1 at its heaviest: sport and games on YouTube. Look at the gray box as in [3.6](#t3-6): it must stay empty.

**If it fails but 3.8 works:** films are safe. A box that decodes AV1 with the processor typically stumbles here.

<a id="t3-10"></a>

## 3.10 · AV1 with HDR10

**File:** [10-av1-hdr10-4k24](../../assets/test-pack/3-codecs/10-av1-hdr10-4k24.mp4) · 1 minute 8 seconds · 10 bits, 4K, 24 a second

**What it is for.** HDR films from the services that use AV1. The block must move in equal steps **and** the HDR logo must appear.

**If the logo is missing** while [0.2](0-start-here.md#t0-2) says *HDR ON*: the player decodes AV1 but forgets its HDR label. Try another player; with the apps of the services it usually works. 💬

<a id="t3-11"></a>

## 3.11 · AV1: film grain

**File:** [11-av1-film-grain-4k24](../../assets/test-pack/3-codecs/11-av1-film-grain-4k24.mp4) · 1 minute · 10 bits, 4K, 24 a second

![Above, FILM GRAIN can be read in letters made of grain. Below, only an even gray](../../assets/test-stills/3-11.webp)

**The question.** Grain is random, so it is expensive to store. AV1 has a trick: the service removes it from the film, sends a recipe, and your player draws a similar one. Does yours?

| What you see in the gray box | What it means, and what to do |
|---|---|
| ***FILM GRAIN*** in moving sand | Right. The recipe is followed |
| **An even gray**, or a pale shadow of the letters | The player skips the recipe: films look smoother than they should. No setting changes this. Another player may do it |
| **The sand is there, but faint** | The TV wipes it away: *Noise reduction* off, as in [0.7](0-start-here.md#t0-7) |

**Why it matters.** Netflix uses this trick for part of its films. Without the grain a film looks clean and a little waxy ([details](../01-image-pipeline.md#remasters-grain-and-ai)).

<details markdown="1">
<summary>For experts: how it is made</summary>

The recipe gives strong grain to one shade of gray, that of the letters, and none to the background, which is less than 1 % of the signal darker. Encoded with libaom. In ffmpeg you can switch the grain off and on to see the difference.

</details>

<a id="t3-12"></a>

## 3.12 · VVC (H.266)

**File:** [12-vvc-4k24](../../assets/test-pack/3-codecs/12-vvc-4k24.mp4) · 1 minute 8 seconds · 10 bits, 4K, 24 a second

**What it is for.** The successor of HEVC. On most TVs and boxes **it will not play, and that is normal**.

**If it plays smoothly:** you have one of the few chips that know it, or a very fast processor. Today there is almost nothing to watch in this format. More: [VVC](../13-video-codecs.md#vvc-h266).

<a id="t3-13"></a>

## 3.13 · Heavy file, 40 Mbps

**File:** [13-heavy-40mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/13-heavy-40mbps.mp4), 98 MB, **not in the ZIP** · 20 seconds

![White blocks on a gray background full of fine noise](../../assets/test-stills/3-13.webp)

**The question.** A video is a stream of data. For a film in 4K, Netflix asks for a line of [15 Mbps](https://help.netflix.com/en/node/306); a 4K disc often needs 50 to 80 and more. 💬 Does your chain keep up?

| What you see | What it means, and what to do |
|---|---|
| **The four blocks move in equal steps** | Streaming is no problem, nor are most films in files. Now try [3.14](#t3-14) |
| **They stop after a few seconds** | The player had some data in store and has used it up: the USB stick or the network is too slow. Copy the file into the memory of the box |
| **They stop and leap from the start** | The chip is too slow for this much data, or decodes with the processor |

**How to test the Wi-Fi.** Play the file over the network for a few minutes, with the player on repeat. If it stops there but not from the internal memory, use the cable or come closer to the router.

<details markdown="1">
<summary>For experts: how it is made</summary>

Fine noise, which can't be compressed, in HEVC 10 bits at a constant rate. One second repeated twenty times: 39.2 Mbps measured here, 83.2 in 3.14. To find the exact limit, [Jellyfin](other-clips.md#other-test-clips) has clips at many more data rates.

</details>

<a id="t3-14"></a>

## 3.14 · Heavy file, 80 Mbps

**File:** [14-heavy-80mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/14-heavy-80mbps.mp4), 208 MB, **not in the ZIP** · 20 seconds

The same as [3.13](#t3-13), with twice the data. **If the blocks move in equal steps,** your chain copes with most 4K discs too. **If only this one fails,** you lose something only with full copies of 4K discs: for everything else 40 Mbps are enough.

**Next:** [folder 4, motion](4-motion.md).
