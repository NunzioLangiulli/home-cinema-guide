# 0 · Settings in ten steps

> Keep this page open while you play the folder `0-start-here`, from top to bottom. Each video has its number at the top left. Find the same number here, or scan the QR code on the screen. The labels are explained in the [README](../../README.md#reliability-labels).

## What to do

1. Choose the **picture mode you use for films**, and dim the lights.
2. Play the files **in order**: each step relies on the ones before. Count on about half an hour.
3. Read the screen: *LOOK* says where, *GOOD* what you should find, *IF NOT* what to change first.
4. Change **one thing at a time**, then look again. Use the TV's own remote for the TV's settings: its menu opens on top of the video.
5. With a streaming box, do all ten steps through the box: you test box, cable and TV together. [TV or box](../../settings/tv-or-box.md) says which setting is where.

| Step | Test | The question |
|---|---|---|
| 1 | [0.1](#t0-1) | Does normal video stay normal? |
| 2 | [0.2](#t0-2) | Is HDR shown as HDR? |
| 3 | [0.3](#t0-3) | Does every pixel reach the screen? |
| 4 | [0.4](#t0-4) | Is black black, with the shadows still visible? |
| 5 | [0.5](#t0-5) | Do you lose detail in the white? |
| 6 | [0.6a](#t0-6a) · [0.6b](#t0-6b) | Do films and series move evenly? |
| 7 | [0.7](#t0-7) | Does the TV erase the grain of the film? |
| 8 | [0.8](#t0-8) | Does the TV change the picture by itself? |
| 9 | [0.9](#t0-9) | Is local dimming at the right level? |
| 10 | [0.10a](#t0-10a) · [0.10b](#t0-10b) | Does surround arrive, and with its full range? |

<a id="t0-1"></a>

## 0.1 · Normal video (SDR)

**File:** [01-sdr-no-badge](../../assets/test-pack/0-start-here/01-sdr-no-badge.mp4) · 1 minute 30 seconds · tests the box

![Colored patches, a scale of grays and the word SDR](../../assets/test-stills/0-1.webp)

**The question.** Most films, series and channels are normal video, called [SDR](../00-glossary.md). Does the box send them as they are?

| What you see | What it means, and what to do |
|---|---|
| **No logo** when this video starts, but **one when 0.2 starts** | Right. The TV uses its settings for normal video |
| **An HDR or Dolby Vision logo** here | The box turns everything into HDR. **On the box:** turn on *Match content* for the dynamic range, or choose SDR as the normal output |
| **No logo in either** | The TV shows the logo only when the signal changes. A box that always sends HDR showed it when you turned it on: same remedy as above. If 0.2 says *NOT HDR*, solve that first |
| A logo only when you use the TV's own player | The TV imitates HDR. **On the TV:** turn off *SDR to HDR*, *HDR effect* or a similar name |

**A second sign:** the picture menu of the TV. For HDR it offers other picture modes than for normal video. On LG TVs of 2020, for example, the two *Expert* modes exist only for normal video.

**Why it matters.** When a box converts SDR to HDR, it guesses how bright everything should be. White can look dull or too strong, and the TV uses the wrong set of settings: what you adjust for films no longer applies. Details: [Match frame rate and dynamic range](../../settings/settings-explained.md#match-frame-rate-and-dynamic-range).

<details markdown="1">
<summary>For experts: how it is made</summary>

H.264, 8 bits, 1080p, BT.709, with the tags of normal video and no HDR data. Nothing in the file can switch a TV to HDR: if a logo appears, the box or the TV added it. The patches and the grays have no role in the answer; they only show that the video is running.

</details>

<a id="t0-2"></a>

## 0.2 · HDR, on or off

**File:** [02-hdr-on](../../assets/test-pack/0-start-here/02-hdr-on.mp4) · 1 minute 30 seconds · tests box, cable and TV

![Above, HDR works: you read HDR ON in dark letters on a gray box. Below, it does not: you read NOT HDR in light letters](../../assets/test-stills/0-2.webp)

**The question.** This file is HDR10, the basic form of HDR. Does your TV show it as HDR, or does it take it for a normal video?

| What you see | What it means, and what to do |
|---|---|
| **HDR ON**, and the TV showed its HDR logo | Right. HDR10 works |
| **NOT HDR**, and everything looks gray and pale | The TV receives the HDR film but reads it with the rules of normal video. **On the TV:** turn on the [enhanced HDMI format](../../settings/settings-explained.md#enhanced-hdmi-format) for that port (*HDMI Ultra HD Deep Colour* on LG), then restart the box. **On the box:** allow HDR. **In the player:** try Just Player or Kodi |
| **HDR ON**, but **no logo** | You may have missed it, or the TV was already in HDR: see [0.1](#t0-1). Otherwise the box or player has turned HDR into normal video. Colors are right, but highlights are no brighter than in any other film. **On the TV:** [enhanced HDMI format](../../settings/settings-explained.md#enhanced-hdmi-format) on, or the box may not offer HDR at all. **On the box:** allow the HDR formats. **In the player:** try another one |
| **Both words**, or hard to say | The same: a conversion on the way. Look at the logo to be sure |
| A faint trace of the other word | Normal. Only the word that you read easily counts |

**HDR or HDR10?** They are the same thing here. *HDR* is the name of the family, and HDR10 is its basic member: when a TV writes just *HDR*, it is nearly always HDR10. So no test can tell them apart. The number 10 stands for the 10 bits of the signal, which is another question: [2.2](2-hdr.md#t2-2). All the names: [HDR or HDR10](2-hdr.md#hdr-or-hdr10).

**Why it matters.** An HDR film uses a different [curve](../04-hdr.md#the-curves) between signal and light. Read with the old curve, it looks washed out and dark: one of the most common faults with a new box.

**To improve it,** first check the TV alone: play the file from a USB stick. If it says *HDR ON* there and *NOT HDR* through the box, the fault is in the box, the cable or the HDMI port. The path, step by step: [Film in SDR, HD or stereo](../../settings/players.md#film-in-sdr-hd-or-stereo-the-causes).

<details markdown="1">
<summary>For experts: how the two words work</summary>

- The gray box is a chessboard of black and 100 nits, in squares of 2 pixels. From the sofa your eye sees their average light: 50 nits.
- **NOT HDR** is written in an even gray of 50 nits. If the TV uses the PQ curve of HDR, letters and chessboard give the same light, and the words vanish. With the curve of normal video (gamma 2.4) the letters are 42 % brighter than the chessboard, and you read them.
- **HDR ON** does the opposite. Its gray matches the chessboard with the curve of normal video (within 3 % from gamma 2.2 to 2.4), and has only half its light with PQ.
- A player that converts HDR to SDR keeps the PQ values of the dark and middle tones, so *HDR ON* stays. By our calculation, two common conversions make it 35 to 40 % darker than the box, with *NOT HDR* 13 to 19 % brighter: that is why both may show.
- The video is HEVC, 10 bits, stored without loss: compression would blur the chessboard.
- From close up you see the single squares, and the eye no longer averages them. That is why the screen says *from your sofa*.

</details>

<a id="t0-3"></a>

## 0.3 · Every pixel of 4K

**File:** [03-pixel-exact-2160p](../../assets/test-pack/0-start-here/03-pixel-exact-2160p.mp4) · 2 minutes · tests box and TV

![Above, the picture is exact: you read 4K OK. Below, it was scaled: you read NOT 4K](../../assets/test-stills/0-3.webp)

**The question.** A 4K picture has 3,840 × 2,160 pixels, like your TV. Does each one reach its own place, or does something redraw the picture on the way?

| What you see, from the sofa | What it means, and what to do |
|---|---|
| **4K OK** | Right. Nothing is scaled, cut or sharpened |
| **NOT 4K** | Something redraws the picture. **On the box:** resolution at 2160p (4K). **On the TV:** picture size on *Just Scan*, *Original* or *Fit* ([overscan](../../settings/settings-explained.md#overscan-and-aspect)), then lower [Sharpness](../../settings/settings-explained.md#sharpness) |
| **Waves or stripes** in the gray box | The picture is slightly enlarged, to hide the edges: again *Just Scan* |
| A faint trace of the other word | Normal. Judge from the sofa, not from close up |
| A Full HD TV | It will always say *NOT 4K*. Skip this step |

**Why it matters.** Every redrawing softens the picture a little, and *Sharpness* adds outlines that were not filmed. It is a small loss on a film and a clear one on menus and subtitles. Whether you can see 4K at all depends on [distance](../10-room-and-distance.md#distance-and-4k).

**To improve it,** change one thing and look again: first the resolution of the box, then the picture size, then *Sharpness*. If nothing helps, play the file with the TV's own player. Some boxes draw the apps at 1080p and only the film at 4K: what counts is this video, not the menus.

<details markdown="1">
<summary>For experts: how the two words work</summary>

- The box is a chessboard of single pixels, at 20 % and 75 % of the signal. Your eye averages their *light*.
- **NOT 4K** is written in the one gray that gives the same average light (for a gamma of 2.3, between the usual 2.2 and 2.4): on an exact picture it vanishes.
- Scaling averages the *signal* instead of the light. The chessboard turns into an even gray of 47.5 %, a third darker. Now *NOT 4K* is about 50 % brighter than the box, and *4K OK*, which is written in that same 47.5 % gray, vanishes.
- H.264, 8 bits, almost without loss. It tests luma only: chroma has half the resolution in every film ([why](../01-image-pipeline.md#chroma-subsampling-444-422-420)).

</details>

<a id="t0-4"></a>

## 0.4 · Black level

**File:** [04-black-words](../../assets/test-pack/0-start-here/04-black-words.mp4) · 3 minutes · tests box and TV

![Above, a right black level: 2 and 4 percent can just be read. Below, too high: black is gray and BLACK TOO HIGH appears. Drawn brighter than on a TV](../../assets/test-stills/0-4.webp)

*Drawn brighter than on a TV, to make the words visible here.*

**The question.** Is black as dark as your TV can make it, without swallowing the first shadows?

| What you see, in a dark room | What it means, and what to do |
|---|---|
| **4 %**, maybe **2 %** too, and nothing below | Right |
| **4 % is missing** | Shadows are crushed: dark scenes lose detail. **On the TV:** raise the black level until *4 %* shows |
| **BLACK TOO HIGH** | Black is gray, and the whole picture loses depth. **On the TV:** lower the black level until the words go out |
| **All words missing**, or a washed-out picture | Box and TV disagree about the range of the signal. **On the TV:** set the [HDMI black level](../../settings/settings-explained.md#hdmi-black-level-range) to *Auto* first. **On the box:** color format on automatic |

**Which control.** The black level has different names: *Brightness* on older TVs and on Hisense, *Black level* on recent LG, Sony, Panasonic, Philips and TCL, *Shadow Detail* on Samsung. It is never the light of the panel ([names by brand](../../settings/names-by-brand.md)). On LG TVs of 2020 the item *Black Level* is the HDMI one, and the black level is *Brightness*.

**Why it matters.** Films spend much of their time in these first few percent. Set too low, faces in the dark vanish. Set too high, black becomes gray and the picture looks flat. How it works: [Brightness](../../settings/settings-explained.md#brightness-black-point).

- **BLACK TOO HIGH never appears, whatever you do?** Some boxes cut the signal below black. Lower the black level until *2 %* disappears, then go back one step.
- **On an LCD** black always looks a little gray in the dark. That is the panel, not a setting ([why](../09-tv-panels.md#black-contrast-and-halos)).
- **Want to be finer?** [1.1](1-basics.md#t1-1) has a bar for each percent.

<details markdown="1">
<summary>For experts: how it is made</summary>

In video, black is code 16 and white 235. The words *2 %* and *4 %* have codes 20 and 25. *BLACK TOO HIGH* has code 5, which is *below* black: a well set TV shows it exactly as dark as its surroundings. The idea is that of the PLUGE signal of studios ([ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf)). H.264, 8 bits, almost without loss.

</details>

<a id="t0-5"></a>

## 0.5 · White level

**File:** [05-white-words](../../assets/test-pack/0-start-here/05-white-words.mp4) · 3 minutes · tests box and TV

![Above, all three words 92, 95 and 98 percent can be read in the white. Below, only 92 percent is left. Drawn with more contrast than on a TV](../../assets/test-stills/0-5.webp)

*Drawn with more contrast than on a TV: there the words are fainter.*

**The question.** Do you still see differences in the brightest parts, such as clouds, snow and a white shirt?

| What you see | What it means, and what to do |
|---|---|
| **92 %, 95 % and 98 %** | Right. *98 %* is always faint |
| **98 % is missing** | The TV cuts the last step before white. **On the TV:** lower [Contrast](../../settings/settings-explained.md#contrast) a little until it comes back |
| **Two or three are missing** | The range of the signal is wrong: first the [HDMI black level](../../settings/settings-explained.md#hdmi-black-level-range) on *Auto*, **on the TV**. Then *Contrast* |
| They come back only with a very low *Contrast* | An enhancer is at work: turn off *Dynamic contrast* ([0.8](#t0-8)) and try again |

**Why it matters.** Detail that melts into the white is lost for good: no other setting brings it back. But don't go lower than needed, because *Contrast* also sets how bright the picture is.

**To improve it,** lower *Contrast* in small steps and stop as soon as the word shows. Then look at [0.4](#t0-4) again: on some TVs the two controls affect each other.

<details markdown="1">
<summary>For experts: how it is made</summary>

White is code 235. The words have codes 217, 224 and 231, that is 92, 95 and 98 % of the signal. H.264, 8 bits, almost without loss. Codes above 235 are not tested here: films rarely use them, and a TV that cuts them loses little. 💬

</details>

<a id="t0-6a"></a>

## 0.6a · Film motion, 24 pictures a second

**File:** [06a-pan-24](../../assets/test-pack/0-start-here/06a-pan-24.mp4) · 3 minutes · tests box, player and TV

![A street at dusk with lamp posts, which slides slowly to the left](../../assets/test-stills/0-6a.webp)

**The question.** Films have 24 pictures a second. Does each one stay on the screen for the same time?

| What you see, following a lamp post | What it means, and what to do |
|---|---|
| **Small steps, all equal** | Right. The steps are part of film: 24 pictures a second are few |
| **Uneven steps**, as if limping | The box sends 60 Hz and repeats the pictures 3 and 2 times in turn. **On the box:** *Match content frame rate* on *Always*. **In the player:** *Auto frame rate matching* (Just Player), *Match display refresh rate* (VLC), *Adjust display refresh rate* (Kodi). **On the TV:** *Real Cinema* or *Film mode* on |
| **As smooth as live TV** | The TV invents pictures in between. **On the TV:** turn off [motion smoothing](../../settings/settings-explained.md#motion-smoothing) |
| **Two small hitches a second** | The box sends 50 Hz. Again the frame rate match |
| **A sudden jump** now and then | Pictures get lost: copy the file into the memory of the box |

**Not sure which one you have?** Play [4.8](4-motion.md#t4-8): it shows five faults one after the other, each with its remedy.

**Why it matters.** Uneven steps are the most common reason why a film looks *jerky* on an expensive TV. All the ways to fit 24 pictures into a TV: [How a TV shows 24 fps](../02-frame-rate-and-motion.md#how-a-tv-shows-24-fps).

**Still uneven, but the TV's information screen says 24 Hz?** Some panels always run at 50 or 60. Uneven steps, or two hitches a second, may then remain: there is nothing left to set. Then a little smoothing, at the lowest level, can be the lesser evil. 💬

<details markdown="1">
<summary>For experts: how it is made</summary>

A street drawn by our script moves 288 pixels a second on a picture 1,920 wide: 12 pixels for each picture. It crosses the screen in 6.7 seconds, about the limit that film crews keep to avoid strobing. Each picture is blurred like a camera with a [180° shutter](../02-frame-rate-and-motion.md#shutter-angle-and-motion-blur). Under the street one cell lights for each picture: filmed in slow motion with a phone, they show how long each one stays. H.264, 1080p, 24.000 pictures a second. Measured in the finished file: every step is 12 pixels.

</details>

<a id="t0-6b"></a>

## 0.6b · European series, 25 pictures a second

**File:** [06b-pan-25](../../assets/test-pack/0-start-here/06b-pan-25.mp4) · 2 minutes · tests box, player and TV

![The same street at dusk, with 25 cells below it instead of 24](../../assets/test-stills/0-6b.webp)

**The question.** European channels and many European series have 25 pictures a second and need 50 Hz. Does the box switch for them too?

| What you see | What it means, and what to do |
|---|---|
| **Small steps, all equal** | Right |
| **Uneven only here**, while 0.6a was even | The box goes to 24 Hz but not to 50. **On the box:** *Match content frame rate* on *Always*, and the same in the player. If it isn't enough, set 50 Hz by hand before a European series |
| **As smooth as live TV** | [Motion smoothing](../../settings/settings-explained.md#motion-smoothing) is on, **on the TV** |

**Why it matters.** At 60 Hz, 25 pictures don't divide evenly: some stay for three refreshes and some for two, five jolts a second. TVs rarely repair this one. Why Europe has 50: [Why TV is 50/60 Hz](../02-frame-rate-and-motion.md#why-tv-is-5060-hz).

<details markdown="1">
<summary>For experts: how it is made</summary>

The same street and the same speed as 0.6a, redrawn at 25 pictures a second: 11.52 pixels for each picture. It is not the 24 file played faster.

</details>

<a id="t0-7"></a>

## 0.7 · Film grain and noise reduction

**File:** [07-noise-reduction-24](../../assets/test-pack/0-start-here/07-noise-reduction-24.mp4) · 1 minute · tests mostly the TV

![Above, SOFT and STRONG can be read in the grain. Below, after a noise filter, SOFT is gone](../../assets/test-stills/0-7.webp)

**The question.** Film grain is part of the picture. Does your TV take it for a defect and wipe it away?

| What you see, from close up | What it means, and what to do |
|---|---|
| **SOFT and STRONG** | Right. The grain arrives intact |
| **SOFT faint or missing** | A filter erases fine detail. **On the TV:** *Noise reduction* and *MPEG noise reduction* off. **On the box:** AI picture functions off, if it has them |
| **Both missing** | The filter is strong, or the player compresses the video again: play it with another app |
| **Nothing at all, in pause** | Normal: a single picture shows almost no difference. Don't pause |

**Not sure?** Turn *Noise reduction* on and off while you look. If *SOFT* changes, you have found what it costs.

**Why it matters.** A noise filter averages neighboring pictures. With the grain go the pores of a face, the weave of a coat, the leaves. Faces look like wax. More: [Remasters, grain and AI](../01-image-pipeline.md#remasters-grain-and-ai).

**When to leave it on.** For an old TV recording full of noise, *Low* can help. 💬 For films keep it off.

<details markdown="1">
<summary>For experts: how it is made</summary>

The letters have the same average gray as the background, code 110. Only their grain differs: random noise, new in every picture, with a spread of 5 codes for *SOFT* and 10 for *STRONG*. A strong filter on a computer (ffmpeg *nlmeans*, s=3, p=5, r=9) cuts *SOFT* to 1.3 and *STRONG* to 6.6; a mild one (*hqdn3d*) cuts *SOFT* to 3.8. H.264, 1080p, 24 pictures a second, encoded so as to keep the grain.

</details>

<a id="t0-8"></a>

## 0.8 · Automatic picture changes

**File:** [08-constant-center](../../assets/test-pack/0-start-here/08-constant-center.mp4) · 1 minute 36 seconds · tests mostly the TV

![The same box of grays and colors inside two different scenes, a blue sky and a black one](../../assets/test-stills/0-8.webp)

**The question.** The box in the middle never changes. Only the scene around it does, every four seconds: black, sky, grass, sunset, night, snow. Does your TV leave the box alone?

| What you see in the middle box | What it means, and what to do |
|---|---|
| **Always the same** | Right. The TV shows what it receives |
| **Lighter or darker** when the scene changes | The TV adapts the picture to the scene. **On the TV** turn off, one at a time: *AI Picture*, *Dynamic contrast*, *Dynamic tone mapping*, *Energy saving*, *Motion Eye Care* |
| **Colors change** in the sky or grass scene | It recognizes the scene and colors it: *AI Picture*, *Dynamic color*, *Scene recognition* off |
| **Slow changes** over many seconds | The light sensor of the room, or the protection of an OLED: [energy saving and light sensor](../../settings/settings-explained.md#energy-saving-and-light-sensor) |

**After each change,** wait for a full round of 24 seconds. So you learn which function was responsible.

**Why it matters.** A face should not change color because the sky behind it got bigger. These functions change from shot to shot what the colorist had balanced. What each one does: [Picture enhancements](../../settings/settings-explained.md#picture-enhancements).

**It still changes with everything off?** It is probably the TV's own power or backlight control. 💬 There may be nothing left to set. Your eye plays a part too: the same gray looks lighter on black than on white. To be sure, make two holes in a sheet of paper and look only at the box.

<details markdown="1">
<summary>For experts: how it is made</summary>

Nine grays and five colors, with identical codes in all six scenes. The scenes are chosen to wake up scene recognition: a blue sky, a green lawn, an orange sunset, a starry night, snow, pure black. H.264, 1080p.

</details>

<a id="t0-9"></a>

## 0.9 · Local dimming

**File:** [09-local-dimming-hdr](../../assets/test-pack/0-start-here/09-local-dimming-hdr.mp4) · 3 minutes · tests the TV · HDR

![Above, the word STARS made of dots, and a white square without glow. Below, the stars have vanished and the square has a wide halo](../../assets/test-stills/0-9.webp)

**The question.** Many LCD TVs have lamps behind the picture that light up in zones. Do they follow the picture without swallowing the small lights, and without a large halo?

| What you see, in a dark room | What it means, and what to do |
|---|---|
| **STARS always readable, little glow** around the square | Right |
| **STARS vanishes**, above all when the square is far away | The zones turn off too much. **On the TV:** lower [Local dimming](../../settings/settings-explained.md#local-dimming) by one level |
| **A large glow** that travels with the square | Large zones, or a level that is too strong or too weak. Try them all and keep the smallest glow that still shows the stars |
| **The whole screen** gets a little lighter | No zones, or very few: nothing to set |
| **Black evenly gray**, no halo, and no *Local dimming* in the menu | An LCD without zones: the lamps behind it have one level for the whole screen. Skip this step |
| **No glow at all**, and black really black | An OLED, where every pixel has its own light. Skip this step |

**Why it matters.** Local dimming is what gives an LCD deep black next to a bright light. In an HDR film it counts more than the format. 💬 How it works: [Halos](../09-tv-panels.md#halos).

**To improve it,** compare the levels while the video runs; it repeats every 20 seconds. Sit in the middle: from the side the glow is larger. TVs with few zones can't win on both sides: choose the stars for films with night scenes. 💬

<details markdown="1">
<summary>For experts: how it is made</summary>

HDR10. The word is made of dots of 4 × 4 pixels, at 3, 6 and 12 nits on black. The square is 200 × 200 pixels at 1,000 nits. It crosses the screen and comes back in 20 seconds, 220 pixels below the word. The text and the QR code are at only 8 nits, so that they light the zones as little as possible.

</details>

<a id="t0-10a"></a>

## 0.10a · Dolby Digital Plus 5.1

**File:** [10a-dolby-digital-plus-5.1](../../assets/test-pack/0-start-here/10a-dolby-digital-plus-5.1.mp4) · 54 seconds · tests box, TV and soundbar

![The plan of a room with a sofa and six speakers, one of which is yellow](../../assets/test-stills/0-10a.webp)

**The question.** This is the format of Netflix and most services. Does it reach your soundbar or receiver, with every speaker in its place?

| What you hear, and what the display shows | What it means, and what to do |
|---|---|
| The noise follows the **yellow speaker**, and the display says ***Dolby Digital Plus*** or ***DD+*** | Right |
| Every speaker plays, and the display says **PCM** | The box or the TV decodes. Fine for 5.1, but Atmos gets lost. **On the box:** surround sound on *Automatic* or *Pass through* |
| **Only left and right** | The sound was reduced to stereo. **On the TV:** digital output on *Pass through* or *Auto*, [eARC or ARC](../06-audio.md#hdmi-arc-earc-or-optical) on, soundbar in the HDMI port marked ARC |
| **The wrong speaker plays** | Two cables are swapped, or the layout is wrong in the menu of the receiver |
| **No subwoofer** | Look for its level and its cable, then try [6.10](6-sound.md#t6-10) |
| **Silence** | The format doesn't get through: as a temporary remedy set the sound output to *PCM*, **on the TV or the box**. Over plain ARC or an optical cable that gives stereo only |
| You have only the speakers of the TV | Everything comes from two: normal |

**Why it matters.** If this file works, so does the sound of nearly every streaming service. What the format can do: [Dolby Digital Plus](../15-audio-formats.md#dolby-digital-plus-e-ac-3). The other formats: [folder 6](6-sound.md).

<details markdown="1">
<summary>For experts: how it is made</summary>

Pink noise from 500 to 2,000 Hz at −20 dBFS, for 2.5 seconds in one channel at a time; 35 to 80 Hz for the subwoofer channel. 48 kHz, 768 kbps, encoded with ffmpeg. The round goes left, center, right, surrounds, subwoofer, and runs three times, because the start can get lost while the soundbar changes format.

</details>

<a id="t0-10b"></a>

## 0.10b · Quiet and loud sounds

**File:** [10b-quiet-and-loud](../../assets/test-pack/0-start-here/10b-quiet-and-loud.mp4) · 1 minute 30 seconds · tests TV and soundbar

![Eight bars, each taller than the one before](../../assets/test-stills/0-10b.webp)

**The question.** A film goes from a whisper to an explosion. Does your system keep the distance between them, or does it flatten everything?

| What you hear | What it means, and what to do |
|---|---|
| **Each step clearly louder** than the one before | Right. The full range arrives |
| **6, 7 and 8 sound alike** | Something holds back the loud sounds. **On the TV and the soundbar** turn off *Night mode*, *Auto volume*, *Volume leveling*, *AI sound* |
| **1, 2 and 3 can't be heard** | Your volume is low, or the room is noisy. Set the volume again during the first ten seconds |
| **The last ones distort** | Too loud for your speakers: lower the volume |

**Why it matters.** The distance between quiet and loud is part of the film. But it is not sacred: at night, or if you can't hear the voices, *Night mode* is a good remedy. Turn it on by choice, not by accident. See [Volume jumps and loudness](../06-audio.md#volume-jumps-and-loudness).

<details markdown="1">
<summary>For experts: how it is made</summary>

The same noise, 500 to 2,000 Hz, in eight steps of 6 dB, from −60 to −18 dBFS, left and right together. AAC stereo, 256 kbps. Twice in a row, after ten seconds at the level of the second step to set the volume.

</details>

## Settings for HDR

The TV keeps separate settings for HDR. What you turned off in steps 6, 7 and 8 may still be on there.

1. Play [0.9](#t0-9) or [2.1](2-hdr.md#t2-1), which are HDR, and open the picture menu while the video runs.
2. Choose the film mode again, then turn off motion smoothing, noise reduction and the picture enhancements there too.
3. Leave black level and contrast as they are: the tests 0.4 and 0.5 are for normal video only.

**Next:** the [finer patterns](1-basics.md) of folder 1, or the format tests of [folder 2](2-hdr.md).
