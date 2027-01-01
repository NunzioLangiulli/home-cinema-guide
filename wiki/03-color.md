# Color: white point, gamma, gamut

> What each color setting does, and why films expect certain values. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

| Setting | For films | Why |
|---|---|---|
| [Color temperature](../settings/settings-explained.md#color-temperature) | The warmest neutral option: *Warm 2*, *Warm 40* or *50* (LG), *Expert 1* (Sony) | Films are made for a white called [D65](#white-why-d65), which looks yellowish next to a TV in a shop |
| [Gamma](../settings/settings-explained.md#gamma) | BT.1886 or 2.4 in a dark room, 2.2 with lights on | It decides [how bright the shadows are](#gamma-why-black-matters-more-than-white) |
| [Color space](../settings/settings-explained.md#picture-enhancements), also called gamut | Auto | The TV then uses [the range of colors](#gamut-which-colors) the film was made in |

Then watch for a few minutes before you judge: the picture will look too warm at first, and your eyes adapt.

## Three things a screen must agree on

A film is a list of numbers. To turn them back into the picture the director approved, your TV must use the same three rules as the studio:

1. **which white**: D65, for all home video;
2. **which red, green and blue**: the [gamut](#gamut-which-colors), such as Rec.709 or P3;
3. **which curve** between the signal and the light: [gamma](#gamma-why-black-matters-more-than-white) for normal video (SDR), [PQ or HLG](04-hdr.md#the-curves) for HDR.

## White: why D65

Daylight changes with the hour, the season and the place, so the industry fixed one "average daylight": **D65**, about 6500 K. (*K*, kelvin, is the unit for the tint of white: a low number is yellowish, a high one bluish.) ✅ It is the white of HD video ([ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf)), of 4K ([ITU-R BT.2020](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2020-2-201510-I!!PDF-E.pdf)) and of HDR ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100)).

TVs in Vivid or Standard mode use a much bluer white. It looks brighter in a shop, but it tints every scene.

<details markdown="1">
<summary>For experts: other whites, past and present</summary>

- ✅ The first American color system (NTSC) was defined with a different white, illuminant C. By 1998 American studio monitors used D65, while Japanese ones were set to **9300 K**, which is far bluer ([ITU-R BT.470-6](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.470-6-199811-S!!PDF-E.pdf)).
- ❓ An explainer video says Japanese broadcasters "made content warmer to compensate" ([video 08:42](https://youtu.be/Ki1QMLMkt0A?t=522)). We found no source that confirms it.
- ❓ The same video says TVs favored blue because it was the easiest color for old tubes to make bright. The more common explanation is that cool whites simply look brighter.
- ⚠️ Digital cinema uses a slightly different white, around 6300 K. Home versions are converted to D65.

</details>

## Why the eye can't judge white

Paper looks white under a warm lamp and in daylight, although it reflects very different light. Your visual system resets its idea of white to the light around you. This is **chromatic adaptation**.

✅ It is fast. In one experiment, adaptation was about 90 % complete after **60 seconds** ([Fairchild and Reniff, 1995](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-12-5-824)). So the yellowish look of a correct white should fade within minutes. Changing a habit can take longer. 💬

What follows from this:

1. **Do not set white balance by eye.** Your eyes will accept almost anything. Even an approximate measurement, such as a [phone app](08-calibration.md), is better.
2. **Wait before you judge** a new color temperature.
3. **Light in the room changes the picture.** A warm lamp makes the screen look bluer.

🎬 An explainer video shows the effect by shifting its own white slowly, without the viewer noticing ([video 09:14](https://youtu.be/Ki1QMLMkt0A?t=554)).

## Why identical TVs in Filmmaker Mode don't match

Filmmaker Mode *aims* at D65, but every panel leaves the factory slightly different 🎬 ([video 14:34](https://youtu.be/Ki1QMLMkt0A?t=874)). Closing that last gap is the job of [calibration](08-calibration.md). It is also why you should not copy white balance numbers from another TV, even one of the same model.

The error is measured in **ΔE** ("delta E"), the distance between the color you should see and the one you get. ✅ The ITU's version is scaled so that **1 is the smallest difference that may be visible** in critical conditions ([ITU-R BT.2124](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2124-0-201901-I!!PDF-E.pdf)). 💬 Reviewers mostly use an older formula, ΔE 2000, and call an average below 3 good. [What the numbers mean](08-calibration.md#how-big-an-error-can-you-see).

<details markdown="1">
<summary>For experts: two claims about these differences</summary>

- ⚠️ A video attributes the variation to "LEDs and the crystals LCD panels are grown in". The explanation is loose. The differences are real, and come from the variation of LEDs, quantum dots, OLED materials and filters.
- ⚠️ It also equates "ΔE 2" with "about 6200 K". ✅ By our calculation a white at 6200 K is at ΔE 2000 2.8 from D65, or ΔE ITP 3.0; ΔE 2 is about 6290 K ([table](08-calibration.md#how-big-an-error-can-you-see)). The video probably mixes an average error with a single point.

</details>

## Gamut: which colors

A screen mixes every color from one red, one green and one blue. The purer those three are, the more colors it can show. That range is the **gamut**.

![Chart of three color gamuts inside all visible colors. Rec.709 covers 34 percent of the diagram, P3 45 percent, Rec.2020 63 percent](../assets/charts/gamut.svg)

| Gamut | Share of the diagram | Where it is used |
|---|---|---|
| Rec.709 (same colors as sRGB) | 34 % | HD, normal video, the web |
| P3 | 45 % | Digital cinema, and most HDR films inside a Rec.2020 signal |
| Rec.2020 | 63 % | The "container" of 4K and HDR; no TV we know of covers all of it |

✅ The shares are our calculation, from the primaries in the standards and the [CIE's data](https://doi.org/10.25039/CIE.DS.mifmy4x4). ⚠️ They compare areas on a map that stretches the greens, so they do not mean "34 % of the colors you can see".

**On your TV:** leave the color space on *Auto*. *Native*, *Wide* or *Extended* stretches normal video over everything the panel can do: orange skin and fluorescent lawns.

<details markdown="1">
<summary>For experts: sources and dates</summary>

- Primaries: [BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf), [BT.2020](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2020-2-201510-I!!PDF-E.pdf), and Display P3 in [CSS Color 4](https://www.w3.org/TR/css-color-4/). On the more even CIE 1976 diagram the shares become 33, 42 and 57 %.
- 🎬 Rec.709 describes what screens could do when it was written ([video 12:27](https://youtu.be/6hAVA6_Sczs?t=747)). ⚠️ The first version dates from 1990; the video gives a later year.

</details>

## Gamma: why black matters more than white

Your eye notices small changes in dark tones far more than in bright ones. So video does not store light evenly: it gives more of its values to the shadows. The TV then applies the opposite curve, **gamma**, to turn the signal back into light.

A **higher** gamma means **darker** shadows and mid-tones. Black and white stay where they are.

![Chart of light against signal for the darkest 30 percent of the signal. Gamma 2.2 is above gamma 2.4 everywhere: at 20 percent signal, 2.9 against 2.1 nits](../assets/charts/gamma.svg)

| Signal | Gamma 2.4 | Gamma 2.2 | Difference |
|---|---|---|---|
| 10 % | 0.40 nits | 0.63 nits | +58 % |
| 20 % | 2.1 nits | 2.9 nits | +38 % |
| 50 % | 19 nits | 22 nits | +15 % |

✅ Our calculation, for a screen whose white is 100 nits. (A *nit* is the unit for the brightness of a screen.)

### 2.4 or 2.2?

- **2.4, or BT.1886, for a dark room.** ✅ 2.4 is the exponent of the reference curve for studio monitors ([ITU-R BT.1886](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1886-0-201103-I!!PDF-E.pdf)).
- **2.2 for a room with lights on.** Room light hides dark detail, and 2.2 brings some of it back. Film colorists approved the [same kind of correction](#why-filmmaker-mode-looks-dark) for HDR.

<details markdown="1">
<summary>For experts: what the standards say, and BT.1886 on LCD TVs</summary>

- **BT.709** defines the curve of the *camera*, not of the screen. For years no standard said how a TV should respond; **BT.1886** did so in 2011, copying the behavior of picture tubes.
- **BT.1886 is not always 2.4.** ✅ Its formula includes the black level of the screen. With perfect black it is exactly 2.4. When black glows, as on many LCD TVs, it lifts the bottom of the curve so that shadows do not disappear. That makes it the safer choice in a dark room on a low-contrast LCD.
- **sRGB** (HP and Microsoft, 1996) uses a curve close to 2.2, designed for lit offices.
- ✅ Broadcasters found the same effect of room light: in BBC tests the preferred gamma fell as the surroundings got brighter ([ITU-R BT.2390](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2390-9-2021-PDF-E.pdf), section 6.2). The tests were on an HDR system, so they support the direction, not the exact choice of 2.2.
- ❌ Popular claim: "Rec.709 introduced the famous 2.2 curve copied by sRGB" ([video 15:12](https://youtu.be/6hAVA6_Sczs?t=912)). See the first point.
- ❌ Popular claim: "1 % white = 63/255" ([video 14:37](https://youtu.be/6hAVA6_Sczs?t=877)). With gamma 2.2 it is about 31, with 2.4 about 37. The idea, more steps for the shadows, is right.
- ⚠️ Videos often count from 0 to 255. Video normally uses **16 to 235** ([limited range](../settings/settings-explained.md#hdmi-black-level-range)).

</details>

## The reference viewing environment

Films are approved in a dim, controlled room. ✅ The ITU describes one in [BT.2035](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2035-0-201307-I!!PDF-E.pdf):

| Item | In the studio | At home |
|---|---|---|
| Room light | 10 lux (*lux* measures the light that falls on a surface; in a study of 50 homes the average was [108](10-room-and-distance.md#light-in-the-room)) | Lights off or very low, nothing reflected on the screen |
| White of the screen | 100 nits | [Panel brightness](../settings/settings-explained.md#panel-brightness) low enough to be comfortable in the dark |
| Wall behind the screen | D65; 10 % as bright as white in BT.2035 (2013), a fixed 5 nits in the newer [SMPTE ST 2080-3](https://pub.smpte.org/doc/st2080-3/20170413-pub/st2080-3-2017.pdf) (2017) | A [very dim, neutral light](10-room-and-distance.md#a-light-behind-the-tv) behind the TV, about 5 nits |
| Viewing distance (HD) | 3.2 times the picture height, a 31° angle | About 2.6 m for a 65" TV; [2.0 to 2.7 m](10-room-and-distance.md#what-to-do) is a good range |

**A light behind the TV** makes gray blacks less visible and gives the eye a neutral reference. Choose one near 6500 K and keep it very dim. [How to choose and set it](10-room-and-distance.md#a-light-behind-the-tv).

<details markdown="1">
<summary>For experts: limits of this evidence</summary>

- BT.2035 is for professional monitors. It says consumer screens should not be used for professional evaluation, so home viewing can only come close.
- SMPTE ST 2080-3 (2017) sets 5 nits behind the screen instead of 10 % of white, and explains why ([Room](10-room-and-distance.md#a-light-behind-the-tv)).
- ❓ These lights are often sold as a cure for eye strain. The three studies we found are small and do not agree ([Tired eyes](10-room-and-distance.md#tired-eyes)).
- 🎬 Studios go further: a colorist's grading room uses special neutral paint ([video 03:12](https://youtu.be/Ki1QMLMkt0A?t=192)).

</details>

## Why Filmmaker Mode looks dark

Because it shows the film as it was approved, in a nearly dark room. With the lights on, your eyes adapt to the brighter surroundings and dark detail falls below what you can see. ✅ The group behind Filmmaker Mode calls this the **main source of complaints** about it ([UHD Alliance, October 2025](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf)).

What helps, in this order:

1. dim the room;
2. raise the [panel brightness](../settings/settings-explained.md#panel-brightness) (SDR);
3. switch gamma from 2.4 to 2.2.

Raising saturation or turning on dynamic contrast changes the film instead of compensating for the room.

<details markdown="1">
<summary>For experts: the correction built into some 2025 and newer TVs</summary>

✅ Filmmaker Mode 1.1 can correct for room light by itself. From the same paper:

- it works on the HDR signal, **after** tone mapping;
- it applies a gamma exponent below 1 between the black and the white of the screen, so black, highlights, white point and colors stay the same, and only dark and middle tones open up;
- Hollywood colorists chose the values in a visual matching test, and 31 members of two professional societies (ASC and Colorist Society) checked them.

| Light around the TV (nits) | 5 | 10 | 20 | 40 | 80 | 160 | 320 | 500 |
|---|---|---|---|---|---|---|---|---|
| Exponent | 1.0 | 0.980 | 0.954 | 0.913 | 0.859 | 0.794 | 0.715 | 0.668 |

So professionals approved a **gamma-only** correction for bright rooms. Going from 2.4 to 2.2 on a TV without this feature follows the same principle, although the paper does not test that step.

</details>

## How we see color, in one paragraph

🎬 The eye has three kinds of cones with overlapping sensitivities, and every color we see is a ratio of their responses. Different mixtures of light can therefore look identical, and that is why three primaries are enough ([Captain Disillusion, *CD / Color*, 2020](https://youtu.be/FTKP0Y9MVus?t=64)). Video also stores color at a lower resolution than brightness (4:2:0), because we see color detail less sharply. ⚠️ How much less is debated: a [1985 experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC1193381) found that color detail disappears at 11 to 12 cycles per degree, about 23 pixels per degree, while a [2025 one](10-room-and-distance.md#when-4k-is-actually-visible) measured 89 pixels per degree for red and green, 53 for yellow and violet and 94 for black and white. ⚠️ The video says the reason is that rods outnumber cones; rods hardly work in daylight.

## Why recent films "look dull"

A muted picture in Filmmaker Mode may be **intentional**. Before you "fix" it with saturation, watch the same scene in another version, or read what the cinematographer said.

<details markdown="1">
<summary>Claims about recent films, checked</summary>

- 💬 One video blames short post-production and too many versions to prepare ([video 30:49](https://youtu.be/Ki1QMLMkt0A?t=1849)).
- ✅ Several versions do exist: Netflix asks for the HDR grade first, then an SDR version derived from it ([Netflix](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360000599948-Dolby-Vision-HDR-Mastering-Guidelines)).
- ✅ Two cases it cites are documented: the corrections to the HBO *Harry Potter* teaser ([Collider](https://collider.com/hbo-harry-potter-series-footage-change/)) and the director's comments on the color of *Wicked* ([Variety](https://variety.com/2024/film/news/wicked-color-grading-desaturated-director-jon-m-chu-1236222065/)).
- 💬 That Hollywood desaturates films "so as not to look like a TV ad" is the video's guess.

</details>
