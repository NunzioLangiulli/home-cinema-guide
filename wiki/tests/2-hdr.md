# 2 · HDR tests

> Keep this page open while you play the folder `2-hdr`. It tells you which HDR formats really work, and how your TV treats them. The labels are explained in the [README](../../README.md#reliability-labels).

## What to do

1. Play [0.2](0-start-here.md#t0-2) first: it must say *HDR ON*. If it doesn't, solve that before going on.
2. Dim the lights, and choose the film mode **for HDR**: the TV keeps its settings separately.
3. Play only the formats your TV should have. A format it lacks will fail here, and that is normal.

| Test | The question |
|---|---|
| [2.1](#t2-1) | How dark and how bright can your TV go? |
| [2.2](#t2-2) | Do 10 bits arrive, or only 8? |
| [2.3](#t2-3) · [2.4](#t2-4) | Does your TV read the label of HDR10? |
| [2.5](#t2-5) · [2.6](#t2-6) | Does HDR10+ really work? |
| [2.7](#t2-7) · [2.8](#t2-8) | Does Dolby Vision really work? |
| [2.9](#t2-9) | Does the Dolby Vision of streaming work? |
| [2.10](#t2-10) | Does the HDR of TV channels work? |

## HDR or HDR10

Many names, but only one idea: more light and more colors than normal video.

| Name | What it is | What your TV writes |
|---|---|---|
| **HDR** | The name of the whole family | *HDR* |
| **HDR10** | The basic format. Every HDR TV has it, and it is the base of HDR10+ and of some kinds of Dolby Vision | Nearly always just *HDR* |
| **HDR10+** | HDR10, plus instructions for each scene (*metadata*), which we call notes here. Not on LG and Sony TVs | *HDR10+* |
| **Dolby Vision** | Another format with notes for each scene. Not on Samsung TVs | *Dolby Vision* |
| **HLG** | The HDR of TV channels | *HLG* or *HDR* |

**So there is no "normal HDR" below HDR10.** If 0.2 says *HDR ON*, HDR10 works. If it says *NOT HDR*, you are not seeing HDR at all, but an HDR film shown with the rules of normal video.

**And the 10?** It stands for 10 bits for each color, instead of 8. The curve of HDR and the 10 bits are two separate things: HDR can be on while only 8 bits arrive. For that there is its own test, [2.2](#t2-2).

History and comparison: [HDR formats](../12-hdr-formats.md). What HDR adds: [HDR](../04-hdr.md).

**The logo is not proof.** It shows that the TV recognized the label of the file. The words hidden in 2.5, 2.7 and 2.9 appear only if the notes are really used. In 0.2 you need both: *HDR ON* and the logo.

<a id="t2-1"></a>

## 2.1 · HDR10: shadows and highlights

**File:** [01-hdr10-levels](../../assets/test-pack/2-hdr/01-hdr10-levels.mp4) · 2 minutes · tests the TV

![Dark squares from 0.05 to 10 nits, a bright strip with darker bars from 200 to 3000 nits, a gray ramp and red, green and blue patches](../../assets/test-stills/2-1.webp)

**The question.** In HDR each signal stands for an exact amount of light, in [nits](../00-glossary.md). Where does your TV begin, and where does it end?

| What you see, in a dark room | What it means, and what to do |
|---|---|
| **The dark squares from 0.5 up** | Right for an LCD |
| **Those from 0.05 or 0.1 up** | Very good: typical of an OLED |
| **Those from 1 up** | Common on an LCD, whose black is a little gray: nothing to fix |
| **Nothing below 2 or 5** | Shadows are crushed. **On the TV:** black level of the HDR mode at its starting value, *Dynamic contrast* off |
| **Bars that melt into the bright strip** | Your TV stops there: if 600 shows and 800 doesn't, it cuts the highlights above about 600 to 800 nits. Normal on a TV that is not very bright |
| **All the bars up to 3,000** | The TV squeezes the highlights instead of cutting them ([tone mapping](../04-hdr.md#tone-mapping)). It does not mean that it reaches 3,000 nits |
| **Dark and bright swell** while you watch | *Dynamic tone mapping* or *Dynamic contrast* is on |

**The gray ramp** gets brighter from left to right, without stripes. Where it stops getting brighter, your TV has reached its limit.

**The three groups of colors.** Each has three patches: the red, green and blue of normal video (BT.709), of cinema (P3) and of the full HDR range (BT.2020). If P3 and BT.2020 look the same, your TV stops at P3, as nearly all do. If BT.709 and P3 look the same too, the [color range](../03-color.md#gamut) is small, or *Color gamut* is not on *Auto*.

**To improve it,** there is little to set: peak brightness belongs to the panel. Use the film mode, *Local dimming* on [as in 0.9](0-start-here.md#t0-9), and low light in the room. Settings: [HDR tone mapping](../../settings/settings-explained.md#hdr-tone-mapping).

<details markdown="1">
<summary>For experts: how it is made</summary>

PQ, BT.2020, limited range. Squares at 0.05, 0.1, 0.2, 0.5, 1, 2, 5 and 10 nits. Bars at 200, 400, 600, 800, 1,000, 1,500, 2,000 and 3,000 nits on a strip of 4,000, which covers 2 % of the picture. Ramp from 0 to 1,000 nits. Colors at the level that gives 120 nits for white: red, green and blue alone are darker. The label declares a studio monitor of 4,000 nits: a TV that reads it has to adapt the highlights.

</details>

<a id="t2-2"></a>

## 2.2 · HDR10: 10 bits or 8 bits

**File:** [02-hdr10-bits](../../assets/test-pack/2-hdr/02-hdr10-bits.mp4) · 2 minutes · tests box, cable and TV

![Above, 10 bits arrive: a smooth strip over one in steps, and 10 BITS written twice. Below, only 8 bits: both strips have steps, and 10 BITS is there once. Drawn with more contrast than on a TV](../../assets/test-stills/2-2.webp)

*Drawn with more contrast than on a TV: there the steps and the words are much fainter.*

**The question.** Each color of an HDR film has 1,024 levels, which take 10 bits. Do they all reach the screen, or only the 256 levels of 8 bits?

The **upper strip** is a slow ramp in 10 bits. The **lower strip** is the same ramp as it looks with 8: your example of what is wrong.

| What you see, in a dark room | What it means, and what to do |
|---|---|
| **Smooth above, steps below**, and *10 BITS* twice | Right. All 10 bits arrive. Very fine steps above are normal: 10 bits are at the limit of what the eye can see |
| **The same steps in both**, and *10 BITS* only once | Only 8 bits arrive. **On the box:** color format on *Automatic*, or a 10-bit one. **On the TV:** [enhanced HDMI format](../../settings/settings-explained.md#enhanced-hdmi-format) on. **In the player:** VLC can decode with the processor, without the video chip: try another one |
| **The same steps in both**, but *10 BITS* twice | With a computer or console: probably 8 bits in full-range RGB. **There** set the output to 10 bits, YCbCr or *limited*. Otherwise the processing of the TV makes the steps: turn off the [enhancers](../../settings/settings-explained.md#picture-enhancements) |
| **Both smooth**, and *10 BITS* twice | Fine: a function of the TV (*Smooth gradation*, *Gradation*) smooths the steps |
| **Both smooth**, and *10 BITS* once or never | No answer: a function that smooths the steps can wipe away the faint words too. Turn it off (*Smooth gradation*, *Noise reduction*) and look again |
| **You can't read the words** | They are very faint, and a bright room hides them. Judge the strips |

**Why it matters.** With 8 bits, skies, fog and sunsets in HDR show stripes instead of a smooth change: [banding](../01-image-pipeline.md#banding). You don't lose HDR, and a busy scene looks the same. So this fault matters less than *NOT HDR* in 0.2.

**To improve it,** play the file from the TV's own player. If 10 bits arrive there, the box or the HDMI link is the cause. A 4K signal at 60 Hz doesn't fit in every link at full color with 10 bits, and some boxes then choose 8: *Match content frame rate* helps, because 24 Hz needs less room ([cable and port](../../settings/players.md#cable-and-hdmi-port)).

<details markdown="1">
<summary>For experts: how it is made</summary>

- **The strips** run from code 420 to 520 of 1,023, about 35 to 113 nits. Above, each step is one code, 1.2 % of the light: about the limit of what the eye can see. Below, the two lowest bits are removed: the steps are of four codes, almost 5 %.
- **The words** are 3 codes brighter than their background: 448 and 451 on the left, 446 and 449 on the right. A box that *cuts* to 8 bits makes the left pair equal and the right one stronger. One that *rounds* does the opposite. So with 8 bits in limited range, the usual one for video, one of the two always disappears. In full-range RGB both can survive, and only the strips tell.
- Some devices add a fine noise (dithering) when they go to 8 bits: then steps and words may survive, and the loss is no longer visible. The panel itself may have 8 bits plus dithering. What the test measures is what you see.
- HEVC Main 10, stored without loss.

</details>

<a id="t2-3"></a>

## 2.3 · HDR10: label of 1,000 nits

**File:** [03-hdr10-says-1000-nits](../../assets/test-pack/2-hdr/03-hdr10-says-1000-nits.mp4) · 1 minute · tests the TV

![Nine gray bars from 5 to 1000 nits and six colored patches](../../assets/test-stills/2-3.webp)

**The question.** An HDR10 file carries a label that says how bright the film gets. Does your TV read it? This file and [2.4](#t2-4) hold **the same picture**. Only the label differs: 1,000 nits here, 10,000 there.

| What you see, comparing 2.3 and 2.4 | What it means |
|---|---|
| **2.4 is darker**, above all in the bright bars | Your TV reads the label, and makes room for highlights that don't exist |
| **No difference** | Your TV ignores the label, or measures the picture by itself |

**There is nothing to fix.** Both behaviors are common, and neither is a fault. It explains why the same HDR10 film can look different on two TVs.

**How to compare.** Your memory for brightness is poor. Photograph both with the phone from the same place, with exposure locked: touch the screen and hold until the lock appears.

**Why it matters.** If your TV reads the label, a film with a wrong label looks darker than it should. Then *Dynamic tone mapping*, which looks at the picture instead, can help: [HDR tone mapping](../../settings/settings-explained.md#hdr-tone-mapping). The formats with notes for each scene were made to solve this problem ([static and dynamic](../12-hdr-formats.md#static-and-dynamic-metadata)).

<details markdown="1">
<summary>For experts: how it is made</summary>

Same codes, different static metadata: here a studio monitor (SMPTE ST 2086) of 1,000 nits, MaxCLL 1,000 and MaxFALL 400; in 2.4 10,000, 10,000 and 4,000. The brightest bar is 1,000 nits in both.

</details>

<a id="t2-4"></a>

## 2.4 · HDR10: label of 10,000 nits

**File:** [04-hdr10-says-10000-nits](../../assets/test-pack/2-hdr/04-hdr10-says-10000-nits.mp4) · 1 minute · tests the TV

The twin of [2.3](#t2-3): same picture, with a label that exaggerates. How to compare them and what the result means is explained there.

- **Darker than 2.3:** your TV reads the label.
- **The same as 2.3:** your TV ignores it.
- **Both are normal.** Nothing to set.

<a id="t2-5"></a>

## 2.5 · HDR10+, on or off

**File:** [05-hdr10plus-hidden-text](../../assets/test-pack/2-hdr/05-hdr10plus-hidden-text.mp4) · 1 minute 30 seconds · tests box and TV

![Above, HDR10+ works: the words HDR10+ OK light up. Below, the screen stays black](../../assets/test-stills/2-5.webp)

*Above: a TV with HDR10+. Below: a TV without it, which is no fault.*

**The question.** Does your TV follow the notes that HDR10+ adds for each scene?

| What you see in the black area | What it means, and what to do |
|---|---|
| ***HDR10+ OK* lights up for 3 seconds, every 6** | HDR10+ really works |
| **Nothing**, on an LG or Sony TV | Normal: they don't have HDR10+. The file plays as HDR10 |
| **Nothing**, on a Samsung, Panasonic, Hisense, TCL, Philips or Xiaomi TV | First look at the logo. If it says *HDR10+*, play [2.6](#t2-6) too. If it says *HDR*: **on the TV** use the film mode and the enhanced HDMI format; **on the box** check that it has HDR10+ |
| **A faint word that is always there** | The words are 0.2 nits: in a dark room an OLED can show them. They count only if they light up |

❓ **The least certain of our tests.** Each maker may apply the notes in its own way, and we have not tried it on a real TV yet. If 2.5 and 2.6 disagree, believe the one that says yes.

**Why it matters.** With HDR10+ a dark scene isn't dimmed because of a bright one later in the film. On a very bright TV the gain is small. Strong and weak points: [HDR10+](../12-hdr-formats.md#hdr10plus).

<details markdown="1">
<summary>For experts: how it is made</summary>

Words of 0.2 nits on black. Every second scene carries a curve that lifts the darkest 2.4 nits. With the formula of [SMPTE ST 2094-40](https://pub.smpte.org/latest/st2094-40/st2094-40-2020.pdf), as written in libplacebo, the words reach 15 to 26 nits on screens from 300 to 3,000 nits. The notes declare a peak of 10,000 nits, so that even a very bright TV has to use the curve. HDR10+ profile B, HEVC without loss.

</details>

<a id="t2-6"></a>

## 2.6 · HDR10+: scenes A and B

**File:** [06-hdr10plus-a-b](../../assets/test-pack/2-hdr/06-hdr10plus-a-b.mp4) · 1 minute 20 seconds · tests box and TV

![The same nine gray bars and six patches, with the letter A at the top](../../assets/test-stills/2-6.webp)

**The question.** The same as 2.5, asked in another way. Every four seconds the letter changes from A to B. The picture never does: only the hidden notes do. A asks for a normal picture, B for a much darker one.

| What you see when the letter changes | What it means |
|---|---|
| **The brightness jumps** | Your TV follows the HDR10+ notes |
| **Nothing moves** | It doesn't: normal without HDR10+. The file plays as HDR10 |
| **A small jump** | On a very bright TV there is little to adapt: it still counts as a yes |

**Don't judge the beauty of the picture:** we exaggerated the notes on purpose. And use the film mode: a vivid mode, or the TV's own *Dynamic tone mapping*, can hide the jump.

<details markdown="1">
<summary>For experts: how it is made</summary>

HDR10+ profile B, target screen of 400 nits, one set of data for each picture. The curve of scene A follows the original up to the middle and then rolls off; that of scene B starts about five times lower.

</details>

<a id="t2-7"></a>

## 2.7 · Dolby Vision 8.1, on or off

**File:** [07-dolby-vision-8.1-hidden-text](../../assets/test-pack/2-hdr/07-dolby-vision-8.1-hidden-text.mp4) · 1 minute 20 seconds · tests player and TV

![Above, Dolby Vision works: DOLBY VISION OK in green. Below, it does not: HDR10 ONLY in white](../../assets/test-stills/2-7.webp)

*Above: read as Dolby Vision. Below: read as HDR10, which is normal on a TV without Dolby Vision.*

**The question.** This file holds HDR10 and, beside it, the notes of Dolby Vision. Are they used?

| What you see | What it means, and what to do |
|---|---|
| ***DOLBY VISION OK*, in green** | Dolby Vision is really decoded |
| ***HDR10 ONLY*, in white**, on a Samsung or another TV without Dolby Vision | Normal: this is how the file is meant to behave there |
| ***HDR10 ONLY*** on a TV that has Dolby Vision | **On the box:** Dolby Vision allowed in the HDR formats. **On the TV:** [enhanced HDMI format](../../settings/settings-explained.md#enhanced-hdmi-format) on. **The player:** many read the file as plain HDR10. Try [2.9](#t2-9) and another player. An Apple TV 4K from before 2026 knows only the kind of 2.9 |
| ***HDR10 ONLY*, but the Dolby Vision logo is on** | The logo is there, the notes are not used. Trust the words |
| **Both words** | Only half of the notes are applied: tell us the model ([how](../../CONTRIBUTING.md)) |

**Why it matters.** Many streaming films are in Dolby Vision. If it fails here but [2.9](#t2-9) works, don't worry: Netflix and the other apps use the kind of 2.9. What the format does better: [Dolby Vision](../12-hdr-formats.md#dolby-vision); why *8.1* and *5*: [the profiles](../12-hdr-formats.md#the-profiles).

<details markdown="1">
<summary>For experts: how the two words work</summary>

- The notes hold a curve for the light and two for the colors, which every decoder applies before anything else ([ETSI GS CCM 001](https://www.etsi.org/deliver/etsi_gs/CCM/001_099/001/01.01.01_60/gs_CCM001v010101p.pdf)).
- The green letters are 2 codes (of 1,023) from their background, at 302 against 300: invisible, until the curve moves them to 560 and gives them a color. The white letters, at 600, are moved onto the background and vanish.
- The video is stored without loss, because an error of one code would spoil the trick. We checked the result with the libplacebo decoder.

</details>

<a id="t2-8"></a>

## 2.8 · Dolby Vision 8.1: scenes A and B

**File:** [08-dolby-vision-8.1-a-b](../../assets/test-pack/2-hdr/08-dolby-vision-8.1-a-b.mp4) · 1 minute 20 seconds · tests player and TV

**The question.** 2.7 shows that Dolby Vision is decoded. This one shows that the TV also adapts each scene, as the notes ask. It works like [2.6](#t2-6): the letter changes every four seconds, and the picture is always the same.

| What you see when the letter changes | What it means |
|---|---|
| **The brightness jumps** | The TV follows the notes for each scene |
| **Nothing moves**, and 2.7 says *OK* | The TV decodes, but adapts nothing. Use *Dolby Vision Cinema* or *Filmmaker Mode*: a vivid mode may ignore the notes. On a very bright TV the jump can be too small to see |
| **Nothing moves**, and 2.7 says *HDR10 ONLY* | There is no Dolby Vision: see [2.7](#t2-7) |

<details markdown="1">
<summary>For experts: how it is made</summary>

Content mapping 2.9 on an HDR10 base. Scene A has neutral trims and declares a peak of 1,000 nits. Scene B declares 4,000 and carries a dark level 2 trim for screens of 100, 600, 1,000 and 2,000 nits. A TV that reads only one of the two still changes.

</details>

<a id="t2-9"></a>

## 2.9 · Dolby Vision 5: colors

**File:** [09-dolby-vision-5-colors](../../assets/test-pack/2-hdr/09-dolby-vision-5-colors.mp4) · 1 minute 20 seconds · tests player and TV

![Above, decoded: skin, blue, green, red, yellow, gray, and DOLBY VISION OK in green. Below, not decoded: purple, green, brown, violet, pink, gray, and no words](../../assets/test-stills/2-9.webp)

**The question.** Profile 5 is the Dolby Vision of Netflix and other apps. It has no HDR10 inside, so it either works or gives wrong colors.

| What you see | What it means, and what to do |
|---|---|
| ***DOLBY VISION OK* in green**, and skin, blue, green, red, yellow, gray | Right |
| **Purple, green, brown, violet, pink**, and no words | The player shows the file without decoding it. Normal on a TV without Dolby Vision. On one that has it: another player, or the TV's own |
| **Natural colors, but no words** | The player converts Dolby Vision to HDR10 or to normal video, with only part of the notes |
| **Black screen or an error** | The player refuses the file: no damage done |

**Why it matters.** Purple and green films are the sign of this fault with downloaded files. With Netflix it doesn't happen: the app sends this version only to devices that can decode it.

<details markdown="1">
<summary>For experts: how it is made</summary>

The picture is converted to the color system of Dolby Vision 5 (IPT-PQ-C2), with the matrices found in the metadata of a Jellyfin test file, and uses a copy of those metadata with our own light levels. A player that takes it for normal video reads these numbers as other colors. The green words work as in 2.7. Checked with the libplacebo decoder: patches and grays come back as intended.

</details>

<a id="t2-10"></a>

## 2.10 · HLG

**File:** [10-hlg-levels](../../assets/test-pack/2-hdr/10-hlg-levels.mp4) · 1 minute · tests box and TV

![Eleven gray steps from 2 to 100 percent, a ramp, and seven colored patches](../../assets/test-stills/2-10.webp)

**The question.** HLG is the HDR of TV channels, of some live sport and of many phones. Does your TV recognize it?

| What you see | What it means, and what to do |
|---|---|
| **HDR or HLG logo**, every step brighter than the one before, grays without color | Right. The steps are not all equal: the leap from 10 to 25 is the largest |
| **No logo**, but a usable picture with pale colors | The TV shows it as normal video. **On the TV:** enhanced HDMI format on. **On the box:** HLG allowed |
| **The last steps look alike** | The TV cuts the highlights: film mode, *Dynamic contrast* off |

**Why no hidden words here?** HLG was designed to look acceptable on old TVs too. The same quality that makes it useful leaves nothing to tell apart, so the logo is the only sign.

**Why it matters.** Little for films, which don't use it. More for live channels and for your own phone videos. See [HLG](../12-hdr-formats.md#hlg).

<details markdown="1">
<summary>For experts: how it is made</summary>

Steps at 2, 5, 10, 25, 38, 50, 60, 75, 85, 95 and 100 % of the signal. HLG is relative: 75 % is the white of a sheet of paper (ITU-R BT.2408), and the light in nits depends on your TV. Colors at 75 %, in BT.2020. HEVC, 10 bits.

</details>

**Next:** [folder 3, video codecs](3-codecs.md).
