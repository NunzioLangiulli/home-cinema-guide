# Audio basics

> How to hear the words, how to connect things, and what the format names mean. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#reliability-labels).

## What to do

| You listen with | Do this first | Then, if needed |
|---|---|---|
| **The TV's own speakers** | Turn on the TV's voice enhancement | Night mode; then think about a [soundbar](#soundbars) |
| **A soundbar** | Connect it to the HDMI port marked **ARC or eARC** and set the TV's sound output to pass the original signal ([settings](#practical-settings)) | Raise the center or voice level |
| **A receiver with speakers** | [Place the speakers](17-speaker-layouts.md#angles-and-positions), then run the [microphone calibration](17-speaker-layouts.md#microphone-calibration) | Raise the center, starting with 2 or 3 dB |
| **Headphones** | Use them for late evenings; keep the [level safe](#safe-volume) | Try spatial audio and keep it if you like it |

Three things that cost nothing:

- **Voices too quiet, effects too loud:** use night mode. It narrows the gap between the two.
- **An echoing room:** add a rug, curtains or a full bookshelf.
- **Words still missing:** turn on subtitles. Many people with good hearing do the same.

💬 If you want to spend money, a separate speaker for the voices is worth more than a longer list of formats.

## Unclear dialogue

You are not alone. In a German online survey of 2,126 people, 68 % said they often or very often had trouble understanding speech on TV. Among those over 60 it was 90 % ([Torcoli and others, 2021](https://arxiv.org/abs/2112.09494)). ⚠️ People chose to take part, so those with the problem may be over-represented.

There is no single cause. ✅ A 2024 review sorts the causes into six groups, from acting style to the room ([Becerra and others](https://arxiv.org/abs/2403.15336)). These are the ones you can do something about:

| Cause | What happens | What helps |
|---|---|---|
| **Films are very dynamic** | Voices are quiet next to music and effects. You turn the loud parts down and lose the words | Night mode, higher center level |
| **Many channels squeezed into two** | On a stereo TV, voices, music and effects share the same two speakers | A real center speaker, voice enhancement |
| **Thin TVs** | Small speakers, often facing down or back | A soundbar or speakers |
| **The room** | Echoes and noise from the kitchen or the street cover the words | Rug, curtains, closed door, a shorter distance |
| **Acting and mixing choices** | Whispers, accents, music over speech | Subtitles, voice enhancement |
| **Hearing** | In the US, about one person in three between 65 and 74 has hearing loss ([NIDCD](https://www.nidcd.nih.gov/health/age-related-hearing-loss)) | Voice enhancement, subtitles, a hearing test |

⚠️ An explainer video blames mainly the fact that "everything gets an Atmos mix" ([video 34:39](https://youtu.be/SNwoI6531us?t=2079)). Atmos can play a part when a wide mix is reduced to two speakers, but the review above lists it among many causes.

**Does raising the voices work?** For many people, yes, but tastes differ:

- In the German survey, 46 % preferred a version with clearer dialogue and 21 % the original. The authors develop the technology they tested.
- In a small test, the preferred gap between voices and background varied a lot from person to person ([Resti and others, 2023](https://arxiv.org/abs/2305.19100)). So adjust by ear. 💬 The usual advice of 2 or 3 dB on the center channel is a starting point, not a measured optimum.

**Subtitles are normal.** ✅ In a 2023 poll of 1,000 American adults, 38 % preferred to have them on, and 63 % of those under 30 ([YouGov](https://yougov.com/en-us/articles/45987-american-adults-under-30-watching-tv-subtitles)). Many reasons had nothing to do with hearing: accents, noise, following the story.

<details markdown="1">
<summary>For experts: the numbers behind each cause</summary>

- ✅ **Dynamics.** The EBU notes that in films the voices are sometimes 15 LU or more below the overall loudness, and recommends no more than 5 LU for broadcast ([EBU R 128 s4](https://tech.ebu.ch/docs/r/r128s4.pdf)). One LU equals one dB.
- ✅ **Downmix.** The standard stereo downmix sends the center to both sides at −3 dB (× 0.7071) and adds the surrounds at the same factor ([ITU-R BS.775-4](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.775-4-202212-I!!PDF-E.pdf), table 2).
- **Center speaker.** A test with 20 people found better word recognition with a real center speaker than with voices split between left and right ([Shirley, Kendrick and Churchill, 2007](https://aes2.org/publications/elibrary-page/?id=14174)). We read only an excerpt of the abstract.
- ✅ **Cinemas have the same problem.** When a cinema turns the volume down because of loud trailers, the film's dialogue becomes hard to follow ([ISDCF](https://files.isdcf.com/papers/ISDCF-Doc11-MovieLoudnessMeasurement20160315.pdf)). Turning a film down at home does the same.
- **Age.** In one thesis, listeners over 65 preferred voices about 13 to 15 LU above the background, against 8 LU in the default mix ([Straninger, 2020](https://arxiv.org/abs/2006.14282)).
- ⚠️ **Who pays.** The 2024 review was funded by Xperi, the company behind DTS. The survey comes from Fraunhofer and German broadcasters.
- ❓ "85 % of Netflix users watch with subtitles" comes from a market survey quoted in that review. We did not find the original.

</details>

## Volume jumps and loudness

Loudness is how loud a program feels on average. It is measured in **LUFS** (also written LKFS; the two are the same). The scale is negative: −23 is louder than −27.

Broadcasters and streaming services level everything they send, so that you don't reach for the remote. They don't all level the same thing:

![Two ways to level the same film. Leveled on its overall loudness at −23 LUFS, its dialogue falls to −35. Leveled on its dialogue at −27, the overall loudness is −15. A talk show has its voices at −23](../assets/charts/audio-loudness.svg)

✅ Our calculation from the example film in [EBU R 128 s4](https://tech.ebu.ch/docs/r/r128s4.pdf): −17 LUFS overall, −29 for the voices.

If a film is leveled on its overall loudness, the voices end up far below those of a talk show. That is why you raise the volume for the film, and why the next program is too loud.

| Who | Target | Measured on |
|---|---|---|
| European broadcasters ([EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf)) | −23 LUFS | The whole program |
| American TV (ATSC A/85, [via NAB](https://www.nab.org/documents/resources/CALMBestPractices.pdf)) | −24 LKFS | Usually the dialogue |
| Netflix ([via Production Expert](https://www.production-expert.com/production-expert-1/how-to-optimise-an-audio-mix-for-delivery-to-netflix)) | −27 LKFS, ± 2 | The dialogue |

⚠️ We could not open the ATSC document or Netflix's own page, so those two rows rest on the documents linked.

<details markdown="1">
<summary>For experts: cinema level, dialnorm and night mode</summary>

- ✅ **Cinemas** set a playback level instead of leveling each film. Each screen channel gives 85 dB(C) with pink noise 20 dB below full scale, and each surround array 82 ([SMPTE RP 200](https://pub.smpte.org/doc/rp200/20120418-pub/rp0200-2012.pdf)). 💬 Homes rarely play that loud.
- **Headroom.** With dialogue at −27 and peaks allowed up to −2 dBFS, the loudest peaks can be 25 dB above the voices. This is our arithmetic, and it compares an average with a peak.
- ✅ **Dialnorm** is a number in Dolby streams, from −1 to −31 dB, that tells the decoder how loud the dialogue is, so that it can play every program at the same voice level ([ETSI TS 102 366](https://www.etsi.org/deliver/etsi_ts/102300_102399/102366/01.04.01_60/ts_102366v010401p.pdf)).
- ✅ The same streams can carry two sets of volume corrections: a light one within ± 24 dB and a heavy one within ± 48 dB, meant for places such as hotel rooms. Night modes can use them, or apply compression of their own; makers rarely say which. ❓
- ✅ For streaming, the EBU keeps −23 LUFS and accepts −20 to −16 for mobile devices as an interim measure ([EBU R 128 s2](https://tech.ebu.ch/docs/r/r128s2.pdf)).

</details>

## Practical settings

| Situation | TV setting | Player or app setting |
|---|---|---|
| Soundbar or receiver on HDMI | Output: HDMI ARC/eARC. Format: **Passthrough**, **Bitstream** or **Auto** | Auto, Dolby Digital Plus or Bitstream |
| Disc player with TrueHD or DTS-HD | Player straight into the receiver, or a TV with **eARC** (ARC is not enough) | Bitstream; secondary audio off |
| TV speakers only | Voice enhancement; night mode if needed | Auto or PCM |
| Sound and lips don't match | Audio delay on the TV or the receiver | None |

What the words mean:

- **Bitstream** or **passthrough**: the original coded sound goes to the soundbar or receiver, which decodes it. Atmos needs this in most setups.
- **PCM**: the TV or player decodes first and sends plain channels. Fine for stereo. Atmos positions are usually lost. An Apple TV 4K also decodes first, but keeps them if *Dolby Atmos* is on in its [audio settings](../settings/players.md#apple-tv-4k).
- **Auto**: the devices agree between themselves. Start here.

**Check that it works.** Play a film marked Atmos and look at the display or app of the soundbar or receiver. It should name the format.

**Lip sync.** ✅ Sound that comes too early is noticed sooner than sound that comes late: about 45 ms early or 125 ms late, on average ([ITU-R BT.1359-1](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf)). For comparison, one film frame lasts 42 ms. An audio delay setting can only make the sound later. If it is already late, turn off extra processing on the sound side, or use the TV's lip-sync option if it has one.

## HDMI ARC, eARC or optical

The TV has to send sound *out* to the soundbar. There are three ways. **ARC** (Audio Return Channel) and its newer version **eARC** use an HDMI port. **Optical** is an older cable for sound only.

![Data rates of audio formats, to scale. Dolby Digital 0.64, streaming Atmos 0.77, DTS and stereo PCM 1.5 megabits per second. TrueHD up to 18 and 7.1 PCM up to 36.9 need eARC or a direct HDMI connection](../assets/charts/audio-connections.svg)

Maximum rates from the format documents listed under [the formats](#the-formats); PCM is our calculation.

| | Optical | ARC | eARC |
|---|---|---|---|
| Stereo | Yes | Yes | Yes |
| Dolby Digital 5.1 | Yes | Yes | Yes |
| Atmos from the TV's streaming apps | No | Yes, if the TV and the soundbar support it | Yes |
| TrueHD, DTS-HD, Atmos from disc | No | No | Yes |
| Uncompressed 5.1 and 7.1 | No | No | Yes |

✅ Sources: [HDMI.org](https://www.hdmi.org/spec21sub/enhancedaudioreturnchannel), [RTINGS](https://www.rtings.com/soundbar/learn/what-is-hdmi-earc), [What Hi-Fi](https://www.whathifi.com/advice/hdmi-arc-and-hdmi-earc-everything-you-need-to-know).

- ⚠️ "You need eARC for Atmos." Often not. For the TV's own streaming apps, ARC is enough. eARC matters if you play discs through the TV. **One exception:** an Apple TV 4K sends Atmos in a form that plain ARC can't carry. Connect it straight to the soundbar or receiver, or use eARC ([Apple](https://support.apple.com/en-us/102310)).
- ⚠️ "Optical is as good as HDMI." For stereo and Dolby Digital 5.1, yes. It cannot carry Atmos.
- **DTS may be missing.** Samsung has left it out since its 2018 TVs ([Samsung](https://www.samsung.com/my/support/tv-audio-video/how-to-troubleshoot-using-dts/)). LG removed it in 2020, brought it back in 2023 and removed it again in 2025 ([ecoustics](https://www.ecoustics.com/news/lg-drops-dts-2025-tvs/), [TechRadar on the 2026 C6](https://www.techradar.com/televisions/lg-c6-review), [HDTVTest](https://www.hdtvtest.co.uk/news/lg-quitely-drops-support-for-dts-sound-on-its-2025-t-vs), [What Hi-Fi](https://www.whathifi.com/tv-home-cinema/televisions/lgs-oled-tvs-are-losing-these-two-features-and-one-will-affect-all-users)). Many discs have DTS sound: connect the player straight to the receiver or soundbar.

<details markdown="1">
<summary>For experts: where the figures come from</summary>

- PCM rate = channels × bits × sampling rate. Eight channels at 24 bits and 192 kHz make 36.9 Mbps. That matches the 37 Mbps usually quoted for eARC.
- ⚠️ ARC is often described as "about 1 Mbps". Stereo PCM at 48 kHz and 16 bits already needs 1.5, so the figure is rounded.
- ✅ Dolby Digital Plus was designed so that a decoder can turn it into 640 kbps Dolby Digital for optical connections ([Dolby, AES paper](https://professional.dolby.com/globalassets/dolby-digital-plus/aes-convention-paper-intro-to-dolby-digital-plus.pdf)). The Atmos data does not survive.
- Lip-sync correction is mandatory in eARC. RTINGS notes that how well it works varies.

</details>

## Channels and objects

**Channels** are tracks with a fixed destination. In **5.1** there are five of them: left, center, right and two surrounds. The ".1" is a track for deep bass effects only. **7.1** adds two speakers behind you. In a surround mix the speech is typically in the center ([EBU R 128 s4](https://tech.ebu.ch/docs/r/r128s4.pdf)).

**Objects** are sounds with a position instead of a destination. The film says "helicopter, above, moving left", and your device works out which speakers to use. **Dolby Atmos** and **DTS:X** work this way. An Atmos mix also has a **bed**: normal channels that carry music, ambience and most of the rest.

A third number counts the speakers above you: **5.1.4** means five around you, one subwoofer, four overhead.

| | In the cinema | At home |
|---|---|---|
| Sound elements | Up to 128: a 9.1 bed plus up to 118 objects | Grouped into 12 or 16 elements for streaming |
| Speaker outputs | Up to 64 | Up to 34 in theory; 5 to 11 in most homes 💬 |

✅ Sources: [Dolby for cinemas](https://professional.dolby.com/cinema/dolby-atmos/), [Dolby for the home](https://professional.dolby.com/tv/home/dolby-atmos/), [Dolby's encoder documentation](https://docs.hybrik.com/tutorials/dolby_atmos/).

⚠️ So "128 objects" describes the cinema mix. Before the film reaches you, nearby sounds are merged into moving groups. Dolby calls this **spatial coding**.

<details markdown="1">
<summary>For experts: beds, clusters and JOC</summary>

- ✅ The cinema standard for this kind of sound gives the same count: 9.1 bed channels and 118 objects, 128 in all ([SMPTE ST 2098-2](https://pub.smpte.org/latest/st2098-2/st2098-2-2022.pdf), section 10.2.5).
- ✅ Streaming Atmos is a 5.1 Dolby Digital Plus track with extra data that rebuilds the objects, called JOC (joint object coding). At most 16 objects ([ETSI TS 103 420](https://www.etsi.org/deliver/etsi_ts/103400_103499/103420/01.02.01_60/ts_103420v010201p.pdf), section 6.3.2.4). A device without Atmos plays the 5.1 part.
- Dolby's documentation asks for at least 384 kbps with 12 elements and 448 with 16. One element is the bass channel, so 16 really means 15.1.
- ❓ A setting of 14 elements also exists according to a page by Avid that we could not open.
- ✅ **DTS:X** is not tied to a speaker layout either and can let you raise the dialogue on its own, when the film and the device support it ([HDTVTest](https://www.hdtvtest.co.uk/news/lg-quitely-drops-support-for-dts-sound-on-its-2025-t-vs)).
- ⚠️ An explainer video says the calibration microphone adapts Atmos to your room ([video 06:06](https://youtu.be/SNwoI6531us?t=366)). Two separate things are at work: the Atmos decoder uses the speaker layout you declare, and the [microphone](17-speaker-layouts.md#microphone-calibration) corrects distances, levels and tone, with or without Atmos.

</details>

## Speakers and room

Layouts, angles, height speakers, subwoofer and microphone calibration have [their own page](17-speaker-layouts.md), with a planner for your room.

## Soundbars

For dialogue, a soundbar can be a solid upgrade over TV speakers, according to [RTINGS](https://www.rtings.com/soundbar/reviews/best/by-usage/dialogue), which has tested more than 250 of them. Look for:

- **a real center channel** (the first number is 3 or more: 3.1, 5.1, 7.1.4);
- **adjustable channel levels**, or at least a voice mode;
- **night mode**;
- **HDMI ARC or eARC**, not only optical or Bluetooth;
- **separate rear speakers**, if you want sound around you.

💬 The number on the box counts drivers and virtual channels in ways that differ between brands. Compare measurements instead.

## Headphones

Headphones solve two problems at once: the room and the neighbors. Normal stereo headphones work with any film.

**Spatial audio** tries to make the sound seem to come from the room. It copies how your head and ears change a sound depending on where it comes from. Some models also follow your head, so voices stay at the screen. 🎬 ([video 06:40](https://youtu.be/SNwoI6531us?t=400))

It works better for some people than for others, because ears differ. ✅ In a 2025 study, profiles made for each person improved realism, and also localization when the head moved ([Martin and Picinali](https://arxiv.org/abs/2510.09161), abstract read). Some products offer a personal profile, for example [Apple's](https://support.apple.com/en-us/102596); it is worth trying.

## Streaming or disc

| | Streaming | Blu-ray |
|---|---|---|
| Format | Dolby Digital Plus, lossy | Often TrueHD or DTS-HD Master Audio, lossless |
| Typical data rate | 5.1 at 192 to 640 kbps, Atmos at 448 to 768 (Netflix) | Up to 18 Mbps (TrueHD) |
| Needs | ARC or eARC | eARC, or the player straight into the receiver |

**Lossless** means that the original comes back bit for bit. **Lossy** throws away what the ear is unlikely to notice.

Can you hear the difference? ❓ We found no published blind test of TrueHD against Dolby Digital Plus. What we have:

- ✅ In tests run by the EBU, Dolby Digital at 448 kbps was rated "excellent" on every sample, compared with the original ([EBU Tech 3324](https://tech.ebu.ch/docs/tech/tech3324.pdf), 2007). Dolby Digital Plus needed at least 448 as well.
- Netflix calls 640 kbps "perceptually transparent" for 5.1 ([Netflix](https://about.netflix.com/en/news/bringing-studio-quality-sound-to-netflix)). It is a claim about its own service.
- 💬 The "night and day" gap between disc and streaming in an explainer video ([35:47](https://youtu.be/SNwoI6531us?t=2147)) comes from a listener who knew which was which. A disc may also have a different mix or level.

💬 A disc is the safe choice if you have good speakers. With a soundbar, placement and settings make a bigger difference than the format.

<details markdown="1">
<summary>For experts: bit rates, hi-res and "louder"</summary>

- ❌ "Lossless needs at least 1400 kbps" ([video 20:21](https://youtu.be/SNwoI6531us?t=1221)). 1411 kbps is the rate of an *uncompressed* CD. Lossless coding goes lower: Dolby says TrueHD takes about half the space of PCM ([Dolby](https://professional.dolby.com/tv/dolby-truehd/)).
- ⚠️ "DTS is better because its bit rate is higher." In the same EBU tests DTS needed about 1.5 Mbps for the rating that Dolby Digital reached at 448 kbps. Bit rates of different codecs can't be compared directly.
- 💬 "DTS sounds punchier." A louder version nearly always seems better, so match the levels before you judge. The video's own comparison ends without hearing a difference ([37:26](https://youtu.be/SNwoI6531us?t=2246)).
- **Beyond CD quality.** A 2007 test found that listeners could not hear a CD-quality step inserted in a high-resolution chain at normal levels ([Meyer and Moran](https://aes2.org/publications/elibrary-page/?id=14195), abstract excerpt read). ✅ A 2016 analysis of 18 studies found a small but significant ability to tell them apart ([Reiss](https://c4dm.eecs.qmul.ac.uk/news/2016-06-29.Hi-Res-Audio_Meta-Analysis/), university summary read).
- ⚠️ "An Apple TV loses the Atmos positions of films you store yourself" ([video 31:17](https://youtu.be/SNwoI6531us?t=1877)) is out of date. Some third-party apps now send TrueHD Atmos and DTS:X as uncompressed sound plus position data ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1796713766), December 2026).

</details>

## The formats

| Format | Type | Highest rate | Where you meet it |
|---|---|---|---|
| **Dolby Digital** (AC-3) | Lossy, 5.1 | 640 kbps ([ETSI](https://www.etsi.org/deliver/etsi_ts/102300_102399/102366/01.04.01_60/ts_102366v010401p.pdf)) | DVD, TV, optical connections |
| **Dolby Digital Plus** (E-AC-3) | Lossy, can carry Atmos | 6.1 Mbps on paper; 448 to 768 kbps for Atmos on [Netflix](https://about.netflix.com/en/news/bringing-studio-quality-sound-to-netflix) | Streaming |
| **Dolby TrueHD** | Lossless, can carry Atmos | 18 Mbps ([Dolby](https://professional.dolby.com/tv/dolby-truehd/)) | Blu-ray |
| **Dolby AC-4** | Lossy, can carry Atmos | Varies; about 50 % more efficient than Dolby Digital Plus, says [Dolby](https://professional.dolby.com/siteassets/technologies/dolbt_atmos_ac-4_whitepaper.pdf) | Newer broadcasts and mobile devices ❓ |
| **DTS** | Lossy, 5.1 | 1.5 Mbps ([ETSI](https://www.etsi.org/deliver/etsi_ts/102100_102199/102114/01.06.01_60/ts_102114v010601p.pdf)) | DVD, Blu-ray |
| **DTS-HD Master Audio** | Lossless, can carry DTS:X | 24.5 Mbps ([DTS](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)) | Blu-ray |
| **PCM** | Uncompressed | 36.9 Mbps for 7.1 at 192 kHz (calculated) | Discs, consoles, studio files |

**Atmos and DTS:X are not codecs.** They are extra information that travels inside one of the formats above.

**More:** history, strong and weak points of each one, and what to do when a format does not arrive, are in [Audio formats](15-audio-formats.md). To find out what your TV, box and soundbar really play, use the [sound test files](tests/6-sound.md).

**Eclipsa Audio** is a newer, open rival made by Google and Samsung. It works on [Samsung TVs from 2025](https://news.samsung.com/uk/samsung-brings-eclipsa-audio-3d-technology-developed-with-google-to-2025-tvs-and-soundbars), and LG's 2026 TVs can play the format behind it ([What Hi-Fi](https://www.whathifi.com/tv-home-cinema/televisions/lgs-latest-oled-tvs-include-an-alternative-to-dolby-atmos-made-by-its-biggest-rival)). You meet it mostly on YouTube, so for films it changes nothing yet. 💬

DTS:X is rarer in streaming. Disney+ has used it since May 2024 for its IMAX Enhanced films, on compatible devices only ([ecoustics](https://www.ecoustics.com/news/dtsx-imax-enhanced-disney-plus)).

<details markdown="1">
<summary>For experts: compatibility and limits</summary>

- ⚠️ "TrueHD was not backward compatible, DTS-HD was" ([video 26:23](https://youtu.be/SNwoI6531us?t=1583)) is half the story. A DTS-HD track contains a normal DTS core that old decoders can play. A TrueHD track has none, so Blu-rays must also carry a Dolby Digital track next to it ([High-Def Digest](https://www.highdefdigest.com/news/show/High-Def_FAQ_Blu-ray_and_HD_DVD_Audio_Explained/1064); [Dolby](https://professional.dolby.com/tv/dolby-truehd/) also describes a 640 kbps companion). Either way, old equipment gets sound.
- The 6.1 Mbps of Dolby Digital Plus follows from the size field in its frames: 2048 words of 16 bits every 256 samples at 48 kHz = 6.144 Mbps.
- 🎬 On DVD, DTS could use 1.5 Mbps, almost four times as much as Dolby Digital ([video 25:18](https://youtu.be/SNwoI6531us?t=1518)). ✅ Many DVDs used half that rate, 768 kbps, to save space ([DTS white paper](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf), 2006).
- ✅ The 24.5 Mbps of DTS-HD Master Audio are the limit on Blu-ray; on HD DVD it was 18 ([DTS white paper](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)).
- **Studio files.** Atmos for cinemas and for studio masters travels as IAB (immersive audio bitstream, [SMPTE ST 2098-2](https://pub.smpte.org/latest/st2098-2/st2098-2-2022.pdf)). In the IMF master format it must be 24-bit and uncompressed ([SMPTE ST 2067-201](https://pub.smpte.org/pub/st2067-201/index.html), search excerpt only).

</details>

## History

| Year | What | First film or use |
|---|---|---|
| 1952 | Cinerama: seven magnetic tracks on a separate film | 🎬 ([video 02:14](https://youtu.be/SNwoI6531us?t=134)) |
| 1971 | Dolby noise reduction in a film | *A Clockwork Orange* |
| 1975 | Dolby Stereo: four channels hidden in two optical tracks | *Lisztomania*; *Star Wars* made it famous in 1977 |
| 1979 | The 5.1 layout, on 70 mm prints | *Apocalypse Now* |
| 1992 | Dolby Digital | *Batman Returns* |
| 1993 | DTS: sound on a separate disc | *Jurassic Park* ([Cinema Treasures](https://cinematreasures.org/blog/2008/6/13/happy-15th-anniversary-jurassic-park-and-dts)) |
| 1993 | SDDS by Sony: eight channels | *Last Action Hero* ❓ |
| 2010 | Dolby Surround 7.1 | *Toy Story 3* |
| 2012 | Dolby Atmos | *Brave* |

✅ Dolby dates from [Dolby's own history](https://professional.dolby.com/siteassets/cinema/cie-innovation-tech/cie-innovation-tech-dolby.pdf). ❌ *Star Wars* is often called the first Dolby Stereo film; it came two years later.

<details markdown="1">
<summary>For experts: how four channels fit in two</summary>

- 🎬 **Matrix encoding** uses phase. What is identical in both tracks goes to the center; what is opposite goes to the surround ([video 17:04](https://youtu.be/SNwoI6531us?t=1024)). Dolby Pro Logic did the same at home.
- **Dolby Digital** is printed on the film as small blocks between the perforations. 🎬 The rate usually quoted for cinemas is 320 kbps ([video 21:27](https://youtu.be/SNwoI6531us?t=1287)); we found no primary source. ❓
- ✅ **DTS** printed only a timing track on the film. The sound was on a separate disc, at 882 kbps ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000232.shtml)).
- 🎬 **SDDS** brought eight channels (7.1) to cinemas and died out in the 2000s ([video 23:07](https://youtu.be/SNwoI6531us?t=1387)). ❓ One trade source gives 1994 instead of 1993 ([TV Technology](https://www.tvtechnology.com/miscellaneous/surround-sound)).

</details>

## Safe volume

✅ The World Health Organization gives a weekly allowance: 80 dB for up to 40 hours, or 90 dB for 4 hours. A normal conversation is about 60 dB ([WHO](https://www.who.int/news-room/questions-and-answers/item/deafness-and-hearing-loss-safe-listening)).

Set the volume so that voices sound like someone talking in the room. Peaks will then be louder for short moments, which is how a film is meant to work. Take more care with headphones, because it is easy to turn them up without noticing.

If you often need more volume than the people next to you, have your hearing checked.
