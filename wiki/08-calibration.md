# Calibration

> How to bring a TV closer to the reference: first by eye with test patterns, then with a phone, then with a meter. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## In short

Start at the top and stop when you are happy. Most of the improvement comes from the first levels. 💬

| Level | You need | What it fixes | What it cannot do |
|---|---|---|---|
| 0. **Menus** | The [quick start](../QUICK-START.md): 15 min, free | Most of the picture: mode, motion, color temperature | White stays as the factory left it |
| 1. **Patterns and your eyes** | [Our test patterns](#by-eye-patterns-for-black-level-and-sharpness) on a USB stick: 30 min, free | Black, white level, sharpness, cut-off edges | The color of white: [your eyes cannot judge it](03-color.md#why-the-eye-cant-judge-white) |
| 2. **Phone camera** (our advice for most people) | [An iPhone app](#the-tv-calibrator-app-iphone) or [the maker's tool](#other-phone-based-options): one evening, free | White balance, step by step | Lab precision. Check the result, and undo it if it looks worse |
| 3. **Colorimeter** | [A meter](#for-enthusiasts-who-want-to-measure), from about $260, and free software: several evenings | White balance, gamma and colors, with numbers | It takes practice |
| 4. **Professional** | [A calibrator](#professional-calibration) with reference instruments: prices vary a lot | Everything your TV allows | The limits of the panel |

Three rules hold at every level:

1. Choose the picture mode first (Filmmaker Mode or Cinema) and **write down every value** before you change it.
2. Let the TV run for an hour before you measure.
3. Do not copy white balance numbers from another TV, even of the same model.

## What calibrating means

You show the TV a signal you know, such as a mid gray. You measure the light that comes out. You adjust until the two agree. Then you repeat, for grays from black to white and for the main colors.

| What is adjusted | Target | Where in the menu |
|---|---|---|
| **White balance** (grayscale): every gray must be neutral | [D65](03-color.md#white-why-d65) | *Gain* and *offset* (2 points), then 10 or 20 points |
| **Gamma**: how fast grays climb from black to white | BT.1886 or 2.2 for normal video, [PQ](04-hdr.md#the-curves) for HDR | Gamma, sometimes 10 or 20 points |
| **Colors**: red, green, blue, cyan, magenta, yellow | [The film's gamut](03-color.md#gamut-which-colors) | Color management (CMS): hue, saturation, luminance |

Start with the 2-point controls. **Offset** (also *bias* or *cut*) acts mostly on dark grays. **Gain** changes all grays by the same share, so you use it for the bright ones. There is one of each for red, green and blue.

![Line chart. Raising the offset by 1 percent adds 26 percent more light to a signal of 10 percent but only 2 percent to white. Raising the gain by 2 percent adds 5 percent everywhere](../assets/charts/white-balance-controls.svg)

✅ Our calculation with gamma 2.4, for gain +2 % and offset +1 % of the signal. The size of one step differs between TVs. Because each control also touches the other end a little, you go back and forth two or three times.

🎬 An explainer video shows the 2-point controls ([video 24:57](https://youtu.be/Ki1QMLMkt0A?t=1497)) and the logic of calibration ([video 27:36](https://youtu.be/Ki1QMLMkt0A?t=1656)).

### How big an error can you see

Color errors are given in **ΔE** ("delta E"): the distance between the color you should get and the one you do. Zero is perfect.

| ΔE | What it means | Source |
|---|---|---|
| 1 | The smallest difference that may be visible, in the most critical conditions | ✅ [ITU-R BT.2124](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2124-0-201901-I!!PDF-E.pdf) |
| Below 3 | "May be an acceptable level of accuracy" for a professional reference display | ✅ [ITU-R BT.2124, Annex 4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2124-0-201901-I!!PDF-E.pdf) |
| 5 and more | Many viewers may notice, above all in grays and skin | 💬 A rule of thumb among reviewers |

And this is how a wrong white translates into ΔE:

| White of the TV | ΔE 2000 | ΔE ITP |
|---|---|---|
| 6200 K | 2.8 | 3.0 |
| **D65 (about 6500 K)** | **0** | **0** |
| 7000 K | 3.9 | 4.2 |
| 7500 K | 6.8 | 7.8 |
| 9300 K | 12.9 | 17.4 |

✅ Our calculation, for a white of 100 nits on the daylight curve. The 9300 K row shows why a "cool" picture mode is a much bigger error than those calibration usually corrects.

<details markdown="1">
<summary>For experts: which ΔE, and what a single number hides</summary>

- **ΔE 2000** (CIEDE2000) was made for surface colors and is still what most TV reviews and programs show. **ΔE ITP** (BT.2124) was made for HDR and wide gamut. Its scale is set so that 1 is a just noticeable difference for an observer in the most critical state of adaptation. The ITU warns that it may therefore overstate the visible difference.
- The two scales are similar for small errors of white, as the table shows, but not in general. Never compare a ΔE 2000 with a ΔE ITP.
- An **average** can hide one bad color. Look at the maximum too, and check whether the program includes errors of brightness in the grayscale figure.
- We checked our CIEDE2000 code against published test pairs, and our ΔE ITP code against the example in BT.2124.

</details>

## By-eye patterns for black level and sharpness

Black level, white level and sharpness can be set by eye. You only have to say whether you see a bar or not. We made five patterns for this, free to use and share (CC BY-SA 4.0).

**[Download all the patterns (ZIP)](../assets/patterns/home-cinema-patterns.zip)**, or one at a time. Use the video, and the picture only if the video does not play.

They are also in the larger **[test pack](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)**, together with files for HDR, codecs, motion and sound ([what is in it](16-test-files.md)).

| Pattern | What it sets | Video | Picture |
|---|---|---|---|
| 1. Black level | *Black level* ([other names](#1-black-level)) | [MP4](../assets/patterns/1-black-level.mp4) | [PNG](../assets/patterns/1-black-level.png) |
| 2. White level | *Contrast* | [MP4](../assets/patterns/2-white-level.mp4) | [PNG](../assets/patterns/2-white-level.png) |
| 3. Sharpness | *Sharpness* and *Picture size* | [MP4](../assets/patterns/3-sharpness.mp4) | [PNG](../assets/patterns/3-sharpness.png) |
| 4. Gray steps | A check of everything | [MP4](../assets/patterns/4-gray-steps.mp4) | [PNG](../assets/patterns/4-gray-steps.png) |
| 5. Shape | Aspect ratio | [MP4](../assets/patterns/5-shape.mp4) | [PNG](../assets/patterns/5-shape.png) |

### Put them on your TV

1. Copy the files to a USB stick, plug it into the TV and open the TV's media player. On an Android TV or box you can also [send them to its memory over Wi-Fi](16-test-files.md#put-the-files-on-the-tv-or-box).
2. Play the video. It lasts three minutes: set the player to repeat if you need longer.
3. **Check the picture mode.** The player may use its own one. Pick the mode you use for films.
4. Set the room as you watch films: lights low or off.
5. Adjust while the pattern is on the screen.
6. If your TV keeps separate settings for each input, copy the values to the other inputs. The player or box you watch films with is the best place to test, if it can open the files.

**Before you trust what you see, do four checks:**

- [ ] The picture mode is the one you use for films.
- [ ] In pattern 3, the outer white line is visible on all four sides.
- [ ] In pattern 3, the 1-pixel lines are separate lines and not flat gray.
- [ ] In pattern 1, the bars −2 and −1 appear when you raise the black level. If they never do, use the 2 % bar.

**No USB stick? A quick check only.** Open this address in the TV's web browser: **[nunziolangiulli.github.io/home-cinema-guide/tv](https://nunziolangiulli.github.io/home-cinema-guide/tv/)**. It shows the same videos in full screen, with large buttons for the remote. Type it once, then save it as a favorite.

⚠️ **Don't use it as your reference.** A TV's browser may use its own picture mode, cut off the bars below black, scale the picture or change its colors. The four checks tell you whether it does. If the stick gives another result, trust the stick. ❓ We have not tried the page on a real TV.

⚠️ These patterns are for normal video (SDR). They do not switch the TV to HDR.

### 1. Black level

Black should be as dark as your TV can make it, with the first shadows still visible.

![Three versions of the black level pattern. Too low, the bars up to 3 percent are lost. Right, only the two bars below black disappear. Too high, black turns gray and all the bars appear](../assets/charts/black-level.svg)

✅ Our calculation. The bars are drawn much brighter here than on a TV. The rule comes from [ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf), Annex 3.

**Find the right control first.** Its classic name is *Brightness*, and the pattern on the screen gives both names. On many recent TVs *Brightness* is something else: the light of the panel. Don't touch that one here.

| Brand, recent TVs | Control for the black level |
|---|---|
| LG, Sony, Panasonic, Philips, TCL | *Black level* |
| Samsung | *Shadow Detail* |
| Hisense, and many older TVs | *Brightness* |

More in [names by brand](../settings/names-by-brand.md). Write down the starting value: on most TVs it is already right or very close. 💬

⚠️ Samsung's *Shadow Detail* lifts the shadows and does not move black itself, so step 2 may show nothing. Leave it at 0 if you can see the 2 % bar.

1. Play pattern 1. All the bars go out for one second every four: the blinking helps you find the faint ones.
2. Raise the *black level* until you see the two bars **below black** (marked −2 and −1).
3. Lower it until those two just disappear.
4. Check that the **2 %** bar is still visible. The 1 % bar is very faint, and you may not see it.

**With the picture instead of the video:** a photo has no bars below black. Lower the *black level* until the 2 % bar disappears, then raise it until you can just see it. This can hide the 1 % bar, a small loss: it is why the video is the better test.

If the bars below black never appear, the TV or the player cuts them off. That is not a fault: use the rule for the picture. If the 5 % bar stays invisible, check the [HDMI black level](../settings/settings-explained.md#hdmi-black-level-range).

### 2. White level

1. Play pattern 2.
2. Every bar up to **98 %** must be visible. 99 % is hard to see even on a good TV.
3. If a bar melts into the white, lower *Contrast* until it comes back.
4. If all of them are visible, leave *Contrast* where it is.

Watch the color as well. On some TVs a *Contrast* that is too high gives the grays near white a pink or other tint ([AVS HD 709 manual](https://www.w6rz.net/avshd709/Patterns-Manual.pdf)).

### 3. Sharpness and cut-off edges

The *Sharpness* control does not find more detail in the film. Above its neutral point it draws a dark and a light line along every edge.

![A gray edge from 25 to 75 percent, neutral and with too much sharpness. The filter makes one side dip to 8 percent and the other rise to 92 percent, which looks like an outline](../assets/charts/sharpening.svg)

✅ Our calculation with a common sharpening filter (unsharp mask). TVs use their own filters, so the exact shape differs.

1. Play pattern 3. **First look at the edges of the screen.** You should see the outermost white line on all four sides. If one is missing, the TV enlarges the picture: set *Picture size* to *Just Scan* on an LG, *16:9 Standard* or *Fit to screen* on a Samsung, *Original* on a Philips.
2. Raise *Sharpness* a lot, to learn what the outlines look like.
3. Lower it until no light or dark outline follows the squares, rings and lines.
4. Stop before the 1-pixel lines turn soft. If your brand's [neutral value](../settings/settings-explained.md#sharpness) is known, use it as a starting point.

If the 1-pixel lines look like flat gray, or show waves, the picture is being scaled. Check the picture size, and use the video rather than the photo.

### 4 and 5. Check the result

- **Gray steps:** all eleven steps must differ, and all must look gray. The two ramps should climb without jumps. The lower ramp covers only the shadows, from 0 to 25 %. Note where you first see light, then turn the TV's contrast enhancers on, one at a time. If that point moves right, the enhancer hides shadow detail. If the left end turns gray, it lifts black.
- **Shape:** the circle must be as tall as it is wide. The lines show where the [black bars](05-aspect-ratios.md) of 1.85:1 and 2.39:1 films and of 4:3 material begin.

<details markdown="1">
<summary>For experts: the codes in the files, and how they compare with the ITU pattern</summary>

- **Videos:** HEVC Main, 8 bit, 3840 × 2160, 24 fps, BT.709, limited range. Black is code 16 and white 235. The page for the TV's browser plays H.264 copies with the same codes.
- **Black pattern:** −2 % is code 12, −1 % is 14, then 18, 20, 23, 25 and 27 for 1 to 5 %. ✅ The PLUGE signal in BT.814-4 uses 12, 16 and 20 in 8 bit, so our −2 % and 2 % bars are its two stripes. Annex 3 says to set black so that the darker stripe just disappears while the brighter one stays visible, in the viewing conditions of BT.500 or BT.2035.
- **What differs from BT.814-4:** we add bars between and above the two stripes, we use numbers and text, and the bars blink. The layout and the higher-level patch are not those of the standard, so do not use this file to line up a studio monitor.
- **White pattern:** 224, 226, 228, 231 and 233 for 95 to 99 %. We stop at white. The AVS HD 709 manual suggests keeping the codes above 235 visible too, if it costs you nothing.
- **Pictures:** PNG files are full range, 0 to 255. Code 0 is black and nothing can be lower. The TV's photo viewer converts them, and may scale them, so the video is the better test.
- **How faint is 1 %?** ✅ With gamma 2.4, a perfect black and white at 100 nits, the 1 % bar is 0.0013 nits, 2 % is 0.007 and 5 % is 0.08. On an LCD with black at 0.05 nits, BT.1886 puts 1 % at 0.08 and 2 % at 0.12 nits, because the curve starts from the panel's own black. This is our calculation from [ITU-R BT.1886](https://www.itu.int/rec/R-REC-BT.1886).
- **Formats:** ✅ Sony lists only JPEG and HEIF for [photos](https://helpguide.sony.net/tv/maep1/v1/en/contents/TP1001675650.html) on its BRAVIA TVs, and HEVC at 3840 × 2160 for [videos](https://helpguide.sony.net/tv/maep1/v1/en/contents/TP1001675652.html). LG lists the same kind of [video](https://webostv.developer.lge.com/develop/specifications/video-audio-50) for webOS 5. ❓ We have not tried the files on every brand.

</details>

### Other patterns

| Pattern | Cost | Good for |
|---|---|---|
| [AVS HD 709](https://www.w6rz.net/) | Free, HD | A full set for black, white, sharpness and colors, with a [clear manual](https://www.w6rz.net/avshd709/Patterns-Manual.pdf) |
| [Spears & Munsil Ultra HD Benchmark](https://spearsandmunsil.com/) | Paid disc | 4K and HDR, on an [Ultra HD Blu-ray player](https://spearsandmunsil.com/3rd-edition-faq/) only |
| Two patterns in a YouTube video | Free | Quick checks without a USB stick, [below](#the-same-checks-on-youtube) |

### The same checks on YouTube

🎬 The explainer video *This TV setting is ruining your movies* (2026) shows one pattern for sharpness and one for black level. Play it **in the TV's own YouTube app** and pause.

| Way to open it | Steps |
|---|---|
| **Cast from your phone** (keeps the timestamp) | Open a timestamp link below in the phone's YouTube app, tap the Cast icon and pick your TV. If the TV is not listed, open YouTube on the TV and use *Settings → Add a device*. |
| **Search on the TV** | Search **`Slidebean This TV setting is ruining your movies`** (channel *Slidebean*, 25 Nov 2026, 34:04), skip to the minute below and pause |
| **Direct link** | [youtu.be/Ki1QMLMkt0A](https://youtu.be/Ki1QMLMkt0A) |

Set the quality to **2160p (4K)** first. The patterns stay for a few seconds only, so pause as soon as they appear.

| Pattern | What it shows | How to use it |
|---|---|---|
| **Sharpness**, [video 20:02](https://youtu.be/Ki1QMLMkt0A?t=1202) | Lines 1 to 4 pixels wide; black and white squares; thin lines on gray | Lower *Sharpness* until the 1-pixel lines turn soft, then raise it until they are just crisp. Stop if an outline appears along the edges. |
| **Black level**, [video 23:17](https://youtu.be/Ki1QMLMkt0A?t=1397) | Squares from 1 to 10 % on black; two shadow ramps from 0 to about 25 % | Lower the *black level* until 1 % disappears, then raise it until 2 % is barely visible. Use the ramps to judge the TV's contrast enhancers. |

⚠️ Two limits. YouTube compresses the picture, which softens the finest lines, so the sharpness you find may be slightly too high. The black pattern has no bars below black, so hiding the 1 % square loses the very first shadow step. Both are small errors, fine for a quick check. If 0 % and 1 % never separate, check the [HDMI black level](../settings/settings-explained.md#hdmi-black-level-range). On an LCD the background stays slightly gray at every setting: that is the backlight.

## Why a phone camera is the right idea

Your eyes adapt to any white, so they cannot tell you whether the TV is at D65. Something has to measure it. Most people will never buy a colorimeter, but they already own a phone.

**For most people we recommend a phone.** It is free, it takes an evening, and it measures the one thing you cannot judge yourself. Its precision depends on the phone, the app and the panel, so treat the result as a proposal and check it.

A camera does not see like an eye. Its red, green and blue filters are made for photos, and each panel type has its own mix of light. A good app therefore needs a **correction for each phone model and each panel type**, made next to a real meter. 🎬 The developers of one app show how they did it ([video 28:39](https://youtu.be/Ki1QMLMkt0A?t=1719)).

What independent sources found. The three studies were not made on TVs:

| For | Against |
|---|---|
| ✅ A camera corrected once, for that exact device, is far more accurate than one relying on the data stored in its photos ([Nixon and others, 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7098568/)) | ✅ In a study of three phones used as light meters, the mismatch between camera and eye alone gave an error of about 17 % at best ([Sensors, 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11548313/)). That is about brightness, which matters less than color balance here |
| 💬 A reviewer found an iPhone calibration of a computer monitor hard to tell from one made with a colorimeter, but published no measurements ([PetaPixel, 2023](https://petapixel.com/2023/06/06/truhu-review-a-simple-way-to-calibrate-monitors-with-a-smartphone/)) | ✅ The color a phone reads changed with the angle, even within 10 degrees of straight ([UCL, 2025](https://doi.org/10.2352/CIC.2025.33.1.32)) |
| ✅ On an LG C9, Apple's phone tool cut the average error from 3.5 to 1.94 ([AFTVnews on HDTVTest's measurements](https://www.aftvnews.com/apple-tvs-new-screen-calibration-feature-can-make-the-color-accuracy-and-image-quality-worse/)) | ✅ On a Samsung S90C, Samsung's tool raised the white error from 3 to 5 or almost 12, depending on the phone ([Wybierz.tv](https://www.choose.tv/au/youtube/smart-calibration-of-samsung-tv-in-smart-things_ACX)) |

![Bars of measured color error. On an LG C9 a phone tool lowered it from 3.5 to 1.94 and a professional to 0.78. On a Samsung S90C a phone tool raised the error of white from 3 to 5 with an iPhone and to almost 12 with a Galaxy S23](../assets/charts/phone-tests.svg)

Sources: HDTVTest's 2021 measurements as reported by [AFTVnews](https://www.aftvnews.com/apple-tvs-new-screen-calibration-feature-can-make-the-color-accuracy-and-image-quality-worse/), and [Wybierz.tv](https://www.choose.tv/au/youtube/smart-calibration-of-samsung-tv-in-smart-things_ACX). Both testers also calibrate TVs for a living: Wybierz.tv belongs to a [calibration company](https://skalibrujtv.pl/). The LG was the best result of Apple's tool: on a Sony X900H it made color worse. Neither tested the app described below. ❓ We found no independent measurement of that app, and no study of phone cameras on TVs.

## The TV Calibrator app (iPhone)

A free app, made by the channel Slidebean. The phone's camera is the sensor. The app never connects to the TV: it tells you which control to move and which way, and you use the remote.

What the developer states ([FAQ](https://slidebean.com/tv-calibrator-support), [App Store](https://apps.apple.com/us/app/tv-calibrator/id6835119341), checked 2026-12-30):

- **Phones:** iPhone with iOS 18 or later. Some models have a correction made next to a professional colorimeter. The others use a standard one, and the app marks their readings as approximate.
- **Accuracy:** readings "get you close, not lab-exact" ([app's page](https://slidebean.com/tv-calibrator)).
- **Order:** grays and white first, then 10 or 20 points if you like, then colors ([video 28:08](https://youtu.be/Ki1QMLMkt0A?t=1688)). Since version 1.2 colors are optional, because most of the improvement comes from white balance.
- **Brands:** LG, Samsung, Sony, TCL, Hisense, Panasonic, Philips, Vizio, Toshiba, Sharp, Roku.
- **Privacy:** no account, no ads, no tracking.

⚠️ The app is young. On 2026-12-30 it had 2.8 stars out of 5 in the US App Store, from only 25 ratings. Some users wrote that the readings did not follow the controls.

### TV Calibrator test patterns (free)

From the [app's page](https://slidebean.com/tv-calibrator#tvc-patterns), links checked on 2026-12-30. Start with SDR, then HDR10, then the format your TV supports.

| Format | Where | Contents |
|---|---|---|
| SDR | [YouTube playlist](https://www.youtube.com/playlist?list=PLImwyUdmQDUg), in the TV's YouTube app | 15 clips: quick check, point finder (it shows which grays each control acts on), white, grays from 20 to 80 %, six colors |
| HDR10 | [YouTube playlist](https://www.youtube.com/playlist?list=PLecJgdTPOhGY) | 14 clips: quick check, point finder, grays from 35 to 70 %, six colors |
| HDR10+ | [ZIP, about 62 MB](https://pub-ab81a5ce91624340aceebc8f8f644e48.r2.dev/TV-Calibrator-HDR10plus-Patterns.zip) | For Samsung and other HDR10+ TVs, from USB or a media player |
| Dolby Vision | [ZIP, about 68 MB](https://pub-ab81a5ce91624340aceebc8f8f644e48.r2.dev/TV-Calibrator-Dolby-Vision-Patterns.zip) | For LG, Sony and other Dolby Vision TVs, from USB or a media player |

These are for the app: grays and colors to measure. For black level, white level and sharpness use [the patterns above](#by-eye-patterns-for-black-level-and-sharpness).

### Getting the most out of it

1. Do the [quick start](../QUICK-START.md) and the by-eye patterns first.
2. Let the TV run for an hour, and make the room dark.
3. Put the phone on a stand, **15 to 30 cm** from the screen, pointed straight at the center. Start each video from the beginning.
4. **Choose the right panel type** in the app. This matters more than anything else ([why](#what-the-source-code-tells-us)).
5. Write down your values, then do the **2-point white balance**. Go on to 10 or 20 points and colors only if the app shows clear errors.
6. Measure again at the end. If the numbers jump around, stop and restore the old values.
7. Watch a film you know, with skin and gray clouds or concrete. Give your eyes a few minutes. If it looks tinted after that, go back.
8. SDR, HDR10 and Dolby Vision have separate settings on most TVs: repeat for the ones you use.

### What the source code tells us

We read version 1.1 on 2026-12-30 and did not run it. The App Store already had version 1.2, whose code was not public that day.

✅ The code is public at [github.com/slidebean/tv-calibrator](https://github.com/slidebean/tv-calibrator), under CC BY-NC 4.0: reuse with credit, not commercially.

- **How it measures.** It reads unprocessed (RAW) data from the center of the picture, with focus and sensitivity (ISO) locked, so that only the shutter time changes. Then it applies a correction made for that phone against a Calibrite Display Plus HL colorimeter ([HOW-IT-WORKS](https://github.com/slidebean/tv-calibrator/blob/main/docs/HOW-IT-WORKS.md)).
- **How accurate it is.** The published corrections report an average ΔE of 0.85 for the iPhone 15 Pro and 0.95 for the iPhone 18 Pro. ⚠️ That is on the same three TVs used to make them: an LG C5 OLED, one Mini-LED and one micro RGB. No error is published for any other TV.
- **Which panels it knows.** OLED of the LG type (WOLED), quantum-dot LCD and Mini-LED, and RGB backlights. There is no specific correction for QD-OLED or for ordinary LCD TVs. A comment in the code shows what the wrong type can do: with a correction made on a Mini-LED TV, an iPhone read a micro RGB TV about 11 ΔE off.
- **Its own margin of error.** When phone and panel both have a correction, the app gives a margin of about 1 to 2.5 ΔE. In all the other cases it says that differences under about 3 ΔE may not be real. So stop when you are close: chasing the last point is chasing noise.
- **Which phones.** The code has corrections for two models. The notes of version 1.2 add the iPhone 13, 17 and 17 Pro. The others use the one of the iPhone 18 Pro, and the app calls their readings approximate.

### Known limits

- **Camera and panel.** The correction works best on panels like those it was made on. The same is true of [professional colorimeters](#for-enthusiasts-who-want-to-measure), which also need one correction per technology.
- **YouTube patterns.** Compression can shift levels and colors slightly. That is fine for white balance, and the downloadable files avoid it.
- **Android.** The app is for iPhone only. ❓ We found no equivalent for Android with a published method. On Samsung TVs there is the maker's own tool, below.

## Other phone-based options

**Samsung Smart Calibration** (in the SmartThings app) adjusts the TV by itself, using a Galaxy phone or an iPhone.

- ✅ It works on Samsung TVs from 2022 to 2026. *Basic* takes 15 to 30 seconds, *Professional* about 5 to 8 minutes on some models. The phone goes 1 to 3 cm from the screen. The result is saved as a new mode, *Movie (Calibrated)*, and can be reset ([Samsung](https://www.samsung.com/au/support/tv-audio-video/how-to-use-smart-calibration-on-your-samsung-tv/)).
- ✅ The only independent test we found is negative. Wybierz.tv tried six combinations of TV and phone on a QN85B, an S90C and a QN92C. None came out better than Filmmaker Mode, though the results did beat the factory *Standard* mode. The phones were an iPhone 13 Pro and a Galaxy S23. On the QN92C the real error was up to 13 while the app reported 1 to 2 ([Wybierz.tv](https://www.choose.tv/au/youtube/smart-calibration-of-samsung-tv-in-smart-things_ACX)).
- 💬 Our advice: start from Filmmaker Mode. If you try the tool, compare *Movie (Calibrated)* with Filmmaker Mode on a film you know, and keep the calibrated mode only if it is clearly better. ❓ Newer TVs and app versions may do better; we found no test.

**Apple TV Color Balance** (2021) uses an iPhone with Face ID. It corrects the signal that leaves the **Apple TV box**, not the TV, and does not work in Dolby Vision ([MacRumors](https://www.macrumors.com/how-to/use-apple-tv-iphone-color-balance-feature/)).

- ✅ Results were mixed. In HDTVTest's measurements it helped an LG C9, helped a Samsung Q80T but made it bluish, and made a Sony X900H and a studio monitor worse. From a poor *Standard* mode it improved all three TVs, but added visible bands in smooth areas ([AFTVnews](https://www.aftvnews.com/apple-tvs-new-screen-calibration-feature-can-make-the-color-accuracy-and-image-quality-worse/), [MacRumors](https://www.macrumors.com/2021/05/18/apple-tv-color-balance-quality-colors-worse), [Engadget](https://www.engadget.com/apple-tv-color-balance-calibration-tests-101007281.html)).
- Do not use it on a TV that is already calibrated. An accurate mode on the TV is a better fix than a correction in the box.
- ❓ Apple's [current guide](https://support.apple.com/guide/tv/calibrate-video-and-audio-atvb228b7711/tvos) describes only *Zoom and Overscan* and *Color Bars*. We could not check on a device whether Color Balance is still there.

## For enthusiasts who want to measure

A **colorimeter** is a small sensor you hang on the screen. Software shows a series of patterns, reads the sensor and draws the errors. You correct them in the TV's menu.

| You need | Options (prices checked 2026-12-30) |
|---|---|
| Colorimeter | [Calibrite Display Plus HL](https://calibrite.com/us/product/display-plus-hl/), up to 10,000 nits: list price $339, on sale at $259. Older i1Display Pro models work too |
| Free software | [HCFR](https://github.com/arthur-liberman/hcfr-code) for Windows, made for projectors and screens used for video; last release January 2022. An unofficial [macOS version](https://github.com/tocinillo/hcfr-macos) was updated in November 2026. [DisplayCAL](https://github.com/eoyilmaz/displaycal-py3), in its community version, is active, and made mainly for computer screens |
| Paid software | [Calman Home](https://store.portrait.com/consumer-software.html): $249 for one TV brand (LG, Panasonic, Samsung, Sony or Philips). On supported TVs it [makes the corrections by itself](https://www.portrait.com/calman-home/). [ColourSpace](https://lightillusion.com/colourspace.html): home licenses, price only when you order |
| Patterns | Files on USB, a pattern generator, or the generator built into some TVs. Avoid YouTube for measuring |
| A guide | [RTINGS: how to calibrate](https://www.rtings.com/tv/learn/how-to-calibrate-your-tv). ⚠️ Free login needed on 2026-12-30 |

⚠️ An explainer video says the cheapest software costs about $1000 ([video 26:00](https://youtu.be/Ki1QMLMkt0A?t=1560)). Free programs exist, and a brand license costs $249.

**Before you measure:**

1. **Warm up for an hour.** ✅ In one maker's test an LCD needed over 50 minutes to become stable, and an LED-lit LCD 70 ([Portrait Displays](https://www.portrait.com/resource-center/display-warm-up-rates/)).
2. **Turn off what moves:** energy saving, light sensor, dynamic contrast and dynamic tone mapping.
3. **Use a small patch**, about 10 % of the screen, on black. A full white screen makes an OLED [dim itself](https://tftcentral.co.uk/articles/oled-dimming-confusion-apl-abl-asbl-tpc-and-gsr-explained), and you would be measuring the limiter.
4. **Choose the correction for your panel type** in the software.
5. Measure first, change second. If the average is already below 3, you may have nothing to gain.

<details markdown="1">
<summary>For experts: why a colorimeter needs a correction</summary>

- ✅ A colorimeter looks through colored filters that only approximate the eye's response. The error depends on the spectrum of the panel, and it grows with wide-gamut screens ([ArgyllCMS](https://www.argyllcms.com/doc/WideGamutColmters.html)). A spectrometer measures the spectrum itself, so it does not need this correction.
- **Two kinds of correction.** A *matrix* (CCMX) is made by measuring one screen with both instruments, and is right for that pair. A *spectral sample* (CCSS, or EDR in the makers' software) holds the spectrum of a panel type and works with any colorimeter whose filter curves are stored inside. You can make either with [ccxxmake](https://www.argyllcms.com/doc/ccxxmake.html).
- **Professionals profile the colorimeter** against a spectrometer on the very TV they calibrate ([Light Illusion](https://lightillusion.com/probe_matching.html)). Wybierz.tv does so even with a reference colorimeter.
- **Equal numbers may not look equal.** ✅ In a study with 50 observers, an OLED matched to an LCD with the standard CIE 1931 functions looked yellow-green next to it ([Wu and others, 2021](https://doi.org/10.1364/OE.418675)). This is why some calibrators aim OLEDs at a slightly different white. Portrait Displays gives x 0.3067, y 0.318 instead of 0.3127, 0.329 ([method](https://www.portrait.com/resource-center/white-oled-rgb-oled-perceptual-matching/)). ⚠️ This is a choice, not part of the video standards. If you do not compare two screens side by side, plain D65 is fine.
- **WOLED panels** add a white subpixel, so red, green and blue do not simply add up. A model built on that assumption fails on them ([Ashraf and others, 2023](https://www.cl.cam.ac.uk/~rkm38/pdfs/ashraf2023_oled_calibration.pdf)).

</details>

### HDR: what you can and cannot calibrate

Do SDR first. In HDR you usually correct white balance and stop there.

- The TV compresses highlights with its own [tone mapping](04-hdr.md#tone-mapping), and most TVs do not let you turn it off. A correction in the upper part then fights with that processing ([Light Illusion](https://lightillusion.com/hdr_calibration.html)).
- The HDR target (Rec.2020, up to 10,000 nits) is beyond any TV. You check that the curve follows PQ up to the point where your TV starts to compress.
- Dolby Vision has its own procedure, which depends on the maker. The older one used one reference file per TV model. It was dropped because two TVs of the same model differ too much ([Light Illusion](https://lightillusion.com/hdr_calibration.html)). That is also the best argument against copying settings.

## Professional calibration

A professional brings a reference colorimeter, a spectrometer to correct it, and experience with your brand's menus. **ISF** and **THX** are the two certificates you will meet most often.

| Where | Price seen on 2026-12-30 | What you get |
|---|---|---|
| Canada, [independent calibrator](https://movideocalibrations.schedulista.com/) | $395 (ISF), $495 to $595 (THX); currency not stated | One TV, SDR and HDR |
| USA, [Sound & Vision](https://www.soundandvision.com/content/calibrate-your-tv) | "Seldom less than $300 a few years ago" | A journalist's estimate, not a price list |
| Italy, [MediaWorld](https://www.mediaworld.it/it/service/calibrazione-tv) | €89.99 in the store, €129.99 to €139.99 at home | A store service |
| France, [Darty](https://leclaireur.fnac.com/article/676590-coupe-du-monde-comment-calibrer-votre-tv-chez-darty/) | €99 | Some OLED models only |

⚠️ A €90 store service and a $500 visit are not the same job. Ask three things: which meter and software they use, whether they do HDR and Dolby Vision, and whether you get a report with measurements **before and after**.

💬 It makes sense for an expensive TV in a dark room. On an entry-level TV the money is better spent on the next TV or on sound. Recent high-end TVs are often already accurate in their best mode ([Tom's Guide](https://www.tomsguide.com/tvs/is-a-professional-tv-calibration-worth-it-read-this-first)).

## How often to repeat it

- **A new TV:** use it for a few weeks before you measure, so that it settles 💬 ([Sound & Vision](https://www.soundandvision.com/content/calibrate-your-tv)).
- **By eye (level 1):** repeat after a firmware update, a reset, or if something looks wrong. Updates can change a picture mode. 💬
- **By meter or phone:** once a year is plenty for a home. 💬 The same article says settings may no longer be spot-on after a few months, and that there is no need to worry about it.
- **Keep a photo of your settings.** A reset then costs you five minutes.

❓ We found no published long-term measurements of color drift on current TVs.

## Recommended order

1. Basic settings ([quick start](../QUICK-START.md)).
2. [Black, white and sharpness](#by-eye-patterns-for-black-level-and-sharpness) with the patterns.
3. 2-point white balance, with a phone or a meter.
4. 10 or 20 points and gamma, if the readings show errors.
5. Colors (CMS), only with readings, and only if the errors are obvious.
6. The same for HDR10 and Dolby Vision, as far as your TV allows.
7. A film you know, a few minutes for your eyes, and a photo of the final settings.
