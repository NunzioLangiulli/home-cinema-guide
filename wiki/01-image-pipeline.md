# The image pipeline: from set to living room

> How a film gets to your TV, what is lost on the way, and how to pick the best version. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

**Pick a version in two minutes:**

1. **Search the film on [4KFilmDb](https://4kfilmdb.com/uhd-reference/)**, a free database of 4K discs. Three things matter: the score (9 and above is "excellent" on its scale), the line called *Master*, and any *AI* note. If the film is missing, search the web for its title with "4K Blu-ray review".
2. **Choose with this table.**
3. **For a disc you want to buy, open one or two of the linked reviews.** Look for the words *noise reduction*, *grain* and *compression*.

| Your situation | Best choice |
|---|---|
| You love the film and its 4K disc is well reviewed | **4K Blu-ray.** It carries [3 to 6 times the picture data](#compression-the-real-bottleneck) of a 4K stream |
| The 4K disc is "upscaled from a 2K master" | Often still the best version, thanks to HDR and more data. Expect better color and contrast, and only a little more detail |
| Reviews complain about waxy faces, missing grain or AI processing | Compare with the older HD Blu-ray before you pay. [Newer is not always better](#remasters-grain-and-ai) |
| There is no 4K disc | HD Blu-ray or a 4K stream. Take the stream if it has HDR 💬 |
| You will watch it once | Streaming, on [the plan that includes 4K](../settings/players.md#which-plan-gives-4k-hdr-and-atmos). The sofa and the [picture mode](../settings/settings-explained.md#picture-mode) matter more than the service 💬 |

A 4K disc needs a [4K Blu-ray player](../settings/players.md#4k-blu-ray-players): ordinary Blu-ray players cannot read it. 4K discs have no region lock, so one bought abroad works too ([High-Def Digest](https://bluray.highdefdigest.com/news/show/everything-we-know-about-ultra-hd-bluray/26595)). The HD Blu-ray in the same box can have one.

**Three words on the box that do not tell you enough:** "4K" is the size of the picture on the disc, whatever the film was made in. "Remastered" says that work was done, not that it was done well. "HDR" says [nothing about how bright it gets](04-hdr.md#the-hdr-label-on-the-box).

## The journey of a film

| Step | What happens | What changes |
|---|---|---|
| 1. **Shooting** | Film negative or digital camera files | Lenses, film stock and focus set the detail that exists |
| 2. **Finishing** | Editing, visual effects, color grading | The result is the **master**. Its resolution, 2K or 4K, is fixed here |
| 3. **Cinema** | A compressed file, the *DCP* | Very little |
| 4. **Home version** | A new color grade for TVs, in HDR and SDR | Colors and brightness are adapted to a TV |
| 5. **Disc or stream** | Strong compression | Fine texture and grain first, then smooth gradients |

![Bars to scale for the picture data of a 4K film per second. The uncompressed film needs 7,644 megabits per second, the cinema file up to 250, a 4K Blu-ray up to 100, a 4K stream 12 to 26](../assets/charts/film-path.svg)

✅ The first bar is our calculation: 4096 × 2160 pixels, three 12-bit values each, 24 times a second. The cinema limit is in the [DCI specification](https://documents.dcimovies.com/DCSS/release/1.5.1/), the disc limit in a [Dolby guide](https://professional.dolby.com/siteassets/pdfs/dolby_vision_uhd_bluray_authoring_workflow.pdf) that quotes the Blu-ray specification, the stream figures are [measured medians](#compression-the-real-bottleneck).

A stream keeps less than 1 % of that data, a disc about 1 %. That does not mean 1 % of the quality. Compression throws away first what the eye notices least, and it does this very well. The differences show in hard scenes: grain, smoke, rain, dark skies.

### Before computers: film from start to finish

For most of the last century no computer was involved. The editor cut a cheap copy, the *workprint*. The lab then cut the original negative to match and set the color of each scene with the strength of the red, green and blue light in the printer. Cinemas received copies of copies ([the process, step by step](https://www.dehancer.com/learn/articles/the-classic-color-film-production-process)).

This is good news today. The original negative holds [more detail than the prints](#how-much-resolution-does-film-have) people saw, so a new scan of an old film can look sharper at home than it did in many cinemas. 💬

### The digital intermediate

Around 2000 the finishing moved to computers. The negative is scanned, then edited, graded and stored as files: the **digital intermediate**, or DI. Everything you can buy or stream usually starts from it.

*O Brother, Where Art Thou?* (2000) made the method famous: Roger Deakins spent about ten weeks turning green Mississippi landscapes into dry yellow ones, from a scan of about 2K ([*American Cinematographer*, 2000](https://theasc.com/article/o-brother-cinematography-deakins/)). ⚠️ It is often called the first film made this way. The same article says that *Pleasantville* (1998) had already been digitized from start to end.

<details markdown="1">
<summary>For experts: resolutions, dates and file sizes</summary>

- ✅ Cinema files are either 2K (2048 × 1080) or 4K (4096 × 2160), with 12 bits and no color subsampling ([DCI specification](https://documents.dcimovies.com/DCSS/release/1.5.1/)). A widescreen 2K film uses about 2048 × 858 pixels, 1.8 million. The same film fills about 3840 × 1600 on a 4K disc, 6.1 million.
- ✅ In early 2006 most DIs were still 2K. One of the main labs, EFILM, had finished two features in 4K in 2004 (*Spider-Man 2* and *Ocean's Twelve*) and six in 2005 ([TVBEurope](https://www.tvbeurope.com/production-post/4k-digital-efilm-leads-feature-charge)). 🎬 A video says *Spider-Man 2* was the first film scanned and mastered in 4K, with its visual effects rendered in 2K ([video 11:57](https://youtu.be/yN0H_WfWOp4?t=717)). We did not find a second readable source for the 2K effects.
- ✅ Masters are huge. The 4K files of *Jarhead* (2005) took nearly 10 TB (same article). Two hours at 7,644 Mbps are 6.9 TB by our arithmetic. ⚠️ A video estimates 1.7 TB for *Blade Runner 2049* ([video 16:19](https://youtu.be/yN0H_WfWOp4?t=979)); that assumes a compressed ProRes file.
- ✅ The specification's own example gives 377 GB for a three-hour film at the highest cinema rate, sound included.
- ❌ "Christopher Nolan's films have no digital intermediate" ([video 28:23](https://youtu.be/yN0H_WfWOp4?t=1703)). It is true of the film prints of *Oppenheimer* (2023), made with chemistry alone. The digital cinema versions came from 8K scans, graded separately ([technical notes](https://in70mm.com/presents/1970_imax/2023_oppenheimer/format/index.htm), [8K Association](https://8kassociation.com/oppenheimer-scanned-in-8k/)).

</details>

## Native 4K or upscaled 2K?

If the master is 2K, a "4K" version is an **upscale**: a computer enlarges the picture and no new detail appears. The only way to get more is to go back to the negative, scan it again and rebuild the film. For a film shot digitally, the studio must rebuild it from the camera files, if they hold more than 2K.

**An upscale can still be the version to buy.** The 4K disc adds HDR, finer steps of brightness and far more data than the HD Blu-ray. Reviewers of *Mad Max: Fury Road* and *The Social Network*, both upscaled, found small gains in detail ("negligible" for the second) and clear gains in color and contrast ([AreaDVD](https://www.areadvd.de/reviews/mad-max-fury-road-ultra-hd-blu-ray/), in German; [Home Theater Forum](https://www.hometheaterforum.com/the-social-network-columbia-classics-vol-2-uhd-review/)).

Six well-known discs, checked in two places:

| Film | Master, according to 4KFilmDb | Score | Second source |
|---|---|---|---|
| [*Blade Runner 2049*](https://4kfilmdb.com/uhd-reference/disc/blade-runner-2049-2017.html) | Native 4K | 9.6 | Shot at 3.4K, finished in 4K ([What Hi-Fi?](https://www.whathifi.com/features/blade-runner-2049-4k-ultra-hd-blu-ray-review)) |
| [*The Fellowship of the Ring*](https://4kfilmdb.com/uhd-reference/disc/the-lord-of-the-rings-the-fellowship-of-the-ring-2001.html) | Upscaled 2K | 9.0 | ⚠️ **Disagrees:** negative scanned again in 4K, only the digital effects shots upscaled ([No Film School](https://nofilmschool.com/lord-of-the-rings-4k), [The FPS Review](https://www.thefpsreview.com/2020/11/29/the-lord-of-the-rings-trilogy-4k-set-gets-positive-reviews/)) |
| [*The Social Network*](https://4kfilmdb.com/uhd-reference/disc/the-social-network-2010.html) | Upscaled 2K | 8.4 | Agrees ([Home Theater Forum](https://www.hometheaterforum.com/the-social-network-columbia-classics-vol-2-uhd-review/)) |
| [*Prometheus*](https://4kfilmdb.com/uhd-reference/disc/prometheus-2012.html) | Upscaled 2K | 8.1 | Agrees ([High-Def Digest](https://ultrahd.highdefdigest.com/45774/prometheusultrahdbluray.html)) |
| [*Mad Max: Fury Road*](https://4kfilmdb.com/uhd-reference/disc/mad-max-fury-road-2015.html) | Upscaled 2K | 8.0 | Agrees ([High-Def Digest](https://ultrahd.highdefdigest.com/30655/madmaxfuryroadultrahdbluray.html), [AreaDVD](https://www.areadvd.de/reviews/mad-max-fury-road-ultra-hd-blu-ray/)) |
| *Big Fish* | Not listed | – | New 4K scan of the negative; the original DI was 2K ([Home Theater Forum](https://www.hometheaterforum.com/big-fish-uhd-review/)) |

Checked 2026-12-30.

❌ So the popular claim that *The Lord of the Rings* in 4K is just an enlarged 2K master ([video 26:15](https://youtu.be/yN0H_WfWOp4?t=1575)) does not match what was reported when the discs came out. ⚠️ Those reports may share one origin, the site *The Digital Bits*, and we found no statement from the studio. They describe a mix: new 4K scans for most of the picture, enlarged 2K for many effects shots.

<details markdown="1">
<summary>For experts: how far to trust 4KFilmDb</summary>

- **What it is.** An independent site run by one person, who describes themselves as an ISF-certified display calibrator. It lists 1,388 discs. It also offers a free, read-only [connector](https://4kfilmdb.com/connect/) that lets chat assistants look up a disc.
- **The score is an average of opinions**, not a measurement. It takes the video marks of up to seven review sites, at least two per disc, and converts them to a scale of 10. Discs confirmed as native 4K get 0.2 points more.
- **The average can hide a disagreement.** For *The Social Network* the marks run from 4 to 10. Look at the single marks on the disc's page.
- **The *Master* line has no source link**, and in at least one case above other reports contradict it. For a purchase that depends on it, check a review.
- **AI notes** give a source for each disc, and separate what the studio confirmed from what a reviewer reported.
- **Streaming figures** are measured by the same person with consumer equipment. The method is not described in detail, and part of the data is for paying members.
- ⚠️ A site often recommended for the same purpose, *Real or Fake 4K*, is no longer at its address: on 2026-12-30 it led to an unrelated site.

</details>

### How much resolution does film have?

About 4K for a good 35 mm negative; much less for the copies shown in cinemas.

✅ In published tests, a fine-grained 35 mm negative held details down to 0.006 mm. That makes about **4150 × 3110 "pixels"** on a Super 35 frame, 2060 × 1240 on Super 16, and 8750 × 3840 on 65 mm film ([Kiening, *4K+ Systems Theory Basics*](https://s3-eu-west-1.amazonaws.com/s3-euw1-ap-pe-ws4-cws-documents.ri-prod/9781138542204/VES-CompanionWebsite-Chp6-024kSystemsTheoryBasicsforMotionPictureImaging-REVISED-9June.pdf)). So a 4K version of a film shot on 35 mm makes sense, while a 4K version of a Super 16 film adds little beyond a better rendering of the grain. 💬

⚠️ This is a best case: slow film, a sharp lens, perfect focus. Fast film for night scenes, old lenses and optical effects hold less.

<details markdown="1">
<summary>For experts: why scans go beyond 4K, and what prints lose</summary>

- **Scan higher than you store.** The same study shows that a 4K scan of a 35 mm negative keeps usable contrast only up to about 3K, because the scanner itself softens the finest detail. It recommends scanning at 6K and reducing to 4K. An "8K scan" on a box can therefore be useful even on a 4K disc.
- **Each copy loses contrast in fine detail.** In the study's example, detail at 50 line pairs per millimeter falls from 33 % contrast on the negative to 11 % on the cinema print. The author calls this calculation idealized; real prints do worse.
- ❓ A SMPTE paper measured the whole chain up to the screen ([Baroncini, Mahler and Sintas, 2004](https://journal.smpte.org/periodicals/SMPTE%20Motion%20Imaging%20Journal/113/2-3/10/)). We could read only the abstract, which gives no figures.
- ⚠️ "Films are mastered in 2K because most cinema seats cannot tell 2K from 4K" ([video 14:07](https://youtu.be/yN0H_WfWOp4?t=847)). For a 12 m screen the same study calculates the opposite: more than half of the audience can see detail up to the limit of a 4K projector. ❓ Cost and 2K visual effects are the usual explanations; we found no study.
- The tests were done with ARRI cameras, scanners and recorders. A maker of film scanners gains from this conclusion.

</details>

### IMAX 70 mm

An IMAX negative has about **ten times** the area of a classic 35 mm frame, and three times that of ordinary 65 mm film ([drawn to scale](05-aspect-ratios.md#a-short-history-of-aspect-ratios)). More area means more detail and finer grain.

At home you see it scanned and reduced to 4K, like everything else. What remains is a very clean picture with little grain, and sometimes scenes that [fill the whole screen](05-aspect-ratios.md#imax-and-films-that-change-shape). 💬

<details markdown="1">
<summary>Claims about IMAX, checked</summary>

- ❌ "IMAX is four times the size of 35 mm" ([video 28:23](https://youtu.be/yN0H_WfWOp4?t=1703)). It is about ten times the Academy frame, or eight times the larger Super 35 frame. The smaller 70 mm format, with five perforations per frame, is the one that comes near four: 2.6 to 3.4 times.
- ❌ "Only four cinemas in the world project IMAX film" (same video, [28:55](https://youtu.be/yN0H_WfWOp4?t=1735)). *Oppenheimer* was shown that way in **30** cinemas ([CNBC](https://www.cnbc.com/2023/07/19/where-to-watch-oppenheimer-in-70mm-imax-.html)).

</details>

## When 4K is actually visible

It depends on the size of the screen and on where you sit. On a 65" TV, 4K starts to show more detail than HD somewhere between **4.0 and 2.6 m**, and more the closer you sit. Farther away you still get the other benefits of a 4K version: HDR and more data.

The table for every size, the formula and the studies are in [Room, distance and light](10-room-and-distance.md#when-4k-is-actually-visible).

## Remasters, grain and AI

**Grain is part of the picture.** Film is made of tiny crystals, different in every frame. That living texture carries the finest detail. If you remove it, faces turn to wax.

A new version can improve on the old one or damage it:

| Word | What it means | Good sign | Warning sign |
|---|---|---|---|
| **Restoration, new scan** | The negative was scanned and repaired | "4K scan of the original camera negative" | "From an existing master" |
| **Regrade** | Colors and contrast were set again, often for HDR | Approved by the director or the cinematographer | Strange tints that no earlier version had |
| **Noise reduction** (DNR) | Software smoothed the grain | "Grain intact", "filmic" | "Waxy", "smeared", "soft faces" |
| **AI upscale or enhancement** | Software guessed detail that was not in the source | Used on a few damaged shots | Odd faces in the background, hair like wire |

Some cases, to train your eye:

- ⚠️ ***Terminator 2*** (4K disc, 2017): grain reduced to a minimum, often smoothing the picture ([Home Theater Forum](https://www.hometheaterforum.com/terminator-2-judgement-day-uhd-review/)). On the same site, restoration expert Robert Harris answered "Upgrade from Blu-ray? No" ([review](https://www.hometheaterforum.com/words-terminator-2-4k-uhd-blu-ray/)). 💬
- ⚠️ ***Aliens*, *True Lies*, *The Abyss*** (2024): processed with machine-learning software, with visible errors on some background faces in the first two ([/Film](https://www.slashfilm.com/1735529/how-spot-ai-movies/)). 4KFilmDb averages: 7.6, 7.5 and 8.9.
- ***Titanic*** (2023): new 4K scans refined with the same kind of software, according to the list linked below. Average on the same site: 9.6, among the best.
- ***The Terminator*** (2024): a 2K master enlarged with AI, supervised by James Cameron. The reviewer still found it much better than earlier discs ([Home Theater Forum](https://www.hometheaterforum.com/the-terminator-uhd-review/)).
- ***Se7en*** (2025): AI used by David Fincher to sharpen some out-of-focus shots, not the whole film ([TheWrap](https://www.thewrap.com/david-fincher-uses-ai-to-enhance-se7en-4k-remaster/)).

So AI is a tool, and the result depends on how it is used. 4KFilmDb keeps a [list of processed discs](https://4kfilmdb.com/uhd-reference/ai-processed.html), 8 at the end of 2026, each with its source. ⚠️ A film missing from the list is not proven clean: nobody may have said so.

**On your TV,** turn off [noise reduction](../settings/settings-explained.md#picture-enhancements), or the TV will do the same damage.

<details markdown="1">
<summary>For experts: grain in streaming</summary>

- Grain is random, so it is the hardest thing to compress. ✅ Netflix therefore removes it before compression and lets your TV add a similar, artificial grain on top (*film grain synthesis*, with the AV1 codec). In its tests on about 300 titles this saved 36 % of the data at 1080p and above ([Netflix, 2025](https://netflixtechblog.com/av1-scale-film-grain-synthesis-the-awakening-ee09cfdff40b)). The figures are the company's own.
- The grain you see in such a stream has the look of the original, but not the same pattern. 💬 That is better than the smeared blocks of a weak stream, and further from the film than a good disc.
- Some noise reduction is a choice of the filmmakers. A reviewer noted it on *The Lord of the Rings*, whose remaster was supervised by Peter Jackson ([High Def Disc News](https://highdefdiscnews.com/2020/12/02/the-lord-of-the-rings-the-motion-picture-trilogy-4k-uhd-blu-ray-review/)).

</details>

## Compression: the real bottleneck

**Bitrate** is the amount of data per second, in megabits (Mbps). With the same kind of compression, more data means finer texture and fewer errors.

![Chart of picture data per second. Median 4K streams: Paramount+ 12, Disney+ 15, Netflix 16, Prime Video 19, HBO Max 21, Apple TV+ 26 megabits per second. Eleven HD Blu-ray versions range from 17 to 39, with a median of 35; thirteen 4K Blu-ray versions from 46 to 92, with a median of 78](../assets/charts/bitrates.svg)

Streams: medians published by [4KFilmDb](https://4kfilmdb.com/streaming-reference/). Discs: the figures listed in ten DVDBeaver reviews ([one of them](https://www.dvdbeaver.com/film11/4K_UHD_review_08/lone_star_4K_UHD.htm)), a small sample that we did not choose at random. Read on 2026-12-30.

| Version | Picture data per second | Two hours take about |
|---|---|---|
| Cinema file (DCP) | up to 250 Mbps ✅ | 225 GB |
| 4K Blu-ray | up to 100 Mbps; typical disc in our sample 78 | 70 GB |
| Kaleidescape (downloads, needs its own player) | 80 on average, [says the company](https://www.kaleidescape.com/compare/) | 72 GB |
| Sony Pictures Core, *Pure Stream* | 30 to 80, [says Sony](https://experience.sony-asia.com/my/tvhomecinema/exploredetail/210) | 27 to 72 GB |
| HD Blu-ray | typical disc in our sample 35 | 32 GB |
| 4K streaming | 12 to 26 depending on the service | 11 to 23 GB |

✅ The sizes are our arithmetic, picture only.

**What follows from this:**

- **Between services the differences are real but smaller** than between any of them and a disc. If a film is on two services, prefer the one higher up in the chart. 💬
- **A faster internet line does not help** once you have enough. Netflix asks for [15 Mbps for 4K](https://help.netflix.com/en/node/306); the service, not your line, decides the quality.
- **HD Blu-ray against 4K stream is a close match.** The disc has more data for a quarter of the pixels, but uses an older and less efficient kind of compression, 8 bits and no HDR.

<details markdown="1">
<summary>For experts: why megabits do not compare directly, and the numbers behind the table</summary>

- **Codecs differ.** ✅ In formal viewing tests HEVC (4K discs, most 4K streams) needed on average 59 % less data than AVC (most HD Blu-rays) for the same quality ([Tan and others](https://ieee-cas.org/media/video-quality-evaluation-methodology-and-verification-testing-hevc-compression-performance), abstract). JPEG 2000, used in cinemas, compresses each frame alone and needs far more.
- **Films differ.** ✅ In 2020 Netflix moved from fixed rates (8, 10, 12 and 16 Mbps) to rates chosen for each title: 8 Mbps on average for the best 4K version, from 1.8 for a simple cartoon to 17.2 for an action film ([Netflix](https://netflixtechblog.com/optimized-shot-based-encodes-for-4k-now-streaming-47b516b10bbb)). That was for SDR. For HDR the change was complete in 2023, and difficult films may exceed 16 Mbps ([Netflix](https://netflixtechblog.com/all-of-netflixs-hdr-video-streaming-is-now-dynamically-optimized-e9e0cb15f2ba)). A low number can therefore be a simple film.
- **A second measurement for Apple.** ✅ FlatpanelsHD's forum recorded averages of 26 and 29 Mbps, with peaks of 41, on two Apple TV+ titles in 2019 ([thread](https://www.flatpanelshd.com/flatforums/viewtopic.php?t=12779)). Apple's guide for developers suggests about 12 to 17 Mbps for 4K in SDR and 14 to 20 in HDR, at 30 fps ([HLS specification](https://developer.apple.com/documentation/http-live-streaming/hls-authoring-specification-for-apple-devices)), so its own service goes beyond it.
- **Several limits are quoted for the same disc.** The picture alone may use up to 100 Mbps. The Dolby guide linked above also names a lower limit of 50, without saying when it applies. The Blu-ray Disc Association advertises [108 Mbps on 66 GB discs and 128 on 100 GB discs](https://us.blu-raydisc.com/ultrahd-benefits/). ❓ Wikipedia gives reading speeds of 92, 123 or 144 Mbps for the disc itself. ⚠️ A video uses 144 as the bitrate of the film ([video 25:41](https://youtu.be/yN0H_WfWOp4?t=1541)); the picture cannot use more than 100.
- **Network ports.** ⚠️ "Streaming is held back by the 100 Mbps network ports of TVs" ([video 19:37](https://youtu.be/yN0H_WfWOp4?t=1177)). Not at 12 to 26 Mbps. It does matter for Sony's service: it asks for a 115 Mbps line for its best quality, and tells you to use Wi-Fi.
- **Data per pixel**, our calculation: HD Blu-ray 0.71 bits, 4K Blu-ray 0.39, a 16 Mbps stream 0.08. With HEVC's saving of 59 %, the HD disc is worth about 0.29, still more than three times the stream *per pixel*. The stream has four times the pixels.

</details>

## Chroma subsampling: 4:4:4, 4:2:2, 4:2:0

Your eye sees fine detail in brightness much better than in color. Video uses this: it stores the brightness of every pixel, and the color of small groups of pixels.

![Eight by eight pixels with a red shape on blue, in three versions. 4:4:4 keeps a color for each pixel, 4:2:2 for every two, 4:2:0 for every four. Brightness stays sharp in all three, while the color of the edge becomes mixed](../assets/charts/chroma.svg)

| Name | One color sample for | Data | Where |
|---|---|---|---|
| **4:4:4** | every pixel | 100 % | Cinema files, computers, games |
| **4:2:2** | 2 pixels side by side | 67 % | Cameras, TV production |
| **4:2:0** | a block of 4 pixels | 50 % | **All discs and streams for the home** |

✅ Our drawing; the three schemes are defined in [ITU-R BT.2020](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2020-2-201510-I!!PDF-E.pdf).

**What to do: nothing.** Almost all films reach you as 4:2:0, and no setting brings the missing samples back. On a 4K disc the color still has the resolution of HD. The choice between 4:4:4 and 4:2:2 in the menu of a player or box only decides which device fills in the gaps; leave it on *Auto*, or follow the page on [players](../settings/players.md#why-the-player-matters). It matters for text on a computer screen.

<details markdown="1">
<summary>For experts: names, evidence and a caveat</summary>

- The numbers describe a block 4 pixels wide and 2 high: 4 brightness samples per row, then the color samples in the first row and in the second.
- 4K Blu-ray is 4:2:0 with 10 bits; HD Blu-ray has 8 bits ([High-Def Digest](https://bluray.highdefdigest.com/news/show/everything-we-know-about-ultra-hd-bluray/26595)). ✅ In cinemas subsampling is forbidden ([DCI specification](https://documents.dcimovies.com/DCSS/release/1.5.1/)).
- Can you see it? In a 2019 test with 22 people and two HDR scenes, the viewers could not reliably tell 4:2:0 from 4:4:4 in motion; the difference appeared only in enlarged stills ([summary](https://daejeonchronicles.com/2023/09/04/420-indistinguishable-from-444/)). ⚠️ We read a summary, not the study, and it had no faces or landscapes.
- The figure averages the color of each block. Real encoders use better filters, so real edges are a little softer and less blocky.

</details>

## Banding is not a gamut problem

**Banding** is what you see when a smooth sky breaks into stripes. There are two causes:

1. **Too few steps.** The number of brightness steps depends on the **bit depth**.
2. **Too much compression.** To save data, the encoder flattens a soft gradient into a few plain areas.

![A dark gradient as wide as the screen, stored with 8 and with 10 bits. With 8 bits it has 12 shades, each about 350 pixels wide on a 4K screen; with 10 bits it has 45 shades, about 90 pixels wide](../assets/charts/bit-depth.svg)

✅ Our calculation with the video levels of [ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf).

| | 8 bits | 10 bits |
|---|---|---|
| Steps from black to white | 219 | 876 |
| Used by | HD Blu-ray, normal video | HDR, 4K Blu-ray, most 4K streams |

**What to do:** choose the HDR or 4K version, on disc if you can. If stripes still bother you, set the TV's [banding reduction](../settings/settings-explained.md#picture-enhancements) to its lowest level.

❌ A video blames the stripes in the orange scenes of *Blade Runner 2049* on the Rec.709 color range: the oranges in between "don't exist" ([video 18:31](https://youtu.be/yN0H_WfWOp4?t=1111)). The [gamut](03-color.md#gamut-which-colors) decides *which* colors are possible; bits and compression decide *how many steps* lie between two of them.

<details markdown="1">
<summary>For experts: steps, tests and two more corrections</summary>

- Video does not use all the codes. "256 levels" becomes 220 (16 to 235) with 8 bits, and "1024" becomes 877 (64 to 940) with 10.
- Dark scenes are the worst case. At 5 % of the signal, one 8-bit step is 23 % more light, one 10-bit step 6 % (our calculation, gamma 2.4).
- HDR spreads its codes over a much larger range of light, so it *needs* 10 bits. It is not automatically four times smoother than SDR.
- ✅ Banding escapes the usual quality measures. In a Netflix study, viewers found annoying stripes in videos that scored well on standard metrics; fine noise added on purpose (*dithering*) hides them ([Tandon and others, 2021](https://arxiv.org/abs/2102.00079)).
- ⚠️ The same video gives Rec.709 as 35 % of visible colors and DCI-P3 as 53 %. These figures are often repeated, but the areas on the usual CIE 1931 diagram do not give them: we calculate 33.5 % and 45.5 %, and 63.4 % for Rec.2020. The method is in [Color](03-color.md#gamut-which-colors). It also calls P3 a compression standard; it is a set of colors.
- 🎬 A film mastered in P3 and stored in a Rec.2020 file does not gain colors ([video 24:34](https://youtu.be/yN0H_WfWOp4?t=1474)). The same video says that *Spider-Man: Into the Spider-Verse* does use colors beyond P3 ([video 25:07](https://youtu.be/yN0H_WfWOp4?t=1507)).

</details>
