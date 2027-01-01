# HDR

> What HDR changes, why it can look dark, and what the format names mean. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

1. Use **Filmmaker Mode** or **Cinema**. The TV keeps separate settings for HDR, so set them while an HDR film is playing. A badge (*HDR*, *HDR10+* or *Dolby Vision*) appears for a moment when it starts.
2. Leave **panel brightness and contrast at the HDR defaults**, usually the maximum. In HDR the film itself says how bright each point should be.
3. If the film looks too dark, dim the room first. Then try the [tone mapping](../settings/settings-explained.md#hdr-tone-mapping) setting: *On*, *Active* or *Dynamic* is brighter, and less faithful to the film.
4. No badge at all? The cause is usually the [plan, the port or the player](../settings/players.md#why-does-my-film-play-in-sdr-hd-or-stereo).
5. Do not choose a TV by the HDR logo on the box. Look at [measurements](#the-hdr-label-on-the-box).

💬 A good normal picture (SDR) beats poor HDR. On a TV that can't get very bright and has no [local dimming](../settings/settings-explained.md#local-dimming), HDR adds little.

## What HDR adds

HDR means *high dynamic range*: a larger distance between the darkest and the brightest point. Normal video is called SDR. Brightness is measured in **nits**; a white page on a TV in the evening is about 100.

- **Brighter highlights:** reflections, lamps, the sun.
- **More colors:** films can use the wider [P3 range](03-color.md#gamut-which-colors).
- **Finer steps:** 10 bits per color instead of 8, so skies show less [banding](01-image-pipeline.md#banding-is-not-a-gamut-problem).

**HDR is not "everything brighter".** ✅ In a study of early HDR films, faces indoors averaged 17 nits in the HDR version and 15 in the SDR one ([ITU-R BT.2408](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2408-7-2023-PDF-E.pdf), annex 1). The extra light goes to the highlights. The ITU suggests about **203 nits** for a white sheet of paper; everything above is for things that shine.

## The curves

Normal video is **relative**: 100 % means "the brightest white you have". HDR for films uses a curve called **PQ**, which is **absolute**: each value means a fixed number of nits, up to 10,000.

![Chart of the PQ curve. 100 nits is at 51 percent of the signal, 203 nits at 58 percent, 1,000 nits at 75 percent, 4,000 nits at 90 percent](../assets/charts/pq-curve.svg)

✅ Half of the signal describes the first 100 nits, because that is where the eye sees small differences ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100); the percentages are our calculation).

| Curve | Type | Used for |
|---|---|---|
| Gamma 2.4 ([BT.1886](03-color.md#gamma-why-black-matters-more-than-white)) | Relative | Normal video (SDR) |
| **PQ** (SMPTE ST 2084, BT.2100) | Absolute, up to 10,000 nits | HDR10, HDR10+, Dolby Vision |
| **HLG** (BT.2100) | Relative; also readable by SDR screens | Live TV, some phone videos |

An absolute curve has a weak point: it cannot know your room or your TV. A film made for a dark room looks dark in a bright one, and a value your TV cannot reach has to be changed. That is the job of tone mapping.

<details markdown="1">
<summary>For experts: how bright real material is</summary>

- 🎬 Netflix asks for mastering monitors of at least 1000 nits. Many titles are made at 1000 nits, others at 4000 ([video 31:32](https://youtu.be/6hAVA6_Sczs?t=1892)).
- 💬 A colorist says "nobody uses all 1000 nits" as an average level. The ITU study above points the same way.
- ⚠️ That study looked at early HDR films. Its authors expected levels to rise later.
- ✅ TVs above 10,000 nits exist since 2026: HDTVTest measured about 10,900 nits on the TCL X11L (reported by [Notebookcheck](https://www.notebookcheck.net/TCL-X11L-SQD-peaks-at-almost-11-000-nits-surpassing-HDR10-standards.1296017.0.html), [TechRadar](https://www.techradar.com/televisions/tcl-launches-next-gen-sqd-mini-led-tv-at-ces-the-best-tv-in-the-market-for-2026)). ⚠️ That is a peak, not the film mode: FlatpanelsHD puts the same TV at around 4,500 nits without the brightness boost, which is off in Filmmaker Mode, and saw 10,000 only "in ultra-short sequences" ([review](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1781866966)). Very little content uses such peaks.
- 🎬 A real scene, such as a sunset with rocks in shadow, can span 16 to 20 stops (doublings of light), far more than SDR shows ([video 04:54](https://youtu.be/6hAVA6_Sczs?t=294)).
- ⚠️ Figures such as "the eye sees 24 stops, 14 at a glance" or "SDR has six stops" ([video 07:03](https://youtu.be/6hAVA6_Sczs?t=423)) depend on how you measure. From 0.1 to 100 nits there are about 10 stops.

</details>

## Tone mapping

The film has a highlight at 4000 nits and your TV reaches 800. Something must give:

![Chart of three tone mapping methods for a 4,000 nit film on an 800 nit TV: clipping, scaling everything, and rolling off the highlights. A face at 100 nits stays at 100, except with scaling, where it falls to 20. A lamp at 800 nits becomes 800, 160 or about 630](../assets/charts/tone-mapping.svg)

| Method | A face at 100 nits becomes | A lamp at 800 nits becomes | Result |
|---|---|---|---|
| **Clip** | 100 | 800 | Exact up to the limit; brighter details turn into flat white |
| **Scale everything** | 20 | 160 | All the detail, but a very dark film |
| **Roll off** | 100 | about 630 | Exact at first, then highlights are compressed |

✅ Our calculation; the roll-off is the one described in [ITU-R BT.2408](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2408-7-2023-PDF-E.pdf), annex 5. Real TVs use their own versions of the third method, and there is **no required standard**. This is why the same film looks different on two TVs.

**Static or dynamic?** With *static* tone mapping one curve serves the whole film. With *dynamic* tone mapping the TV changes the curve scene by scene. That is usually brighter, but the TV is then making choices the colorist did not make ([how to set it](../settings/settings-explained.md#hdr-tone-mapping)).

<details markdown="1">
<summary>For experts: measured examples and metadata</summary>

- ✅ HDTVTest compared three 2017 OLED TVs ([video 10:50](https://youtu.be/Lt6IflKAmWg?t=650)). One followed PQ exactly and clipped above about 800 nits. One kept detail up to 4000 nits by lowering the whole curve. One followed PQ up to 100–200 nits, then rolled off. The models are old, the three strategies are not. This also explains how a TV with a lower measured peak can look brighter.
- ❓ HDR10 files can carry fixed information: the mastering screen (SMPTE ST 2086), the brightest pixel (**MaxCLL**) and the brightest frame on average (**MaxFALL**). A TV may use it to choose its curve; many are said to ignore it or use only part of it.
- 🎬 One bright pixel can mislead that system: *Mad Max: Fury Road* has one above 9000 nits ([video 27:15](https://youtu.be/6hAVA6_Sczs?t=1635)). ⚠️ The video says this makes the whole film too dark. That would happen only on a TV that scales everything by MaxCLL.

</details>

## HDR10, HDR10+, Dolby Vision

For films they all use PQ. The difference is the extra information (**metadata**) that helps the TV with tone mapping.

| | HDR10 | HDR10+ | Dolby Vision |
|---|---|---|---|
| Metadata | One set for the whole film | Changes by scene | Changes by scene or shot, plus the colorist's own corrections for dimmer screens |
| License | Open and free | No royalty | Paid (Dolby) |
| Bits | 10 | 10 | Up to 12 |
| TVs | All HDR TVs | Samsung, Panasonic, Philips, TCL, Hisense… | LG, Sony, Panasonic, Philips, TCL, Hisense…; not Samsung |

**What to do:** with the TV's own apps, nothing. The TV and the service agree on the best format both support. On a disc player, on an NVIDIA Shield or in the Netflix app, check that Dolby Vision or HDR is on ([Players](../settings/players.md)). Keep the right picture mode active in each format, because TVs store them separately.

**More:** history, strong and weak points and a full comparison, HLG included, are in [HDR formats, one by one](12-hdr-formats.md). The [HDR test files](16-test-files.md#hdr-files) show which formats your TV really uses.

**In Europe Disney+ is a special case:** in 2026 it lost Dolby Vision, and on many devices 4K and HDR too, in eleven countries, Italy included ([details](../settings/players.md#which-plan-gives-4k-hdr-and-atmos)).

<details markdown="1">
<summary>For experts: compatibility and opinions</summary>

- ⚠️ "Dolby Vision falls back to HDR10 on other TVs" is true for discs (profile 7) and for profile 8.1, **not** for profile 5, which has no HDR10 layer ([Emby](https://emby.media/learn/articles/video/hdr/formats/dolby-vision/profiles-and-compatibility/Dolby-Vision-Profile-5.html)). Streaming services pick a version that suits your TV, so the problem appears mostly with files and media players.
- 💬 A colorist calls Dolby Vision "the only game in town" for films and series ([video 30:27](https://youtu.be/6hAVA6_Sczs?t=1827)). That is one professional's experience, not market data.
- 💬 The same video compares HDR10 to sRGB (simple and open) and Dolby Vision to a managed, paid system ([video 29:54](https://youtu.be/6hAVA6_Sczs?t=1794)). It is an image, not history.

</details>

## The new formats: Dolby Vision 2 and HDR10+ Advanced

Both arrived on the first TVs in **August 2026**. Both add two things: brighter pictures for bright rooms, and control of **motion smoothing** from the film itself.

| | Dolby Vision 2 | HDR10+ Advanced |
|---|---|---|
| First TVs | Hisense UX, UR9, UR8 and U7 of 2026, by update ([Dolby](https://news.dolby.com/en-WW/268998-dolby-vision-2-arrives-bringing-dolby-s-most-advanced-picture-experience-yet-to-hisense-tvs/)) | Some 2026 Samsung TVs ([ecoustics](https://www.ecoustics.com/news/prime-video-hdr10-plus-advanced-samsung-tvs/)) |
| Services | Canal+, iQIYI and Peacock have committed to it | Prime Video |
| Room light | *Light Sense*, *Precision Black* | *Adaptive*, *HDR10+ Bright* |
| Motion | *Authentic Motion*, set shot by shot, for newly made titles; in the *Max* tier | *Intelligent Motion Smoothing*, from none to full |

✅ These are the companies' own descriptions ([Dolby](https://news.dolby.com/en-WW/253671-dolby-unveils-dolby-vision-2-a-new-era-for-tv-picture-quality/), [HDR10+](https://hdr10plus.org/hdr10-advanced-faq)). ❓ We found no independent measurement of the picture yet.

**One thing to know:** the makers of HDR10+ say Prime Video applies some smoothing to **films and drama** by default, and contrast this with Filmmaker Mode, which applies none ([FAQ](https://hdr10plus.org/hdr10-advanced-faq)). According to [ecoustics](https://www.ecoustics.com/news/prime-video-hdr10-plus-advanced-samsung-tvs/), Samsung confirms that HDR10+ Advanced does not work in Filmmaker Mode. If you want films without [smoothing](02-frame-rate-and-motion.md#interpolation-and-the-soap-opera-effect), Filmmaker Mode still gives you that.

💬 We would not buy a TV for either format today.

## The "HDR" label on the box

For TVs, "HDR" usually means only that the TV **accepts** the signal. It does not promise a brightness.

Look instead at independent measurements: peak brightness on a small area, brightness of the whole screen, contrast and local dimming, coverage of P3. The page on [TV panels](09-tv-panels.md#brightness-a-small-lamp-or-a-snowy-field) shows typical values.

<details markdown="1">
<summary>For experts: certifications that do set limits</summary>

- **Ultra HD Premium** (UHD Alliance, 2016): more than 1000 nits with black below 0.05, **or** more than 540 nits with black below 0.0005; at least 90 % of P3; 10 bits ([What Hi-Fi](https://www.whathifi.com/advice/ultra-hd-premium-what-are-specs-which-tvs-support-it)).
- **VESA DisplayHDR 400, 600, 1000** is for **PC monitors**. There, the number is the minimum peak.
- ❌ Popular claim: "with 400 nits you can write HDR on the box" ([video 26:09](https://youtu.be/6hAVA6_Sczs?t=1569)). It mixes the two: TVs have no such threshold.

</details>

## "Fake HDR" in streaming

Some HDR versions barely go brighter than SDR. They are **cautious** rather than fake: they still bring 10 bits and more colors.

⚠️ One video says the original *Star Wars* films on Disney+ are stretched SDR because they "don't reach 10,000 nits" ([video 24:30](https://youtu.be/6hAVA6_Sczs?t=1470)). That test proves nothing, because films are not made to reach that level. ❓ The video refers to an HDTVTest analysis that we could not find.

## Photos, phones and the web

<details markdown="1">
<summary>Background that does not affect your TV settings</summary>

- One video spends its first half on HDR **photos** ([video 08:12](https://youtu.be/6hAVA6_Sczs?t=492)): color information removed by Instagram ([Engadget](https://www.engadget.com/apps/instagram-says-a-bug-turned-your-photos-black-and-white-061802389.html)), sRGB as the default of the web, Apple's ColorSync (1993). It explains well why color management is hard.
- ⚠️ "sRGB was born to give Apple the finger" ([video 16:49](https://youtu.be/6hAVA6_Sczs?t=1009)) is a joke, not history. sRGB (HP and Microsoft, 1996) was meant to give simple devices a sensible default.

</details>
