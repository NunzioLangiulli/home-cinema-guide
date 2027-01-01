# Video codecs, one by one

> A codec shrinks the film so that it fits on a disc or through your connection. This page covers MPEG-2, H.264, HEVC, VP9, AV1, VVC and AV2: history, method, strong and weak points. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

1. **Watching streaming or discs: nothing.** The service sends the codec your TV can play.
2. **Buying a TV or a box today:** it should play HEVC 10 bit and AV1 10 bit, in 4K at 60 pictures per second. VVC is not needed yet.
3. **Playing your own files:** use the [codec test files](16-test-files.md#codec-files) to find out what your device plays smoothly.
4. **Don't judge quality by the codec's name.** A generous H.264 disc looks better than a starved AV1 stream.

## Why compression is needed

✅ A 4K film at 24 pictures per second, 10 bits and 4:2:0 is about 3 Gbps (3840 × 2160 × 1.5 values × 10 bits × 24). A good stream has 16 Mbps, almost 190 times less. The codec does this with three tricks:

- **Predict from other pictures.** If the camera pans, the codec stores "same block, moved 12 pixels left" instead of the block.
- **Predict inside the picture.** A wall is described by its edge and a direction.
- **Throw away what you will not notice,** mostly fine texture. This is the lossy part, and the place where [grain](01-image-pipeline.md#remasters-grain-and-ai) and dark gradients suffer first.

Every generation uses larger and more flexible blocks and more ways to predict. It saves data and needs more computing power, which is why TVs have a dedicated chip and **can't learn a new codec by an update**.

## All the codecs at a glance

| Codec | Year | Where you meet it | Bits | HDR | Who plays it |
|---|---|---|---|---|---|
| **MPEG-2** | 1995 | DVD, older TV channels | 8 | No | Everything |
| **H.264 / AVC** | 2003 | HD Blu-ray, HD streaming, most web video | 8 (usual) | Rare | Everything |
| **HEVC / H.265** | 2013 | 4K Blu-ray, 4K streaming, 4K TV channels | 8 or 10 | Yes | Practically every 4K TV |
| **VP9** | 2013 | YouTube | 8 or 10 | Yes | Most 4K TVs |
| **AV1** | 2018 | Netflix, YouTube, Prime Video | 8 or 10 | Yes | Most TVs and boxes from about 2021 on |
| **VVC / H.266** | 2020 | The new broadcasts in Brazil | 8 or 10 | Yes | A few recent TVs and boxes |
| **AV2** | 2026 | Nowhere yet | 8 or 10 | Yes | No TV that we know of ❓ |

✅ Years from the first edition of each standard: [H.262](https://www.itu.int/rec/T-REC-H.262/en) (July 1995), [H.264](https://www.itu.int/rec/T-REC-H.264/en) (May 2003), [H.265](https://www.itu.int/rec/T-REC-H.265/en) (April 2013), [VP9](https://www.webmproject.org/vp9/) (June 2013), [AV1](https://aomedia.org/press%20releases/the-alliance-for-open-media-kickstarts-video-innovation-era-with-av1-release/) (March 2018), [H.266](https://www.itu.int/rec/T-REC-H.266/en) (August 2020), [AV2](https://www.techspot.com/news/112690-av2-promises-30-better-compression-than-av1-costs.html) (June 2026).

## How much each one saves

![Data needed for the same quality in 4K, H.264 as 100: HEVC about 41, AV1 about 34, VVC about 24](../assets/charts/codec-savings.svg)

⚠️ Read it as an order of magnitude. It joins two different tests:

- ✅ **HEVC against H.264:** 59 % less data on average in formal tests with viewers ([Tan and others](https://ieee-cas.org/media/video-quality-evaluation-methodology-and-verification-testing-hevc-compression-performance)). A test by Microsoft and the BBC found 64 % in 4K, 62 % in 1080p and 52 % in 480p ([summary](https://www.microsoft.com/en-us/research/?p=798841)). So the gain grows with the resolution.
- ✅ **AV1 and VVC against HEVC:** 18 % and 42 % less data in 4K, measured by software and not by viewers ([ITU Journal](https://www.itu.int/dms_pub/itu-s/opb/journal/S-JOURNAL-ICTS.V3I1-2020-9-PDF-E.pdf), 2020). Later encoders are better, above all for AV1.
- ✅ **In real use:** Netflix says its AV1 streams use a third less data than its AVC *and* HEVC streams, and score slightly higher ([Netflix](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80), December 2025). It is a company talking about its own service, and a member of the group behind AV1.

## MPEG-2

**History.** Approved in 1994–1995 by ISO and the ITU together. It made digital TV and the DVD possible.

| Strong points | Weak points |
|---|---|
| Plays on everything, even very old devices | Needs several times the data of modern codecs |
| Robust and simple | 8 bits, no HDR |
| | Blocks and "mosquitoes" around letters at low data rates |

**Today:** DVDs, a few TV channels, and some early HD Blu-rays.

## H.264 (AVC)

**History.** Published in May 2003. ✅ In 2005 the *High* profiles were added ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000081.shtml)), and they became the standard of HD Blu-ray. It is still the codec Netflix uses most ([Netflix](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80)).

| Strong points | Weak points |
|---|---|
| The only modern codec that plays everywhere | More than twice the data of HEVC in 4K |
| Excellent quality when data is plentiful, as on a Blu-ray | TVs play only the 8-bit version |
| Light to encode and decode | In 4K many TVs stop at 30 pictures per second |

⚠️ A 10-bit H.264 file ("Hi10P", common for anime) exists, but TV chips usually don't play it.

## HEVC (H.265)

**History.** Published in April 2013 for 4K. ✅ The *Main 10* profile, with 10 bits, was there from the first version ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000530.shtml)); without it there would be no HDR at home. It is the codec of Ultra HD Blu-ray and of 4K broadcasting.

**The problem was the price.** ✅ Instead of one license there were several, from different groups, and in 2015 one of them even asked for a share of the services' revenue ([Streaming Media](https://www.streamingmedia.com/articles/editorial/featured-articles/decoding-the-landscape-recent-developments-in-video-codec-licensing-163913.aspx)). Browsers kept it out for years, and the large web companies started AV1.

| Strong points | Weak points |
|---|---|
| The safest choice for 4K HDR today | Complicated licenses |
| Hardware support in practically every 4K TV | Patchy support in web browsers |
| Carries HDR10, HDR10+, Dolby Vision and HLG | Smooths grain when data is scarce |

## VP9

**History.** Google's answer to HEVC, free to use, ready in June 2013. YouTube uses it for 4K.

| Strong points | Weak points |
|---|---|
| Free, and supported by current browsers | Hardly used outside YouTube |
| Similar saving to HEVC 💬 | No HDR on older TVs, which only have the 8-bit version |

**Today** AV1 is taking its place.

## AV1

**History.** ✅ In September 2015 Google, Netflix, Amazon, Microsoft, Mozilla, Intel and Cisco [founded the Alliance for Open Media](https://aomedia.org/press%20releases/alliance-to-deliver-next-generation-open-media-formats/). AV1 came out in March 2018, built on VP9 ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000541.shtml)). According to press reports, Google has required it on new Android TV devices since 31 March 2021 ([9to5Google](https://9to5google.com/2021/01/16/google-android-tv-av1-codec-requirement/)).

| Strong points | Weak points |
|---|---|
| Less data than HEVC for the same quality | Needs a chip: no update can add it to an older TV |
| No license fee from its makers | Not on any disc |
| 10 bits in the basic profile, so HDR is always possible | Slow to encode well |
| **Film grain synthesis** | Dolby Vision in AV1 is still rare 💬 |

**Film grain synthesis** is its most interesting tool for films. The service removes the grain, sends a description of it, and your TV draws a similar one. ✅ Netflix reports a large saving on grainy films ([details](01-image-pipeline.md#remasters-grain-and-ai)). ⚠️ The grain you see is then *similar* to the film's, not the same. **Check it:** in our [film grain file](16-test-files.md#codec-files) two words appear only if your player draws the grain.

⚠️ **"Royalty-free" is disputed.** The members give their patents for free, but other companies say they own patents that AV1 uses, and sell licenses for them ([Streaming Media](https://www.streamingmedia.com/articles/editorial/featured-articles/decoding-the-landscape-recent-developments-in-video-codec-licensing-163913.aspx)). For you, as a viewer, it changes nothing.

## VVC (H.266)

**History.** Published in August 2020 by the same groups as HEVC. ✅ Its first large use is TV 3.0, the new over-the-air system of Brazil, on the air in 2026 in Rio de Janeiro, São Paulo and Brasília ([Sports Video Group](https://www.sportsvideo.org/2026/11/20/brazils-tv-3-0-rollout-shows-vvc-moving-from-standards-work-to-commercial-deployment/)).

| Strong points | Weak points |
|---|---|
| The best compression of its generation | Almost no content outside Brazil |
| Designed also for 8K, 360° video and screen content | Licenses as complicated as those of HEVC |
| | Few chips, for example the [Amlogic S905X5](https://www.homatics.com/blogs/smart-home-guides/the-next-step-in-home-entertainment-amlogic-s905x5-and-homatics-vision) of some boxes |

💬 Nice to have, not a reason to buy. If our test file doesn't play on your TV, you lose nothing today.

## AV2

✅ The final specification came out in June 2026. Its makers speak of about 30 % less data than AV1 ([TechSpot](https://www.techspot.com/news/112690-av2-promises-30-better-compression-than-av1-costs.html)). ❓ There is no independent comparison that we know of, and no TV plays it in hardware. Expect years before it matters.

## Codec, container, format

Three things that are often mixed up:

| | What it is | Examples |
|---|---|---|
| **Codec** | How picture or sound is compressed | HEVC, AV1, Dolby Digital |
| **Container** | The box that holds picture, sound and subtitles | MP4, MKV, TS, WebM |
| **HDR format** | What the numbers in the picture mean | HDR10, Dolby Vision |

So "an MKV file" says nothing about quality. And a TV that plays an MKV with H.264 may refuse another MKV, because of the codec inside or only because of the sound track.

| Container | Good at | Typical problem |
|---|---|---|
| **MP4** | Plays everywhere, carries Dolby Vision well | TrueHD and DTS often not accepted |
| **MKV** | Accepts any codec, many tracks and subtitles | Some TVs lose Dolby Vision or refuse DTS |
| **TS / M2TS** | TV recordings, discs | Larger, slow to skip |
| **WebM** | Web: VP9 and AV1 | Few TVs open it from a USB stick |

✅ Matroska (MKV) is open and has been an Internet standard since October 2024 ([RFC 9559](https://datatracker.ietf.org/doc/rfc9559/), via the [Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000342.shtml)). The other remarks come from practice. 💬

## Hardware or software decoding

- **Hardware:** a dedicated part of the chip does the work. Smooth, little energy, HDR passed on correctly.
- **Software:** the processor does it. On a TV or a small box, 4K then stutters, and HDR or Dolby Vision often gets lost.

**How to recognize it:** the picture jerks, sound and picture drift apart, or the HDR badge doesn't appear. In Kodi, press *O* on a keyboard: a decoder name with "(HW)" means hardware. ❓ Names vary with the version.

<details markdown="1">
<summary>For experts: profiles, levels and what "supports HEVC" leaves out</summary>

- **Profile** = which tools are allowed (Main = 8 bit, Main 10 = 10 bit). **Level** = how many pixels per second (5.1 is 4K at 60 for HEVC; for H.264 it is 4K at about 30).
- A box that advertises "4K HEVC" may still fail with 4K at 60 pictures in 10 bits. This is why the test pack has separate files.
- HEVC *Main 4:4:4* and *Main 12* are for studios. TVs don't play them.
- **Interlaced video** (1080i) is found in MPEG-2 and H.264 broadcasts. The TV must rebuild full pictures; HEVC and AV1 left those tools behind. 💬

</details>
