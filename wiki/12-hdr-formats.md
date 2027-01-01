# HDR formats, one by one

> HDR10, HDR10+, HLG and Dolby Vision: where each one comes from, how it works, what it does better and worse than the others. The page on [HDR](04-hdr.md) explains HDR itself. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

1. **With the apps of the TV, nothing.** App and TV choose the best format that both support.
2. **With a box or your own files,** play the [HDR test files](16-test-files.md#hdr-files). They show which formats really work, not only which logo appears.
3. **Don't choose a TV by its formats.** Brightness, black and local dimming count more. 💬
4. If two versions of a film exist, take the one your TV supports. Between HDR10 and a *dynamic* format on a mid-range TV, take the dynamic one.

## All the formats at a glance

| | HDR10 | HDR10+ | Dolby Vision | HLG |
|---|---|---|---|---|
| Who made it | Industry group, 2015 | Samsung, Panasonic, 20th Century Fox, 2017–2018 | Dolby, 2014 | BBC and NHK, 2015 |
| Curve | PQ, absolute | PQ, absolute | PQ, absolute | HLG, relative |
| Instructions for the TV | One label for the whole film | New ones for each scene | New ones for each scene, plus the colorist's corrections | None needed |
| Bits in the file | 10 | 10 or more | 10; up to 12 with two layers | 10 |
| Cost for the maker | None | Yearly fee, no royalty per device | License from Dolby | None |
| On a TV that lacks it | Every HDR TV has it | Plays as HDR10 | Depends on the [profile](#the-profiles) | An SDR TV shows a usable picture, with limits |
| Where you meet it | Everywhere | Prime Video, Netflix, some discs | Netflix, Apple TV, many discs | Live TV, phones, cameras |
| TVs | All HDR TVs | Not LG, not Sony | Not Samsung | Nearly all HDR TVs |

✅ Sources for each row are in the sections below. For TVs and services see also [HDR10, HDR10+, Dolby Vision](04-hdr.md#hdr10-hdr10-dolby-vision).

![Timeline of video codecs, HDR formats and sound formats from 1990 to 2026](../assets/charts/formats-timeline.svg)

## Static and dynamic metadata

The film was finished on a bright studio monitor. Your TV is usually dimmer, so it must squeeze the brightest parts: this is [tone mapping](04-hdr.md#tone-mapping). **Metadata** are notes that travel with the picture and help the TV to do it.

- **Static:** one note for the whole film, such as "the brightest point is 4,000 nits". A dark scene and a snow field get the same treatment.
- **Dynamic:** a new note for every scene. A dark scene, which needs no squeezing, can stay as it was made.

The gain depends on the TV. ⚠️ The closer your TV gets to the brightness of the film, the less there is to squeeze, and the smaller the difference. A company that makes HDR10+ material says so too ([FF Pictures](https://ff.de/hdr10plus-metadata-test/)).

❓ We found no published blind test that shows the same film on the same TV in HDR10, HDR10+ and Dolby Vision. Side-by-side articles compare different TVs, or different masters, so they can't say how much the format itself is worth.

## HDR10

**In short:** the common ground. Every HDR TV, disc and service has it.

**History.** In August 2015 the American industry association CEA (now CTA) defined what a TV needs to be called "HDR compatible" and named the signal *HDR10 Media Profile* ([Sports Video Group](https://www.sportsvideo.org/2015/08/28/cea-defines-hdr-as-it-applies-to-uhd-sets/)). Ultra HD Blu-ray made it mandatory from 2016.

**How it works.** PQ curve, 10 bits, BT.2020 colors, 4:2:0. Two optional labels describe the film: the studio monitor (SMPTE ST 2086) and the brightest pixel and frame (MaxCLL and MaxFALL).

| Strong points | Weak points |
|---|---|
| Works everywhere | One label for the whole film |
| Free and open | Two TVs can show the same film very differently |
| The base layer of most other formats | The labels can be missing or wrong, and a TV may ignore them |

**Check it:** the two *hdr10-says* files in our [test pack](16-test-files.md#hdr-files) hold the same picture with different labels.

## HDR10+

**In short:** HDR10 with notes for every scene. Free of royalties, but missing on LG and Sony TVs.

**History.** ✅ Announced in April 2017 as an extension of HDR10. Since June 2018 a company owned by its founders, HDR10+ Technologies, runs the license and the tests ([HDR10+ ecosystem paper](https://hdr10plus.org/wp-content/uploads/2025/12/HDR10_Ecosystem_updated_Dec2025.pdf), 2025). Prime Video has used it since December 2017. Netflix added it in March 2025, only in AV1 ([Netflix](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80), [HDR10+ FAQ](https://hdr10plus.org/faq-category/hdr10/)).

**How it works.** ✅ Each scene carries a small summary of its light: the maximum of each color, the average, and how brightness is distributed. It can also carry a *guided curve*, a suggestion for the tone mapping of a screen of a given brightness ([white paper](https://hdr10plus.org/wp-content/uploads/2023/11/HDR10_WhitePaper.pdf), [SMPTE ST 2094-40](https://pub.smpte.org/latest/st2094-40/st2094-40-2020.pdf)). Equipment that does not know these notes skips them and plays HDR10.

| Strong points | Weak points |
|---|---|
| Scene by scene, like Dolby Vision | Fewer films than Dolby Vision, above all on disc 💬 |
| Always falls back to HDR10 | No LG or Sony TV |
| No royalty per device | The notes are usually computed by software, without the colorist's hand 💬 |
| A certification tests the result | |

<details markdown="1">
<summary>For experts: profiles A and B</summary>

- Files are described as **profile A** (scene statistics only) or **profile B** (statistics plus the Bézier curve). The open tool [hdr10plus_tool](https://github.com/quietvoid/hdr10plus_tool) checks this. ❓ The public papers describe both kinds of data but don't use the two letters.
- The curve has a straight part up to a *knee point*, then a Bézier curve with up to 15 anchors in the standard. Our test file uses nine.
- The notes travel as a message inside the video (SEI in HEVC, metadata units in AV1, ITU-T T.35 in both). A program that rewrites the file can lose them without any warning.
- **HDR10+ Advanced** (2026) adds data on room light and motion smoothing: see [the new formats](04-hdr.md#the-new-formats-dolby-vision-2-and-hdr10-advanced).

</details>

## Dolby Vision

**In short:** the most complete system for films, and the most complicated. Missing on Samsung TVs.

**History.** ✅ Dolby presented it at CES in January 2014, with Amazon, Vudu and Microsoft as first partners and prototypes by Sharp and TCL ([High-Def Digest](https://www.highdefdigest.com/news/show/_Dolby_Announces_Dolby_Vision_with_Partners_Sharp_Amazon_VUDU_TCL__Microsoft/13502)). Vizio showed the first TVs for sale in April 2015 ([What Hi-Fi](https://www.whathifi.com/news/first-dolby-vision-tvs-revealed-vizio)). The first 4K disc was *Despicable Me*, in 2017 ([What Hi-Fi](https://www.whathifi.com/news/despicable-me-first-4k-blu-ray-disc-dolby-vision)). So it is older than HDR10, although it looks like its "premium" successor.

**How it works.** Software measures each shot. The colorist then checks the film on a dimmer screen and corrects what doesn't look right; these corrections (*trims*) travel with the film. Your TV uses the measures, the trims and a description of its own panel to adapt the picture.

| Strong points | Weak points |
|---|---|
| Notes for every shot, and a person has checked them | Paid license |
| Dolby tunes the TV together with the maker | Several incompatible [profiles](#the-profiles) |
| Widest choice of films and series | Wrong colors if a player ignores profile 5 |
| Discs and profile 8.1 also work as HDR10 | Some TVs limit what you can change in this mode |

### The profiles

A profile says how the picture is stored. For streaming you never see it. With your own files it decides whether the film plays at all.

| Profile | Where you find it | Without Dolby Vision it looks like |
|---|---|---|
| **5** | Streaming | ❌ Wrong colors: purple and green |
| **7** | 4K discs: a base picture plus an enhancement layer | HDR10 |
| **8.1** | Converted files, some streams | HDR10 |
| **8.4** | iPhone videos | HLG |
| **10** | AV1 streams | Depends on the version |

✅ Source: [Dolby, profiles and levels](https://ott.dolby.com/OnDelKits/Dolby_Vision_Online_Delivery_Kit/v1/Documentation/Specs/Visio_Profiles/help_files/topics/c_dovi_profiles_public.html). On profile 5: [Emby](https://emby.media/learn/articles/video/hdr/formats/dolby-vision/profiles-and-compatibility/Dolby-Vision-Profile-5.html).

<details markdown="1">
<summary>For experts: MEL, FEL, 12 bits and trims</summary>

- **Profile 7 has two kinds of enhancement layer.** ✅ With **MEL** (minimal) the layer holds no picture, only the notes. With **FEL** (full) it holds a correction that is added to the base picture ([Emby](https://emby.media/learn/articles/video/hdr/formats/dolby-vision/metadata-and-layers/Dolby-Vision-MEL-FEL.html)). Many media players drop a FEL, and then you see the base picture with the Dolby Vision notes. 💬 The loss is often small, because base and final picture are close.
- **"12 bits."** ⚠️ Every profile for homes stores 10-bit pictures ([Dolby](https://ott.dolby.com/OnDelKits/Dolby_Vision_Online_Delivery_Kit/v1/Documentation/Specs/Visio_Profiles/help_files/topics/c_dovi_profiles_public.html)). Only the two layers of a FEL disc together can rebuild 12 ([ETSI GS CCM 001](https://www.etsi.org/deliver/etsi_gs/CCM/001_099/001/01.01.01_60/gs_CCM001v010101p.pdf) describes the method). Streaming is 10 bits.
- **Profile 5** does not use the usual brightness and color signals. It stores IPT-PQ-C2 (SMPTE ST 2128), which separates brightness from color more cleanly. That is why a player that ignores it shows wrong colors: neutral grays survive, colors don't.
- **Levels inside the notes:** level 1 holds the minimum, average and maximum of each shot; level 2 the trims for a given screen; level 6 the same static labels as HDR10. Newer masters (*content mapping* 4) use level 8 for the trims.
- **The TV or the player can do the work.** A TV may receive the original signal (*TV-led*) or a picture already adapted by the player (*player-led*). The result should be similar. 💬

</details>

## HLG

**In short:** made for live TV. Nothing to set, nothing to read.

**History.** ✅ The BBC and the Japanese broadcaster NHK invented it because live programs can't carry notes written after the fact, and because the same signal had to work on normal TVs too ([BBC R&D](https://www.bbc.co.uk/rd/projects/high-dynamic-range)). It became the Japanese standard ARIB STD-B67 in July 2015, and part of [ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100) in 2016.

**How it works.** The lower half of the signal follows a curve close to normal video; the upper half is logarithmic and holds the highlights. It is relative: 100 % is the brightest your TV can do, and the TV adapts the picture to its own peak by changing the gamma.

| Strong points | Weak points |
|---|---|
| One signal for HDR and SDR TVs | Less precise than PQ for films made in a dark room |
| No metadata that can get lost | The SDR version is a compromise |
| Adapts to the TV and, if the maker wants, to the room | Almost no films |

<details markdown="1">
<summary>For experts: the system gamma, and the limits on SDR TVs</summary>

- ✅ The reference gamma is 1.2 for a 1,000-nit screen and changes with the peak: 1.2 + 0.42 × log10(peak / 1,000) ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100)). On an 800-nit TV that is 1.16. NHK and the BBC had found 1.29 and 1.18 in separate tests at different peaks ([ITU-R BT.2390](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2390-9-2021-PDF-E.pdf)).
- ⚠️ "HLG works on every SDR TV" is too broad. BT.2390 promises it only for SDR sets that understand BT.2020 colors, and warns of changes in hue. On an older HD TV the colors look pale.
- In HLG a sheet of white paper sits at 75 % of the signal ([ITU-R BT.2408](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2408-7-2023-PDF-E.pdf)). On a 1,000-nit screen that is 203 nits, the same as in PQ.

</details>

## Which one is better

| If you… | Best choice | Why |
|---|---|---|
| watch films on an LG, Sony, TCL, Hisense, Philips or Panasonic TV | Dolby Vision | More titles, checked by the colorist |
| have a Samsung TV | HDR10+, otherwise HDR10 | Samsung has no Dolby Vision |
| have a very bright TV | Any of them | Little or nothing has to be squeezed |
| have a mid-range TV, 300 to 600 nits | A dynamic format | More has to be squeezed, so the notes matter more |
| watch sport or live TV | HLG | It is what broadcasters send |

💬 The order of importance stays the same: first the film's master, then the TV, then the picture mode, and only then the format.

## Common mistakes

- ❌ "HDR10 has 10 nits / HDR10+ goes up to 4,000 and HDR10 only to 1,000." The 10 is for the bits. All three PQ formats can describe up to 10,000 nits.
- ⚠️ "Dolby Vision shows more colors." All use the same color container, and films are made in P3. Differences come from the master and from the TV.
- ❌ "HDMI 2.1 is needed for HDR10+ or Dolby Vision." Both arrived on TVs and discs with HDMI 2.0.
- ⚠️ "The badge proves it works." It proves that the TV recognized the label. The [hidden words](16-test-files.md#words-that-give-the-answer) in our test files appear only if the format is really decoded.
