# 6 · Sound tests

> Keep this page open while you play the folder `6-sound`. It tells you which sound formats reach your soundbar or receiver, whether every speaker plays, and whether picture and sound go together. The labels are explained in the [README](../../README.md#reliability-labels).

## What to do

1. ⚠️ **Start with the volume low.** A soundbar or receiver that doesn't recognize a format can play it as loud noise.
2. Only the speakers of the TV? Play 6.1 and 6.11, and skip the rest.
3. With a soundbar or receiver, keep **its display in view**: the name of the format appears there, not on the TV. On some soundbars you find it in the app.
4. Play [0.10a](0-start-here.md#t0-10a) first: it is the format of streaming.

| Test | The question |
|---|---|
| [6.1](#t6-1) | Are left and right in their places? |
| [6.2](#t6-2) · [6.3](#t6-3) | Does uncompressed surround arrive? |
| [6.4](#t6-4) · [6.5](#t6-5) | Does the player decode the sound of the web and of music? |
| [6.6](#t6-6) | Does the format of DVDs and TV channels arrive? |
| [6.7](#t6-7) | Does the lossless sound of Blu-rays arrive? |
| [6.8](#t6-8) · [6.9](#t6-9) | Does DTS arrive, and its lossless version? |
| [6.10](#t6-10) | Is the bass even? |
| [6.11](#t6-11) · [6.12](#t6-12) | Do lips and voices go together? |

## How to read the sound videos

![The plan of a room, with a sofa in the middle and eight speakers around it, one of them yellow](../../assets/test-stills/6-3.webp)

A soft noise comes from one speaker at a time. The screen shows which one: the yellow one. The round repeats, because the start can get lost while the soundbar changes format.

| What the display shows, and what you hear | What it means, and what to do |
|---|---|
| **The name of the format**, every speaker plays | The sound arrives untouched (*passthrough*) |
| **PCM**, every speaker plays | TV or box decodes, and the quality is the same. You lose only the heights of Atmos and DTS:X |
| **PCM, only left and right** | The sound was reduced to stereo. **On the box:** surround sound on *Automatic*. **On the TV:** digital output on *Pass through* or *Auto*, [eARC](../06-audio.md#hdmi-arc-earc-or-optical) on |
| ***Dolby Digital*** with every file | TV or box converts everything. Fine for 5.1; for more, change the output to *Pass through* |
| **Silence** | Something in the chain doesn't know the format. Let the box or the TV decode: set its sound output to *PCM*. Over plain ARC or an optical cable that gives stereo only: for 5.1 use eARC, the box straight into the soundbar, or a player that [converts to Dolby Digital](../15-audio-formats.md#decode-or-pass-on) |
| **The wrong speaker** | Two cables are swapped, or the layout in the menu is wrong |

**Decode or pass on?** Both are right. What changes and when it matters: [Decode or pass on](../15-audio-formats.md#decode-or-pass-on). If a format doesn't arrive: [what to try](../15-audio-formats.md#if-the-format-does-not-arrive).

For Atmos and DTS:X there are clips by their makers: [Atmos and other clips](other-clips.md).

<details markdown="1">
<summary>For experts: how they are made</summary>

Pink noise from 500 to 2,000 Hz at −20 dBFS; 35 to 80 Hz for the subwoofer channel; 48 kHz. 2.5 seconds of sound and half a second of silence for each speaker. Every format holds the same signal, so after decoding they must sound alike. We compared the channels of each file on a computer.

</details>

<a id="t6-1"></a>

## 6.1 · PCM stereo

**File:** [01-pcm-2.0](../../assets/test-pack/6-sound/01-pcm-2.0.mkv) · 30 seconds · display: PCM

**The question.** Two channels without compression: the simplest sound there is. Left and right play in turn.

- **The sides are swapped:** swap the two speaker cables. With the speakers of the TV it doesn't happen.
- **Both sides play together:** the sound is mono somewhere. Look in the accessibility menu of the TV or box for *Mono audio*.
- **No sound here means no sound anywhere:** check the sound output of the TV before you try the other files.

<a id="t6-2"></a>

## 6.2 · PCM 5.1

**File:** [02-pcm-5.1](../../assets/test-pack/6-sound/02-pcm-5.1.mkv) · 36 seconds · display: PCM, *Multi* or *Multichannel*

**The question.** Six channels without compression: it is how a box sends the sound when it decodes by itself.

- **Every speaker plays:** box and soundbar can talk in PCM, so you can let the box decode everything.
- **Only left and right:** normal with plain ARC or an optical cable, which have room for two channels only. With eARC, or with the box plugged straight into the soundbar: **on the box** set surround sound to *Automatic*.

<a id="t6-3"></a>

## 6.3 · PCM 7.1

**File:** [03-pcm-7.1](../../assets/test-pack/6-sound/03-pcm-7.1.mkv) · 30 seconds · display: PCM, *Multi* or *Multichannel*

**The question.** The same with eight channels: two more speakers behind you.

- **You have a 5.1 system:** the sound of the rear speakers comes from the side ones. Right.
- **Back and sides are swapped:** check the connections of the receiver. The sides go beside you, the backs behind ([angles](../17-speaker-layouts.md#angles-and-positions)).

<a id="t6-4"></a>

## 6.4 · AAC 5.1

**File:** [04-aac-5.1](../../assets/test-pack/6-sound/04-aac-5.1.mp4) · 36 seconds · display: PCM

**The question.** AAC is the sound of web video and of phones. The player always decodes it: **PCM on the display is right**, and *Dolby Digital* too, if the TV or box converts.

- **Only left and right:** the box reduces it to stereo, or the link has room for two channels only, as in [6.2](#t6-2).

<a id="t6-5"></a>

## 6.5 · FLAC 5.1

**File:** [05-flac-5.1](../../assets/test-pack/6-sound/05-flac-5.1.mkv) · 36 seconds · display: PCM

**The question.** FLAC is the lossless format of music, and of some concerts and films in files. Here too **PCM is right**: receivers don't take it over HDMI.

- **No sound:** the player doesn't know it. Kodi and VLC do.

<a id="t6-6"></a>

## 6.6 · Dolby Digital 5.1

**File:** [06-dolby-digital-5.1](../../assets/test-pack/6-sound/06-dolby-digital-5.1.mp4) · 36 seconds · display: *Dolby Digital*, *DD* or *Dolby D*

**The question.** The format of DVDs and of many TV channels. It passes through everything, the optical cable included: **this one must arrive**.

- **It says PCM:** **on the TV or box** set the sound output to *Pass through* or *Auto*.
- **This works but 0.10a doesn't:** the connection is probably an optical cable, which has no room for Dolby Digital Plus. Use the HDMI port marked ARC.

More: [Dolby Digital](../15-audio-formats.md#dolby-digital-ac-3).

<a id="t6-7"></a>

## 6.7 · Dolby TrueHD 5.1

**File:** [07-dolby-truehd-5.1](../../assets/test-pack/6-sound/07-dolby-truehd-5.1.mkv) · 36 seconds · display: *Dolby TrueHD*

**The question.** The lossless sound of many Blu-rays, and the carrier of Atmos on disc.

- **PCM, and every speaker plays:** the box decodes. Same quality; only the heights of Atmos would be lost.
- **Silence, or stereo:** normal through most TVs, and always with plain ARC, which has no room for it. It takes eARC, or the box plugged straight into the receiver.
- **Streaming services don't use it:** if you watch only those, it doesn't matter.

⚠️ The program that made this file marks its TrueHD as *experimental*. On a computer it comes back bit for bit. If your receiver refuses it, try a [clip from a disc](other-clips.md#other-test-clips) before you blame the receiver. More: [Dolby TrueHD](../15-audio-formats.md#dolby-truehd).

<a id="t6-8"></a>

## 6.8 · DTS 5.1

**File:** [08-dts-5.1](../../assets/test-pack/6-sound/08-dts-5.1.mkv) · 36 seconds · display: *DTS*

**The question.** The rival of Dolby Digital, common on discs and in files.

- **Silence on a Samsung or LG TV:** often normal. Samsung has left DTS out since 2018, LG in its TVs from 2020 to 2022 and again from 2025 ([details](../06-audio.md#hdmi-arc-earc-or-optical)). Remedy: the box plugged straight into the soundbar, or a player that decodes it to PCM, such as Kodi. Over plain ARC, PCM is stereo only: there let Kodi convert to Dolby Digital ([how](../15-audio-formats.md#decode-or-pass-on)).
- **PCM:** the box decodes. Fine.

⚠️ This file too comes from an *experimental* encoder. More: [DTS](../15-audio-formats.md#dts).

<a id="t6-9"></a>

## 6.9 · DTS-HD Master Audio 5.1

**File:** [09-dts-hd-ma-5.1](../../assets/test-pack/6-sound/09-dts-hd-ma-5.1.mkv) · 36 seconds · display: *DTS-HD MA* or *DTS-HD Master*

**The question.** The lossless DTS of Blu-rays. It is made of two parts: a normal DTS track, and beside it what is missing to be exact.

- **The display says only *DTS*:** the lossless part was lost on the way. You still hear a good sound. Look for a box or disc player that passes on DTS-HD, and connect it straight to the receiver.
- **PCM:** the box decodes. If it is Kodi, the sound is the exact one.
- **Silence:** as in [6.8](#t6-8).

<details markdown="1">
<summary>For experts: how it is made</summary>

Core by ffmpeg at 1,509 kbps, lossless part by [dcaxll](https://github.com/tinof/NuvioTV-Fork). Decoded with ffmpeg, all 1,728,000 samples of the six channels are identical to the original. ffmpeg's DTS encoder weakens the subwoofer channel, so there we made it 6.5 dB louder in the normal DTS track.

</details>

<a id="t6-10"></a>

## 6.10 · Bass, from 200 to 25 Hz

**File:** [10-bass-steps](../../assets/test-pack/6-sound/10-bass-steps.mp4) · 1 minute 40 seconds · tests speakers, subwoofer and room

![Ten bars, each shorter than the one before; the first is yellow, and below it says 200 Hz](../../assets/test-stills/6-10.webp)

**The question.** Ten noises, deeper and deeper, all equally strong in the file. How evenly does your room play them?

| What you hear | What it means, and what to do |
|---|---|
| **About even, then they fade** at the end | Right. Your speakers stop there: a TV at about 100 to 200 Hz, a small subwoofer at 40 to 50, a large one below 30 💬 |
| **One is missing in the middle** | The room cancels it where you sit: move the subwoofer, or the sofa by half a meter |
| **One booms** | The room makes it stronger: take the subwoofer out of the corner, or lower its level |
| **A hole at 80 to 100 Hz** | Subwoofer and speakers don't meet: change the [crossover](../17-speaker-layouts.md#subwoofer), or turn the phase switch of the subwoofer |

**Walk around the room** while it plays: the differences from one spot to the next are surprising. That is why the place of the subwoofer counts more than its price. 💬 Better still, let the soundbar or receiver measure the room with its [microphone](../17-speaker-layouts.md#microphone-calibration).

⚠️ Don't raise the volume to hear the last steps: small speakers can be damaged. And your ear hears deep sounds less: part of the fading is yours.

<details markdown="1">
<summary>For experts: how it is made</summary>

Bands of pink noise one third of an octave wide, centered on 200, 160, 125, 100, 80, 63, 50, 40, 31.5 and 25 Hz, all within 2 dB of −20 dBFS, left and right together. AAC stereo, so that it plays everywhere: the subwoofer plays only if the system sends it the bass of the other channels.

</details>

<a id="t6-11"></a>

## 6.11 · Lip sync, PCM

**File:** [11-lip-sync-pcm](../../assets/test-pack/6-sound/11-lip-sync-pcm.mkv) · 1 minute · tests picture and sound together

![A scale in milliseconds from minus 400 to 400, with a moving line at zero and a white flash](../../assets/test-stills/6-11.webp)

**The question.** A line crosses the scale. At 0 there is a flash, and a click sounds. Do they come together?

| Where the line is when you hear the click | What it means, and what to do |
|---|---|
| **At 0**, or within 50 | Right: you won't notice it in a film |
| **To the right of 0** | The sound is late by that many milliseconds. **On the TV or soundbar:** lower *Audio delay*. Already at 0? Turn off the sound effects, or try another sound output |
| **To the left of 0** | The sound is early: the picture needs time for processing. Raise *Audio delay* by that number |

**How to read it.** Your eye and ear need a few rounds. Look at the scale, not at the line, and change the delay by 20 at a time.

**Why it matters.** A delay bothers more when the sound comes early, because in nature it never does. In the film mode the TV processes the picture less than in others: measure with the mode you use.

<details markdown="1">
<summary>For experts: how it is made</summary>

60 pictures a second, a beat of two seconds. The line moves 33 milliseconds every two pictures. A click of 30 milliseconds at 1 kHz begins exactly with the picture of the flash. ITU-R BT.1359 puts the limit at which viewers notice at about 45 milliseconds for early sound and 125 for late sound.

</details>

<a id="t6-12"></a>

## 6.12 · Lip sync, Dolby Digital

**File:** [12-lip-sync-dolby-digital](../../assets/test-pack/6-sound/12-lip-sync-dolby-digital.mp4) · 1 minute · tests picture and sound together

The same as [6.11](#t6-11), with coded sound: decoding takes time, so the delay can be different. The click comes from the center speaker, like the voices of a film.

- **The same number in both:** set the delay once and forget it.
- **Two different numbers:** set it for this one, because films and series have coded sound.

**Next:** [Atmos and other clips](other-clips.md), or write down [your results](../16-test-files.md#your-results).
