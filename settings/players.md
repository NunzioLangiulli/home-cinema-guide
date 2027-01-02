# Streaming boxes and players

> How to set the box or player that plays the film, so that the TV receives the right signal: apps, boxes, disc players, consoles, cables and subscriptions. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#reliability-labels).

## What to do

These settings are on the box or player, except the first. The picture settings stay [on the TV](tv-or-box.md).

| Setting | Set it to | Why |
|---|---|---|
| HDMI port on the TV | One with the [enhanced format](settings-explained.md#enhanced-hdmi-format) on | Without it, HDR may not work |
| Resolution | 4K, or Automatic | 4K films keep all their detail |
| Dynamic range | **Match the content**. If the box asks for a fixed format too, choose 4K SDR | SDR films stay SDR, HDR films switch to HDR |
| Frame rate | **Match the content** | Films arrive at 24 per second, without [judder](../wiki/02-frame-rate-and-motion.md#judder-and-stutter) |
| Color format | YCbCr, or Automatic | It avoids [wrong blacks](settings-explained.md#hdmi-black-level-range) |
| Sound | Automatic on a streaming box; *Bitstream* on a disc player | Surround and Atmos reach your [soundbar or receiver](../wiki/06-audio.md#practical-settings) |
| App and plan | The plan with 4K, and data use on High or Automatic | The cheaper plans often stop at 1080p |

Then play a film you know is in HDR. Your TV should show an HDR or Dolby Vision badge for a moment. If it doesn't, go to [Film in SDR, HD or stereo: the causes](#film-in-sdr-hd-or-stereo-the-causes). To try every format, one at a time, use the [test files](../wiki/16-test-files.md).

Jump to your device: [TV apps](#the-tvs-own-apps) · [Apple TV 4K](#apple-tv-4k) · [Google TV](#google-tv-streamer-and-chromecast) · [Fire TV](#amazon-fire-tv) · [NVIDIA Shield](#nvidia-shield) · [Roku](#roku) · [Disc players](#4k-blu-ray-players) · [PlayStation 5](#playstation-5) · [Xbox](#xbox-series-x-and-s) · [Computer](#computer) · [Sky and NOW](#sky-and-now)

Menu names come from official pages read on 2026-12-30, unless a label says otherwise. Updates move them often.

## Why the player matters

A film is a file with 24 pictures per second, in SDR (standard brightness) or HDR (high dynamic range). The player should hand it over as it is. Many boxes do something else: they stay fixed on one format, such as 60 Hz and HDR, and force every film into it.

![Diagram of a 24 frames per second SDR film going through a box. With matching on, the box sends 24 Hz SDR and the TV shows even motion in its SDR mode. With matching off, the box repeats frames and turns SDR into HDR, so motion is uneven and the TV uses its HDR mode](../assets/charts/signal-chain.svg)

Diagram: our own drawing. The effect on motion is measured in [Frame rate and motion](../wiki/02-frame-rate-and-motion.md#judder-and-stutter).

Two settings fix this. **Match frame rate** changes the refresh rate to suit the film. **Match dynamic range** switches between SDR and HDR. The screen may go black for a second or two at each change. That is normal.

Matching needs the app's help on some systems. If it works in one app and not in another, the app is probably the reason.

<details markdown="1">
<summary>For experts: which color format to send</summary>

- Films are stored as **4:2:0**: full detail for brightness, a quarter of the pixels for color ([how it works](../wiki/01-image-pipeline.md#chroma-subsampling-444-422-420)). Something has to rebuild the missing color, either the player or the TV.
- ✅ HDMI.org's [format table](https://www.hdmi.org/download/savefile?fileKey=Marketing%2Fformat-data-rate-tables-2021.pdf) lists 4:2:0 for 4K only from 48 Hz up. At 24 Hz a player sends 4:2:2 or 4:4:4.
- 4:2:2 carries up to 12 bits in the same space as 8. It is the most practical choice for HDR at 50 or 60 Hz over an 18 Gbps connection.
- 💬 The visible difference between these formats is small with films. Text and menus gain more. If the picture flickers or disappears, choose the lighter one.

</details>

## The TV's own apps

There is no HDMI cable and no box to set: the app runs on the TV itself. Check three things.

1. The **picture mode** in SDR and again in HDR, while a film plays. TVs [store them separately](settings-explained.md#picture-mode).
2. **HDR inside the app.** ✅ Netflix has its own switch, and says that some devices start with HDR off: open the menu, then *Get Help › Video › HDR On* ([Netflix](https://help.netflix.com/en/node/13444)).
3. **Sound output** set to pass the original signal, if you have a [soundbar or receiver](../wiki/06-audio.md#practical-settings).

## Apple TV 4K

*Settings › Video and Audio*. ✅ Names from Apple's guides for [video](https://support.apple.com/guide/tv/change-video-settings-atvb553e7afe/tvos) and [audio](https://support.apple.com/guide/tv/change-audio-settings-atvba773c3c9/tvos).

| Setting | Choose |
|---|---|
| **Format** | 4K SDR, 50 Hz in Europe and 60 Hz in North America |
| **Match Content › Match Dynamic Range** | On |
| **Match Content › Match Frame Rate** | On |
| **Match Content › Quick Media Switching** | On, if your TV supports it: it removes the black screen between frame rates |
| **HDMI Output** | YCbCr, which Apple prefers for most TVs |
| **Chroma** | 4:2:0 works with most TVs and cables; 4:4:4 if the picture stays stable |
| **Audio Format** | Auto, with Dolby Atmos on |
| **Continuous Audio Connection** | Off, if your receiver shows Atmos for everything or no longer spreads stereo over all the speakers |

💬 The 4K SDR base is not Apple's advice. It comes from [FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1796713766) (2026 review of the fourth generation) and from Audioholics ([video 07:23](https://youtu.be/e0i52I79NaU?t=443)). Menus and SDR films stay SDR, and HDR films still start in HDR. FlatpanelsHD suggests turning Match Dynamic Range off on cheaper LCD TVs, where HDR can look worse.

✅ Apple's box matches 24, 25, 30, 50 and 60 frames per second; 25 and 30 are sent as 50 and 60 Hz ([Apple](https://support.apple.com/en-us/102277)). FlatpanelsHD calls it the only box that matches in most video apps.

**Test the cable** with *Check HDMI Connection*, in the same menu. It takes two minutes ([Apple](https://support.apple.com/en-us/102339)).

**Atmos has a catch.** ✅ Apple sends it in a form that needs a lot of data and doesn't work over plain ARC. Connect the box straight to the soundbar or receiver, or use a TV and soundbar with eARC ([Apple](https://support.apple.com/en-us/102310)).

## Google TV Streamer and Chromecast

*All settings › Display & Sound*. ✅ Names from [Google](https://support.google.com/chromecast/answer/10117046?hl=en).

| Setting | Choose |
|---|---|
| **Resolution** | 4K at 50 or 60 Hz |
| **Dynamic range and color format** | HDR formats on; turn on *Match content* if SDR films look too saturated |
| **Match content frame rate** | On. Where the menu offers choices, *Seamless only* works only with TVs that switch without a gap; *Always* accepts a short black screen |
| **Advanced display settings › Format selection** | Automatic |
| **Surround sound** | Automatic |

✅ The app has to ask for the change. Android's own menu text says so ([Android source code](https://android.googlesource.com/platform/packages/apps/TvSettings/+/refs/heads/main/Settings/res/values/strings.xml)). In 2023 Netflix was the first big app to do it, while Disney+, Prime Video and Apple TV still didn't ([What Hi-Fi](https://www.whathifi.com/news/netflixs-latest-update-on-google-and-android-tvs-adds-this-highly-requested-picture-setting)). ❓ We found no newer list.

TVs with Google TV built in use the same system, but each brand can rename the menus.

### Formats of the Google TV Streamer

So that you know which results of our [test files](../wiki/16-test-files.md) are normal.

| | It should work | It is normal if it doesn't |
|---|---|---|
| **Video** | ✅ H.264, HEVC, VP9 and AV1, up to 4K at 60 ([Google's list for app makers](https://developers.google.com/cast/docs/media)) | VVC: Google doesn't list it |
| **HDR** | ✅ HDR10, HDR10+, HLG and Dolby Vision ([Google](https://support.google.com/chromecast/answer/3046409?hl=en)) | Formats that **your TV** lacks. LG TVs have no HDR10+; some TVs have no Dolby Vision |
| **Sound** | ✅ Dolby Digital, Dolby Digital Plus, Dolby Atmos ([Google](https://support.google.com/chromecast/answer/3046409?hl=en)) | TrueHD and every DTS as they are: Google doesn't list them. Kodi can decode them and send PCM; whether all the channels arrive is unverified ❓ |
| **Films at 24** | Even steps in [0.6a](../wiki/tests/0-start-here.md#t0-6a), with Kodi and *Adjust display refresh rate* on | Uneven steps in an app that doesn't ask for the change |

⚠️ **Atmos:** Google's [list for app makers](https://developers.google.com/cast/docs/media) adds *no passthrough*. What reaches a soundbar is something we have not verified ❓: play one of the [Atmos clips](../wiki/tests/other-clips.md#atmos-and-dtsx-clips) and read its display.

✅ With Android's usual method, a change of frequency needs both the setting and the app's request ([Android for developers](https://developer.android.com/media/optimize/performance/frame-rate)). So a clip that runs evenly in Kodi doesn't prove that every app does. Compare: start a film in the app and read the frequency on the TV's information screen.

❓ We have not tried this box ourselves. The table puts together what Google declares.

## Amazon Fire TV

*Settings › Display & Sounds › Display*.

| Setting | Choose |
|---|---|
| **Video Resolution** | Auto |
| **Match Original Frame Rate** | On |
| **Dynamic Range Settings** | Adaptive, so that SDR stays SDR |
| **Color Depth** | 10-bit or more, if the TV accepts it |

⚠️ These names come from a [Home Theater Forum review](https://www.hometheaterforum.com/amazon-fire-tv-stick-4k-max-review/) of 2021. We found no Amazon help page that explains them, so newer models may differ ❓. The reviewer also found that frame-rate matching had no effect in some apps.

✅ To see what the stick is really sending, open *Settings › Display & Sounds › Audio/Video Diagnostics*, where the device has it ([Amazon](https://www.amazon.com/gp/help/customer/display.html?nodeId=G8GNX2B27JG726AH)).

## NVIDIA Shield

*Settings › Device Preferences › Display & Sound*. ✅ Names from [NVIDIA](https://www.nvidia.com/en-us/shield/support/shield-tv-pro/).

| Setting | Choose |
|---|---|
| **Resolution** | A 4K mode marked *Dolby Vision Ready*, if the TV has Dolby Vision |
| **Dolby Vision** | Check it: these modes are not on by default |
| **Match frame rate (beta)** | Start the film, open *Quick Settings* and select it |
| **Advanced sound settings › Available formats** | Automatic; Manual only to remove a format your soundbar can't play |

⚠️ Frame-rate matching is a manual step. You repeat it for every film, and the box goes back to normal afterwards. NVIDIA lets you assign it to the menu button on the remote.

The Shield can pass Dolby TrueHD and DTS:X untouched to a receiver, which makes it popular for home video libraries.

## Roku

✅ By default a Roku sends everything at 60 per second. Turn on *Settings › System › Advanced system settings › Advanced display settings › Auto-adjust display refresh rate*. Roku says it doesn't work in some apps, and names Netflix and Hulu ([Roku](https://support.roku.com/article/change-the-refresh-rate), June 2026).

## 4K Blu-ray players

A disc player already sends films at 24 per second. Leave resolution, 24p, color and HDR on **Automatic**. Four settings deserve a look.

| | Panasonic UB820 and UB9000 | Sony X800M2 (the X700 has similar menus ❓) |
|---|---|---|
| Menu | *Setup › Player Settings › HDMI* | *Setup › Screen Settings* |
| **Dolby Vision** | *Dolby Vision Setting*: On | *Dolby Vision Output*: On for Dolby Vision discs, **Off** for everything else |
| **HDR10+** | *HDR10+ Setting*: On | Not needed for HDR10 |
| **Sound** | *Dolby Audio* and *DTS/DTS-HD*: Bitstream | *Digital Audio Output*: Auto |
| **Secondary audio** | *BD-Video Secondary Audio*: Off | *BD Secondary Audio*: Off |

**The Sony trap.** ✅ With *Dolby Vision Output* on, the player turns **everything** into Dolby Vision, even HD discs and SDR streams ([Sony](https://www.sony.co.uk/electronics/support/articles/00199921)). There is no automatic choice. With it off, a Dolby Vision disc plays in HDR10.

**Secondary audio** is the sound of menus and commentary pop-ups. The player has to mix it in, and to do that it removes Atmos and DTS:X. ✅ Both the [Panasonic manual](https://eww.pavc.panasonic.co.jp/bd/UB820/DP-UB820_EB_EN_TQBS0208-5.pdf) and the [Sony manual](https://www.richersounds.com/content/product_files/SonyUBPX800M2Manual.pdf) ask you to turn it off.

**Two HDMI sockets.** Use the main one for the TV and the audio one for an older receiver. On the Panasonic set *HDMI(AUDIO) Output Mode* to *Audio Only*, or the player will not send 4K and HDR.

**HDR Optimizer** (Panasonic). The player can fit very bright HDR10 films to your TV before sending them. Tell it your screen type in *HDR TV Type*. It works with HDR10 only. If your TV's own [tone mapping](settings-explained.md#hdr-tone-mapping) looks good, leave it off: one device should do the job, not two 💬.

**Other universal players.** The [Magnetar UDP800 manual](https://img.audiomania.ru/data/magnetar_udp_800.pdf) (copy on a shop's site) starts with *Automatic* for HDR, Dolby Vision and HDMI sound. ❓ We did not find a manual for Reavon players.

<details markdown="1">
<summary>For experts: TV-led and player-led Dolby Vision, and formats that exclude each other</summary>

- Dolby Vision has two routes. In the standard one, the **TV** adapts the film to its own screen (*TV-led*). In the low-latency one, the **player** does it, using the limits the TV declares (*player-led*).
- ✅ The Magnetar manual calls them *TV-dominated* and *Player-dominated*, and lets the player choose. Panasonic offers *Mode 1* for most screens and *Mode 2* for those that need a particular signal ([Panasonic](https://help.na.panasonic.com/answers/how-to-select-dolby-vision-modes-1-or-2/)).
- 💬 [HIFI.DE](https://hifi.de/ratgeber/dolby-vision-low-latency-51959) prefers TV-led, because the TV knows its own screen better. It names Sony TVs up to 2020 as the main users of the other route. We found no measurements. Leave it on Automatic, or on Mode 1.
- On the Panasonic, HDR10+ wins if a disc and the TV support both formats. Dolby Vision turns off the player's picture settings.
- *4K(50p/60p) Output* set to 4:4:4 needs an 18 Gbps cable. For films at 24p Panasonic asks for a cable of 5 m or less.

</details>

## PlayStation 5

*Settings › Screen and Video › Video Output*. ✅ Names from Sony's [video](https://www.playstation.com/en-us/support/hardware/ps5-4k-resolution-guide/) and [audio](https://www.playstation.com/en-us/support/hardware/ps5-change-audio-output/) pages.

| Setting | Choose |
|---|---|
| **Resolution** and **Video Transfer Rate** | Automatic; lower the rate to -1 or -2 if the screen flickers |
| **HDR** | *On When Supported*, not *Always On* |
| **Deep Color Output** and **RGB Range** | Automatic |
| **Sound › Audio Output › HDMI Device Type** | TV, soundbar or AV amplifier: what you really have |
| **Audio Format (Priority)** | Dolby Atmos, if the menu offers it ([Sony](https://www.sony.ca/en/electronics/support/televisions-projectors-lcd-tvs-android-/kd-43x85j/articles/00269743)) |

✅ The disc player has its own sound settings, which come first. Look for them while a disc is playing.

⚠️ Two limits. The PS5 is missing from HBO Max's [list of Dolby Vision devices](https://help.hbomax.com/it-it/Answer/Detail/000002523), and [TechRadar](https://www.techradar.com/news/ps5-has-a-better-4k-blu-ray-player-than-xbox-series-x) wrote in 2021 that only the Xbox had it. When *On When Supported* arrived in 2021, some apps ignored it ([What Hi-Fi](https://www.whathifi.com/news/ps5-firmware-update-includes-fix-for-hdr-output-issue)). ❓ We don't know how it behaves today.

For discs, HDTVTest used 4K 24 Hz test pictures when it compared the consoles in 2021 ([Tom's Guide](https://www.tomsguide.com/news/ps5-just-beat-the-xbox-series-x-in-this-4k-movie-face-off)). ❓ For streaming apps, Sony's pages don't mention 24 Hz.

## Xbox Series X and S

*Settings › General › TV & display options*.

| Setting | Choose |
|---|---|
| **4K TV details** | Read it first: green ticks show what your TV accepts |
| **Video modes** | Allow 4K, HDR10, Dolby Vision, **24 Hz** and 50 Hz |
| **Volume & audio output › HDMI audio** | *Bitstream out*, then *Dolby Atmos for home theater* or *DTS:X* |

✅ The path, 4K, HDR10 and sound are in Microsoft's [2020 guide](https://news.xbox.com/en-us/2020/11/06/is-your-tv-ready-to-power-your-dreams/). ⚠️ The names for 24 Hz, 50 Hz and Dolby Vision come from a [TFTCentral guide](https://tftcentral.co.uk/guides/guide-how-to-configure-the-xbox-series-x-for-use-with-a-desktop-monitor) of 2021, because Microsoft's support site could not be read by our tools.

*Auto HDR* adds HDR to old games. It doesn't concern films.

## Computer

The browser decides the quality.

| Service | What you get on a computer |
|---|---|
| Netflix | 4K in Edge or Chrome on Windows and in Safari on a Mac; other browsers stop at 1080p, Edge on a Mac at 720p ([Netflix](https://help.netflix.com/en/node/30081)) |
| Apple TV | 4K HDR in Safari on a Mac; 1080p in Chrome, Edge and Firefox ([Apple](https://support.apple.com/en-us/119599)) |
| Disney+ | 720p in any browser ([Disney+](https://help.disneyplus.com/article/disneyplus-video-quality)) |
| NOW (Italy) | 720p in stereo ([NOW](https://www.nowtv.it/assistenza/articolo/massima-qualita-di-streaming-dispositivo)) |

✅ In Windows, HDR video also needs *Settings › System › Display › HDR › HDR video streaming* on, and full screen in some cases ([Microsoft](https://support.microsoft.com/en-us/windows/hardware/display-graphics/stream-hdr-video-on-windows)). When a computer is connected to a TV, check the [HDMI black level](settings-explained.md#hdmi-black-level-range).

For films, a box or the TV's own app is usually simpler 💬.

## Sky and NOW

**Sky Stream and Sky Q (UK names).** ✅ Choose *2160p (UHD), 10-bit*. On Sky Stream it is under *Settings › Picture and sound › Picture format*, on Sky Q under *Settings › Setup › Audio visual › Picture resolution* ([Sky UK](https://www.sky.com/help/articles/setting-up-ultra-hd)). *Find it for me* tests what the TV accepts.

**In Italy.** ✅ 4K needs a Sky Q Black or Platinum with the dish, or a Sky Stream, plus the Ultra HD option. Sky Q without a dish and Sky Q Mini stop at HD ([Sky Italia](https://assistenza.sky.it/sky-q/guida-sky-q-4k)). Apps inside the box, such as Netflix, need their own 4K plan.

**Films on Sky boxes.** ❓ We found no frame-rate matching in the official pages. If a film looks jerky on the box, try the same service's app on the TV.

**NOW (Italy).** ✅ 4K needs the Premium option, a compatible TV, box or console and a film with the 4K badge. NOW Box and computers stop at 720p in stereo ([4K page](https://www.nowtv.it/assistenza/articolo/4k-uhd-su-now), [quality by device](https://www.nowtv.it/assistenza/articolo/massima-qualita-di-streaming-dispositivo)).

For other cable and satellite boxes, look for the same three settings: 4K output, HDR on automatic, and Dolby sound over HDMI.

## Cable and HDMI port

**The port.** Many TVs give full speed to some HDMI ports only, and keep it switched off until you turn it on. The names for each brand are in [Enhanced HDMI format](settings-explained.md#enhanced-hdmi-format). The port, the box and any receiver in between must also support **HDCP 2.2**, the copy protection for 4K. Netflix notes that it is often the port marked HDMI 1 ([Netflix](https://help.netflix.com/en/node/13444)).

**The cable.** You need one marked **Premium High Speed** (18 Gbps). An *Ultra High Speed* cable (48 Gbps) also works, but films don't need it.

![Bar chart of data on the HDMI cable. A 4K HDR film at 24 Hz needs 8.9 gigabits per second and 4K HDR at 50 or 60 Hz needs 17.8. A High Speed cable is made for 10.2, Premium High Speed for 18, Ultra High Speed for 48](../assets/charts/hdmi-bandwidth.svg)

Needs: our calculation from the standard 4K timings, for 4:2:2 color. Cables: [HDMI.org](https://www.hdmi.org/resource/cables).

| Cable name | Made for | Good for |
|---|---|---|
| High Speed | 10.2 Gbps | 1080p, 4K up to 30 Hz |
| **Premium High Speed** | 18 Gbps | 4K HDR up to 60 Hz: **every film, series and sports channel** |
| Ultra High Speed | 48 Gbps | 4K at 120 Hz and 8K, for games |

- ✅ Certified Premium and Ultra cables have a label with a code you can scan on the package ([Premium](https://www.hdmi.org/spec/premiumcable), [Ultra](https://www.hdmi.org/spec21sub/ultrahighspeedcable)). "HDMI 2.1 cable" on its own is not a certification name.
- ❌ "A better cable gives better colors." HDMI is digital. A cable that can't keep up shows sparkles, dropouts or a black screen, or the devices fall back to a lower format. It doesn't make the picture softer or paler.
- **Ultra96** is a newer class for 96 Gbps ([HDMI.org](https://www.hdmi.org/spec2sub/ultrahdmicables)). No film needs it.
- Shorter is safer. For long runs, buy a certified cable of that length.

<details markdown="1">
<summary>For experts: the arithmetic</summary>

- ✅ A 4K picture at 24 Hz takes 5,500 × 2,250 pixels with its hidden borders, so 297 million pixels per second. At 60 Hz it takes 4,400 × 2,250, so 594 million (timings in the [Linux kernel](https://android.googlesource.com/kernel/common/+/refs/heads/android-mainline/drivers/gpu/drm/drm_edid.c)).
- HDMI up to version 2.0 has three data channels and uses 10 bits to send 8. In 4:2:2, at up to 12 bits: 297 million × 3 × 10 = **8.91 Gbps**. At 50 or 60 Hz: **17.82 Gbps**.
- 10-bit 4:4:4 takes a quarter more: 11.14 Gbps at 24 Hz. At 60 Hz it would take 22.3, which is why a box drops to 4:2:2 or 4:2:0 for HDR menus.
- ✅ HDMI.org's [table](https://www.hdmi.org/download/savefile?fileKey=Marketing%2Fformat-data-rate-tables-2021.pdf) agrees: High Speed for 4K up to 30 Hz in 4:2:2, Premium for 4K up to 60 Hz in 4:2:2.
- A film alone would fit a High Speed cable. We still suggest Premium, because the menus and the switch back to 60 Hz need it.
- Streaming needs 15 to 25 Mbps, the cable 8,900. The player unpacks the compressed film, so the two figures have nothing to do with each other.

</details>

## Internet speed

| Service | Speed asked for 4K |
|---|---|
| Netflix | [15 Mbps](https://help.netflix.com/en/node/306) |
| YouTube | [20 Mbps](https://support.google.com/youtube/answer/78358?hl=en) |
| Apple TV | [25 Mbps](https://support.apple.com/en-us/119599) |
| Prime Video, for Dolby Vision (US page) | [25 Mbps](https://www.amazon.com/gp/help/customer/display.html?nodeId=TgOTJ3ON5Q3ftaI7ZF) |
| HBO Max | [25 Mbps, better 50](https://help.hbomax.com/it-it/Answer/Detail/000002523) |

**Aim for 25 Mbps free at the TV**, measured there and not next to the router. More speed than that doesn't improve the picture: each service has a [maximum of its own](../wiki/01-image-pipeline.md#compression).

**Wi-Fi or Ethernet?** Both are fine if the speed holds. A cable is steadier 💬. ✅ On Wi-Fi, Apple recommends the 5 or 6 GHz band for 4K ([Apple](https://support.apple.com/en-us/102339)).

**Data use.** Netflix has a setting that can limit quality. In a browser open *Account › Profiles › Playback settings* and choose *High* or *Auto*. High uses up to 7 GB per hour in 4K ([Netflix](https://help.netflix.com/en/node/87)), about 16 Mbps. Disney+ has one on each device, under *App Settings* ([Disney+](https://help.disneyplus.com/en-GB/article/disneyplus-managing-data-usage)).

## Plans with 4K, HDR and Atmos

Checked on 2026-12-30. Plans change often and differ by country: follow the link before you pay. We leave prices out.

| Service | Plan with 4K, HDR and Atmos | Other plans | Source |
|---|---|---|---|
| **Netflix** | Premium | 1080p | ✅ [Plans](https://help.netflix.com/en/node/24926), [Atmos](https://help.netflix.com/en/node/64066) |
| **Disney+** (Italy) | Premium, with the limits below | 1080p, 5.1 sound | ✅ [Plans](https://help.disneyplus.com/it/article/disneyplus-it-it-price) |
| **HBO Max** (Italy) | Premium | 1080p | ✅ [Plans](https://help.hbomax.com/it-it/Answer/Detail/000002547), [4K and HDR](https://help.hbomax.com/it-it/Answer/Detail/000002523) |
| **Prime Video** (US) | Prime Video Ultra for 4K and Atmos | HD, with Dolby Vision on some titles | ✅ [Ultra](https://www.amazon.com/gp/help/customer/display.html?nodeId=TY4VVa4DCmK331KhLS). ❓ Italy: we found no official page |
| **Paramount+** | Premium | 1080p | ⚠️ [Formats](https://support.paramountplus.com/s/article/PI-premium-video-and-audio-formats?language=en_US), read only as a search excerpt |
| **Apple TV** | 4K on films and series that show the badge | ❓ we found no page on plan limits | [Apple](https://support.apple.com/en-us/119599) |
| **NOW** (Italy) | Premium option, for 4K. HDR is not mentioned | 1080p or 720p | ✅ [NOW](https://www.nowtv.it/assistenza/articolo/4k-uhd-su-now) |
| **Sky** (Italy) | Ultra HD option | HD | ✅ [Sky](https://assistenza.sky.it/sky-q/guida-sky-q-4k) |

The plan is only the first condition. The film, the app, the device and the cable must support the format too.

**Disney+ in Europe is a special case.** ⚠️ In 2026 a patent dispute with InterDigital took Dolby Vision, and on many devices 4K and HDR too, away from subscribers in eleven EU countries: Austria, Belgium, Denmark, Finland, France, Germany, Italy, the Netherlands, Portugal, Romania and Sweden ([FlatpanelsHD, October 2026](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1792580357)). 4K has been coming back since August and HDR10 since October, but only on devices that can play another video format, VP9.

At the end of October [FlatpanelsHD](https://www.flatpanelshd.com/news.php?id=1793333433) reported that Dolby Vision was still missing in these countries, that Apple TV 4K and NVIDIA Shield had no 4K, and that Samsung and Panasonic TVs were not on the list. ❓ We found no later report, and the court case goes on. Disney's [Italian page](https://help.disneyplus.com/it/article/disneyplus-it-it-video-quality) lists the devices with 4K, many of them with HDR: Google TV and Android TV, Fire TV, Hisense from 2019, LG from 2020, Sky Glass and Stream, PlayStation 5. (FlatpanelsHD had counted consoles out.)

If you pay for Premium in one of these countries, check your device on that page. The TV's own app may give you 4K where the box doesn't.

## Film in SDR, HD or stereo: the causes

Start from the top. The first rows are the most common causes.

| What you see | Likely cause | What to do |
|---|---|---|
| No 4K or HDR badge on the film's page | The plan, the film, the TV or the box doesn't have it | Check the [plan](#plans-with-4k-hdr-and-atmos). Try a title you know: Netflix suggests *Our Planet* for HDR |
| Badge there, but the TV stays in SDR | HDMI port without the enhanced format | Turn it [on for that port](settings-explained.md#enhanced-hdmi-format), then restart the box |
| HDR works in one app only | HDR off inside the app | Netflix: *Get Help › Video › HDR On* |
| 4K refused, or a message about HDCP | An old receiver, port or adapter in the chain | Connect the box straight to the TV to test. If that works, the device in between is the problem |
| Soft picture for the first seconds | Streaming starts low and climbs | Wait a minute. If it stays soft, test the speed at the TV and the app's data setting |
| HD on a computer | Browser limit | Use [the right browser](#computer), or the TV's app |
| **Everything** is in HDR, and SDR films look too vivid | The box is fixed on HDR | Turn on [match dynamic range](#why-the-player-matters) |
| Films move in small jerks | The box is fixed at 50 or 60 Hz | Turn on match frame rate; see [judder](../wiki/02-frame-rate-and-motion.md#judder-and-stutter) |
| Gray blacks, or no detail in the dark | Player and TV disagree on the black level | Choose YCbCr or Automatic, then check the [HDMI black level](settings-explained.md#hdmi-black-level-range) |
| Sparkles, flicker, black screen | Cable too slow, too long or damaged | Use a [Premium High Speed cable](#cable-and-hdmi-port), or lower the format to 4:2:0 |
| Stereo instead of 5.1 | Stereo track chosen, or output set to PCM or stereo | Pick the track marked *5.1* or *Atmos* in the film's audio menu; set the output to Automatic ([Netflix](https://help.netflix.com/en/node/14163)) |
| 5.1 instead of Atmos | Plan, ARC, or secondary audio on a disc player | Check the plan; use [eARC](../wiki/06-audio.md#hdmi-arc-earc-or-optical) with an Apple TV 4K or discs; turn [secondary audio](#4k-blu-ray-players) off |

**One test for everything:** start a 4K HDR film, then press the info button on the TV remote. Most TVs show the resolution, the HDR format and sometimes the refresh rate they receive. You want 2160p, HDR or Dolby Vision, and 24 Hz.
