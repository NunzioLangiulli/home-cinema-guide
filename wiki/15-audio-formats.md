# Audio formats, one by one

> Dolby Digital, Dolby Digital Plus, TrueHD, Atmos, DTS, DTS-HD, DTS:X and the others: history, method, strong and weak points, and how to know whether they arrive intact. The page on [audio](06-audio.md) covers speakers, settings and dialogue. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

1. **TV speakers or stereo:** nothing. The TV decodes what it can and plays two channels.
2. **Soundbar or receiver:** set the TV or box to *passthrough*, *bitstream* or *auto*, then play the [sound files](16-test-files.md#sound-files). The display of the soundbar should name the format.
3. **A film has no sound?** The format is probably DTS or TrueHD, and something in the chain doesn't accept it. Choose another audio track, or let the player decode to PCM.
4. **Don't choose a film by its audio logo.** Mix, room and speakers count more. 💬

## Decode or pass on

Coded sound must be decoded once, somewhere. There are two ways:

![Two paths for the sound. Decoding: the box or TV decodes and sends PCM, and the soundbar shows PCM. Passthrough: the box sends the original, and the soundbar decodes it and shows its name](../assets/charts/sound-paths.svg)

| | Decode in the player | Passthrough (bitstream) |
|---|---|---|
| Who decodes | TV or box | Soundbar or receiver |
| What the soundbar shows | PCM, or *Multichannel* | The name of the format |
| Atmos and DTS:X positions | Usually lost | Kept |
| Menu sounds and other apps | Can be mixed in | Silent during the film |
| Works with | Any amplifier | Only if the amplifier knows the format |

✅ **For normal channels the quality is the same.** TrueHD, DTS-HD Master Audio and FLAC are lossless, so decoding gives the same numbers wherever it is done. The advantage of passthrough is Atmos and DTS:X.

⚠️ **Third possibility: conversion.** Some TVs and boxes decode the sound and code it again as Dolby Digital. You hear 5.1, the soundbar shows *Dolby Digital*, and a little quality and the Atmos data are gone. In Kodi this is called *Dolby Digital transcoding* ([Kodi](https://kodi.wiki/view/Settings/System/Audio)).

## All the formats at a glance

| Format | Year | Loss | Channels | Highest rate | Over ARC | Over eARC |
|---|---|---|---|---|---|---|
| **PCM** | 1982 (CD) | None: not compressed | Up to 7.1 | 36.9 Mbps | Only 2.0 | Yes |
| **Dolby Digital** | 1992 | Lossy | 5.1 | 640 kbps | Yes | Yes |
| **DTS** | 1993 | Lossy | 5.1 | 1.5 Mbps | If the TV allows it | If the TV allows it |
| **Dolby Digital Plus** | 2004 | Lossy | 7.1, Atmos | 6.1 Mbps on paper | Yes, most TVs | Yes |
| **Dolby TrueHD** | 2006 | None | 7.1, Atmos | 18 Mbps | No | Yes |
| **DTS-HD Master Audio** | 2006 | None | 7.1, DTS:X | 24.5 Mbps | No | If the TV allows it |
| **AAC** | 1997 | Lossy | 5.1 and more | Varies | Decoded to PCM | Decoded to PCM |
| **FLAC** | 2001 | None | Up to 8 | Varies | Decoded to PCM | Decoded to PCM |
| **Dolby AC-4** | 2014 | Lossy | Atmos | Varies | Rarely | Rarely |

Years are those of the first public use or standard; sources in the sections below. **Atmos** (2012) and **DTS:X** (2015) are not in the list because they travel inside other formats.

## Dolby Digital (AC-3)

**History.** ✅ Made for cinema film, where the data sit between the perforations; the first film was *Batman Returns* in 1992 ([Dolby](https://professional.dolby.com/siteassets/cinema/cie-innovation-tech/cie-innovation-tech-dolby.pdf)). The American TV standard A/52 was approved in November 1994 ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000209.shtml)). Then came the DVD. Its last patent expired in March 2017 ([Gigazine](https://gigazine.net/gsc_news/en/20170321-ac-3-patent-expired)), so anyone can now write an encoder.

**Method.** It splits the sound into frequency bands and removes what louder sounds nearby cover.

| Strong points | Weak points |
|---|---|
| Works everywhere, optical cable included | At most 5.1 |
| ✅ At 448 kbps the EBU's listeners rated it "excellent" ([EBU Tech 3324](https://tech.ebu.ch/docs/tech/tech3324.pdf)) | Less efficient than newer formats |
| Carries the level of the dialogue, used by night mode | No Atmos |

## Dolby Digital Plus (E-AC-3)

**History.** Presented by Dolby in October 2004 as an extension of Dolby Digital ([AES paper](https://professional.dolby.com/globalassets/dolby-digital-plus/aes-convention-paper-intro-to-dolby-digital-plus.pdf)) and added to the same standard. It was mandatory on HD DVD and optional on Blu-ray ([Audioholics](https://www.audioholics.com/news/trade-show-coverage/2006-cedia-expo/dolby-digital-plus-overview)), then became the sound of streaming. ✅ Its last known patent expired on 30 January 2026, according to [Phoronix](https://www.phoronix.com/news/Dolby-Digital-Plus-E-AC3-2026), which adds that it is not a law firm.

**Method.** Better tools for low data rates, more channels, and room for extra data. That is where streaming Atmos lives: a 5.1 track plus the instructions to rebuild the objects ([JOC](06-audio.md#channels-and-objects)).

| Strong points | Weak points |
|---|---|
| Atmos in less than 800 kbps | Lossy |
| Passes over normal ARC | Not over the optical cable |
| A device without Atmos plays the 5.1 part | Older soundbars know only Dolby Digital |
| Easy to convert to Dolby Digital | |

## Dolby TrueHD

**History.** Based on MLP, the lossless method that Meridian had made for DVD-Audio ([Sound & Vision](https://www.soundandvision.com/content/surround-revisited)). It arrived with HD DVD and Blu-ray in 2006. On Blu-ray players it is optional, which is why every disc with TrueHD also carries a Dolby Digital track ([High-Def Digest](https://www.highdefdigest.com/news/show/High-Def_FAQ_Blu-ray_and_HD_DVD_Audio_Explained/1064)).

**Method.** It predicts each sample from the previous ones and stores only the error. What comes out is identical to the studio's version, in about half the space of PCM ([Dolby](https://professional.dolby.com/tv/dolby-truehd/)).

| Strong points | Weak points |
|---|---|
| Identical to the master | Needs eARC or a direct HDMI connection |
| Carries Atmos with more elements than streaming | Many TVs don't play it from files |
| Up to 7.1 at 96 kHz, 5.1 at 192 kHz | No lossy core: a receiver without TrueHD gets nothing |

## Dolby Atmos

**History.** In cinemas since 2012 with *Brave*. ✅ At home since 2014: the first disc was *Transformers: Age of Extinction*, out on 30 September ([High-Def Digest](https://www.highdefdigest.com/news/show/first-dolby-atmos-bluray-announced/17688)).

**Method.** Sounds have a position instead of a channel. Your receiver or soundbar works out which speakers to use ([channels and objects](06-audio.md#channels-and-objects)).

| How it travels | Where | Loss |
|---|---|---|
| Inside TrueHD | Blu-ray | None |
| Inside Dolby Digital Plus | Streaming | Lossy |
| Inside AC-4 | Some broadcasts and phones | Lossy |
| As PCM plus positions (*Dolby MAT*) | Apple TV 4K, consoles, some players | Depends on the source |

| Strong points | Weak points |
|---|---|
| Adapts to 2 or 20 speakers | Needs height speakers to make a real difference |
| By far the most common immersive format | On simple soundbars it is mostly a logo 💬 |
| Falls back to normal surround | Passing it on needs every device in the chain to agree |

## DTS

**History.** ✅ Born for the cinema with *Jurassic Park*, on 11 June 1993 ([Xperi](https://xperi.com/blog/dts-celebrates-30-years-of-audio-innovation/), the current owner). The sound was on separate discs, kept in step by a code on the film. The version for the home, *Coherent Acoustics*, is a different codec, introduced in 1996 ([DTS white paper](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)).

| Strong points | Weak points |
|---|---|
| High data rate: 1.5 Mbps | ✅ Needs about three times the data of Dolby Digital for the same rating ([EBU](https://tech.ebu.ch/docs/tech/tech3324.pdf)) |
| On nearly all older surround receivers | Missing on all recent Samsung TVs and on many LG ones ([details](06-audio.md#hdmi-arc-earc-or-optical)) |
| Passes over the optical cable | Rare in streaming |

⚠️ "DTS sounds better because it has a higher data rate" compares two different methods. On DVD, DTS often had only 768 kbps anyway ([white paper](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)).

## DTS-HD High Resolution and Master Audio

**History.** Made in the mid-2000s for HD DVD and Blu-ray. Master Audio became the most common lossless format on Blu-ray. 💬

**Method.** ✅ A normal DTS track, the *core*, plus an extension ([DTS white paper](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)):

| Version | The extension holds | Highest rate on Blu-ray | Loss |
|---|---|---|---|
| **High Resolution (HRA)** | More detail and channels | 6 Mbps | Lossy |
| **Master Audio (MA)** | The exact difference from the original | 24.5 Mbps | None |

| Strong points | Weak points |
|---|---|
| Old receivers play the core, so there is always sound | Larger than TrueHD, because of the core 💬 |
| Up to 7.1, 192 kHz | Many TVs and boxes pass on only the core |
| | TVs without DTS refuse it completely |

**Watch the display.** If it says *DTS* and not *DTS-HD MA*, you are hearing the core: 1.5 Mbps, lossy. Our [sound files](16-test-files.md#sound-files) include one in DTS-HD MA.

## DTS:X

**History.** ✅ DTS presented it on 9 April 2015 as its answer to Atmos ([DTS](https://dts.com/insights/welcome-to-dtsx-open-immersive-and-flexible-object-based-audio-coming-to-cinema-and-home/)). Disney+ has used it since May 2024 for its IMAX Enhanced films, on compatible devices ([ecoustics](https://www.ecoustics.com/news/dtsx-imax-enhanced-disney-plus)).

**Method.** On disc it is a further extension inside DTS-HD Master Audio. An older receiver plays the normal Master Audio.

| Strong points | Weak points |
|---|---|
| No fixed speaker layout | Far fewer films than Atmos |
| Three layers of compatibility: DTS, DTS-HD MA, DTS:X | TVs without DTS can't pass it on |
| Can let you raise the dialogue alone, if the film allows it | The streaming version is different and needs newer devices |

## PCM, AAC, FLAC, AC-4 and the rest

| Format | In short | Strong point | Weak point |
|---|---|---|---|
| **PCM** | The sound as plain numbers | Nothing to decode, nothing lost | Large; multichannel needs eARC or HDMI |
| **AAC** | The sound of web video, phones and many TV channels | Good at low rates | Almost never passed on: the player decodes it |
| **FLAC** | Free lossless format, an Internet standard since 2024 ([RFC 9639](https://www.rfc-editor.org/rfc/rfc9639.html)) | Identical to the original, no license | For music; receivers don't accept it over HDMI |
| **AC-4** | Dolby's successor to Dolby Digital Plus; used in American ATSC 3.0 broadcasts | Up to half the data, says [Dolby](https://professional.dolby.com/technologies/ac-4/) | Few devices; no role in films yet |
| **MPEG-H Audio** | Rival of AC-4, from Fraunhofer | Lets you change the level of the voices | Few countries |
| **Opus** | The sound of YouTube | Excellent at low rates, free | Always decoded by the player |
| **Eclipsa Audio** | Open rival of Atmos by Google and Samsung | Free | [Very little content](06-audio.md#the-formats) |

## Which one is better

| Comparison | What we can say |
|---|---|
| **TrueHD or DTS-HD MA** | ✅ The same. Both are lossless. Any difference comes from the mix or the level |
| **Lossless or Dolby Digital Plus** | ❓ No published blind test that we found. At high rates the difference is small, if you can hear it at all ([details](06-audio.md#streaming-or-disc)) |
| **Dolby Digital or DTS** | ✅ Dolby Digital at 448 kbps and DTS at 1.5 Mbps were rated about the same |
| **Atmos or DTS:X** | 💬 Too few films have both to judge. Atmos wins by number of titles |
| **Atmos from disc or from streaming** | Same mix in most cases; the disc is lossless and can use more elements |

Order of importance: the mix, the speakers and where they are, the room, the settings, and only then the format. 💬

## When the format does not arrive

| What you see | Likely cause | Try |
|---|---|---|
| No sound at all | The TV or soundbar doesn't know the format | Another audio track; decode to PCM |
| *PCM* instead of the format | The player decodes | Turn passthrough on; on a TV, set *Digital sound output* to *Pass through* or *Auto* |
| *Dolby Digital* instead of *Atmos* | Conversion, or ARC in compatibility mode | Turn eARC on in the TV **and** the soundbar; choose *Dolby Digital Plus* |
| *DTS* instead of *DTS-HD MA* | Only the core is passed on | A player that supports DTS-HD; HDMI straight to the receiver |
| *TrueHD* without *Atmos* | The receiver has no Atmos, or only 5 speakers are declared | Check the speaker layout |
| Sound drops out | Cable, or the box restarts the audio | *High speed* cable; switch off frame-rate matching to test |

**In Kodi** the switches are in *Settings › System › Audio › Allow passthrough*, one for each format. ✅ They stay without effect if *Sync playback to display* is on ([Kodi](https://kodi.wiki/view/Settings/System/Audio)). FLAC and AAC are never passed on.

**Which boxes pass everything?** ✅ NVIDIA lists TrueHD, DTS-HD and DTS:X passthrough for its [Shield TV Pro](https://www.nvidia.com/en-us/shield/shield-tv-pro/). On other Android boxes it depends on the maker and the firmware. ❓ Reports in forums contradict each other, so test yours.

<details markdown="1">
<summary>For experts: what travels on the cable</summary>

- Coded sound is packed into the same frames as PCM (the IEC 61937 standard). The receiver finds a header and decodes. If it doesn't understand it, you get silence, or noise at full volume with old equipment: **keep the volume low when you try a new format**.
- **Optical and ARC** have room for two channels of PCM. Dolby Digital, DTS and, over ARC, Dolby Digital Plus fit in. TrueHD and DTS-HD MA need the *high bit rate* mode, which only HDMI from version 1.3 on and eARC have. ✅ That mode starts above 6.1 Mbps ([FFmpeg developers](https://lists.ffmpeg.org/pipermail/ffmpeg-devel/2010-December/084195.html)).
- **Dolby MAT** is the wrapper that carries TrueHD on HDMI; its newer version also carries PCM with Atmos positions. This is how an Apple TV or a console sends Atmos after decoding, and mixes its own sounds into it.
- **Android** offers apps two ways: pass the sound on ready-packed (Kodi does the packing) or hand it over raw and let the system pack it. Some boxes accept only one of the two, which explains the two options in Kodi and the contradictory reports.
- **Dialnorm.** Dolby tracks are often played a few dB lower than DTS ones because the decoder follows the [level of the dialogue](06-audio.md#loudness-why-the-volume-jumps). Match the levels before you compare.
- **Cost of lossless.** TrueHD and DTS-HD MA have a variable rate. The maximum is rarely reached; 2 to 6 Mbps is typical for films. 💬

</details>
