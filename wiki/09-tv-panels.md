# TV panels: LCD, Mini-LED, OLED

> What the panel in your TV does well, what it does badly, and which settings help. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

Find your panel in the first column. If you don't know it, [this is how to find out](#which-panel-do-i-have).

| Your panel | What to expect | What to set |
|---|---|---|
| **LCD without local dimming** | Gray blacks at night, worst on IPS and ADS panels | Lower the [panel brightness](../settings/settings-explained.md#panel-brightness) at night and put a [dim light behind the TV](10-room-and-distance.md#a-light-behind-the-tv). Don't expect much from HDR |
| **Mini-LED**, or any LCD with zones | Deep blacks, very bright; halos around subtitles and lamps | [Local dimming](../settings/settings-explained.md#local-dimming) at the highest level, one step down if halos bother you. Sit in front of it |
| **RGB Mini-LED**, also sold as Micro RGB or True RGB | The same, with stronger colors; halos can be tinted | As above. Leave the color space on *Auto*, and keep subtitles white |
| **WOLED** (most LG, Philips and Panasonic OLEDs) | Perfect black in the dark, good black with some light. Films can look jerky in pans | No local dimming to set. If pans bother you, the lowest step of [de-judder](../settings/settings-explained.md#motion-interpolation) |
| **QD-OLED** (many Samsung and some Sony OLEDs) | The same in the dark, with stronger colors. Blacks turn gray when the room is lit | As for WOLED, and keep light off the screen |
| **Any OLED** | Slow wear where a bright, still image stays for thousands of hours | Vary what you watch, leave the panel care functions on, use only the [brightness](../settings/settings-explained.md#panel-brightness) you need |
| **Projector or laser TV** | A huge picture, but black is only as dark as the room | Darkness first, settings later |

In HDR, leave panel brightness at its maximum on every type, and choose the [tone mapping](../settings/settings-explained.md#hdr-tone-mapping) instead. It matters most on the dimmer TVs.

**Choosing a TV for films?** 💬 In a dark room, any good OLED. In a bright room, a Mini-LED with many zones, or a WOLED with a good anti-reflection screen. With seats far to the side, an OLED. The [longer answer](#choosing-one-for-films) is below.

## Two ways to make a picture

An **LCD** has a lamp behind the screen, always at work. Each pixel is a shutter that lets the light through or blocks it. No shutter closes completely, so black is a very dark gray.

An **OLED** has no lamp. Each pixel makes its own light, and a black pixel is simply off.

![Diagram of the path of light in four panels. In LCD and RGB Mini-LED sets a zone of LEDs shines through polarizers, liquid crystal and color filters, and the last polarizer stops the light of a black pixel, except for a small leak. In WOLED and QD-OLED sets each pixel makes its own light and a black pixel is off. QD-OLED has no polarizer](../assets/charts/panel-layers.svg)

Our drawing, simplified and not to scale, based on [Huang and others, 2020](https://doi.org/10.1038/s41377-020-0341-9), [RTINGS](https://www.rtings.com/tv/learn/panel-overview) and a [QD-OLED teardown](https://displaydaily.com/palomaki-lights-up-in-blue-white-and-uv-the-qd-oled-structure/).

"LED TV" and "QLED" are both LCDs. LED is the lamp; QLED usually means a layer that improves color ([RTINGS](https://www.rtings.com/tv/learn/panel-overview)). ❌ "QLED is a kind of OLED" is a common mistake.

## At a glance

| | LCD, no zones | Mini-LED | RGB Mini-LED | WOLED | QD-OLED |
|---|---|---|---|---|---|
| Black in the dark | Gray | Deep, with halos | Deep, with halos | Perfect | Perfect |
| Black in a lit room | Depends on the screen finish | Depends on the screen finish | Depends on the screen finish | Good, best of the OLEDs | Turns gray |
| Small highlights | Weak | Very bright | Very bright | Bright | Bright |
| Whole screen bright | Medium | Bright | Brightest | Weakest | Weakest |
| Strong, bright colors | Depends on the backlight | Good | Very good | Good, paler when very bright | Very good |
| From the side | VA poor, IPS and ADS good | VA poor, IPS and ADS good | VA poor, IPS and ADS good | Very good | Best |
| Motion | Some blur | Some blur | Some blur | Sharp, 24 fps looks more jerky | Sharp, 24 fps looks more jerky |
| Burn-in | None seen in tests | None seen in tests | None expected, still being tested | Possible | Possible |
| Price | Lowest | Low to high | Medium to high | Medium to high | Medium to high |

This is our summary of the measurements and reviews linked in the sections below. Single models can break the pattern, so read the review of the exact TV.

## Black, contrast and halos

### VA or IPS

Two families of LCD exist. **VA** panels block light better. **IPS** and the similar **ADS** panels keep their picture when seen from the side, but black is grayer ([RTINGS](https://www.rtings.com/tv/learn/ips-led-vs-va-lcd)).

**Contrast** says how many times brighter white is than black. A typical VA panel reaches about 5,000:1, an IPS-type panel about 2,000:1 ([Huang and others, 2020](https://doi.org/10.1038/s41377-020-0341-9)). ✅ Three VA TVs of 2026 measured 2,917:1, 4,540:1 and 4,894:1 with local dimming off (FlatpanelsHD: [Sony Bravia 9 II](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146), [Hisense UR9S](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1794468664), [TCL C8L](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1788246667)).

### Where the lamps are

- **Edge-lit:** a row of LEDs along one side. Thin, uneven, and the [least durable](#how-long-they-last).
- **Direct-lit:** LEDs behind the whole screen, all working together.
- **Local dimming (full array):** LEDs behind the screen, divided into zones that dim separately. **Mini-LED** is the same idea with many small LEDs, so there can be thousands of zones.

⚠️ "Mini-LED" on the box promises nothing. RTINGS found a TV sold as Mini-LED whose edge-lit dimming "barely does anything" ([RTINGS](https://www.rtings.com/tv/learn/panel-overview)).

### Why bright things have a halo

A 4K screen has 8.3 million pixels. A good Mini-LED has one or two thousand zones, so one zone serves thousands of pixels. To show a star, the whole zone must light up, and the black pixels around the star leak a little of that light. This is a **halo**, or **blooming**.

![Chart of the calculated glow around a 5 millimeter spot of 1,000 nits on a 65 inch LCD. With 72 zones it spreads more than 15 centimeters to each side, with 1,530 zones about 4, with 20,736 zones about 1. The glow next to the spot is about 0.2 nits in all three cases. On an OLED it is zero](../assets/charts/panel-halo.svg)

Our calculation, with a model based on [Tan and others, 2018](https://doi.org/10.1364/OE.26.016572). Zone counts are those of real TVs; the 65-inch size and the 5,000:1 contrast are the same for all three.

- **More zones** make the halo smaller.
- **A panel with better contrast** makes it fainter.
- **Good processing** counts as much as the number of zones ([RTINGS](https://www.rtings.com/tv/tests/picture-quality/lighting-zones)).
- **From the side** the halo is easier to see ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146)).

✅ Even a 98-inch TV with 20,736 zones still showed halos around small bright objects. Each of its zones covers 400 pixels ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1781866966)).

<details markdown="1">
<summary>For experts: how many zones are enough, and why contrast figures disagree</summary>

- **The model.** Each zone gives a uniform patch of light, blurred by a Gaussian with a sigma of 0.4 zone widths. Black is the backlight divided by the native contrast: 1,000 / 5,000 = 0.2 nits. Real TVs also raise the zones nearby and hold some highlights back, so real halos are wider or fainter.
- ⚠️ "200 zones are enough." Tan and others found that about 200 zones make the halo invisible with a 5,000:1 panel, about 3,000 with 2,000:1, and that even 10,000 are too few with 1,000:1. The test used 11 people, simulated pictures and phones held at 25 cm. For a 65-inch TV they scale the 5,000:1 result to 364 zones seen from 1.98 m, and 858 from 1.29 m. Reviewers still see halos with far more, on harder scenes.
- **Contrast with dimming on depends on the test picture.** The same Bravia 9 II gave 10,428:1 on a checkerboard ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146)) and 272,200:1 on the RTINGS picture ([RTINGS](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled)). Compare numbers only within one lab.
- **Zone counts.** 51 × 30 = 1,530 for the 65-inch Bravia 9 II, 60 × 34 = 2,040 for the 65-inch TCL C8L, 44 × 24 = 1,056 for the 65-inch Hisense UR9S (FlatpanelsHD). The 72 zones are those of the Hisense H8G, a TV in the RTINGS durability test, counted [when it was taken apart](https://www.rtings.com/tv/tests/longevity-burn-in-test-updates-and-results).

</details>

## What a lit room does to black

In the dark, all OLEDs have the same perfect black. With the lights on, the screen reflects some of the light in the room, and that light is added to black.

![Chart of contrast against room light for a 200 nit white. At 10 lux a WOLED has about 57,000 to 1, a QD-OLED 8,200 and an LCD without local dimming 4,500. At 100 lux they have 5,700, 820 and 2,600. At 1,000 lux 570, 83 and 510](../assets/charts/panel-room-light.svg)

Our calculation from the black levels that [RTINGS](https://www.rtings.com/tv/learn/qd-oled-vs-woled) measured at 1,000 lux, roughly a bright living room by day. About 100 lux is [more typical of homes](10-room-and-distance.md#light-in-the-room). ⚠️ The LCD line is an estimate: we assumed a screen that reflects as little as the LG G5's.

✅ At 1,000 lux RTINGS measured these blacks in 2025:

| TV | Panel | Black at 1,000 lux |
|---|---|---|
| LG C5 | WOLED | 0.23 nits |
| LG G5 | WOLED, four layers | 0.35 nits |
| Samsung S95F | QD-OLED, matte | 2.44 nits |

**Why QD-OLED is different.** WOLED screens have a **polarizer**, a film that traps the light coming from the room. QD-OLED screens leave it out, to be brighter. Black then turns gray, often with a pink or purple tint ([RTINGS](https://www.rtings.com/tv/learn/panel-overview)). In the evening with the lights off, the difference is gone.

**Glossy or matte?** A glossy screen reflects like a mirror: you see the lamp, but black next to it stays dark. A matte screen spreads the reflection: no sharp lamp, but a wider gray veil ([RTINGS](https://www.rtings.com/tv/learn/research/screen-finish-reflection-handling)). Moving the lamp works better than either.

<details markdown="1">
<summary>For experts: the formula, the reflections and the polarizer</summary>

- **Formula.** Contrast = (white + reflected) / (panel black + reflected), as in [Chen, Tan and Wu, 2017](https://doi.org/10.1364/OE.25.033643). We scale the reflected light in proportion to the lux on the screen, as RTINGS does in its own graphs ([method](https://www.rtings.com/tv/tests/picture-quality/black-level-raise)).
- **Lux on the screen, not on the sofa.** The reference room for grading has about 10 lux ([ITU-R BT.2035](https://www.itu.int/rec/R-REC-BT.2035)).
- **Diffuse reflectance.** Treating the screen as a perfect diffuser, 2.44 nits at 1,000 lux is about 0.8 % and 0.35 nits about 0.1 % (π × nits / lux). Mirror reflections are not included; they depend on what stands in front of the TV.
- **A cross-check.** The LG G5 is certified for black below 0.24 nits at up to 500 lux ([TechRadar](https://www.techradar.com/televisions/lg-g5-review)). Our line gives 0.18 at 500 lux.
- **The price of the polarizer** may be up to half of the light, according to reports quoted by [RTINGS](https://www.rtings.com/tv/learn/qd-oled-vs-woled). WOLED TVs with a micro lens layer (MLA) raise black a little more than those without ([RTINGS](https://www.rtings.com/tv/learn/research/screen-finish-reflection-handling)).
- ⚠️ "In a bright room OLED contrast is useless" goes too far: the measured WOLEDs keep more than 500:1 at 1,000 lux, if no lamp is mirrored in the screen.

</details>

## Brightness: a small lamp or a snowy field

Every bright TV has two brightness figures. A small white area can be very bright. When the whole screen is white, power and heat become a limit and the TV dims itself. On OLEDs this is called **ABL** (automatic brightness limiter).

![Chart of HDR brightness of six 2026 TVs, on the whole screen and on 10 percent of it. Hisense UR9S 1,015 and 3,271 nits; Sony Bravia 9 II 933 and 3,974; TCL C8L 674 and 3,764; LG G6 471 and 2,481; Samsung S95H 458 and 2,704; Philips OLED811 271 and 1,570](../assets/charts/panel-brightness.svg)

✅ Measured by FlatpanelsHD in the most accurate HDR mode of each TV: [Hisense UR9S](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1794468664), [Sony Bravia 9 II](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146), [TCL C8L](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1788246667), [LG G6](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1777546841), [Samsung S95H](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1782798971), [Philips OLED811](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1787734361).

**For films this matters less than it seems.** Bright parts are usually small, and there a good OLED has plenty. Full-screen brightness helps with snow, sport and daylight.

⚠️ The numbers on the box are usually higher. LG Display announced 4,000 nits for its 2025 four-layer panel ([TechRadar](https://www.techradar.com/televisions/lg-displays-new-4-000-nit-four-stack-oled-panel-means-brighter-and-better-oled-tvs)); the LG G5 that uses it measured 2,268 nits on 10 % of the screen in Filmmaker Mode ([TechRadar](https://www.techradar.com/televisions/lg-g5-review)).

## Color

All good TVs of today cover nearly all of [P3](03-color.md#gamut-which-colors), the range films use. They differ in very bright, very strong colors.

- **LCD:** color depends on the backlight, not on VA or IPS. White LEDs with ordinary phosphors cover about 50 % of the wide BT.2020 range, those with a better red phosphor called **KSF** 70–80 %, and **quantum dots** 80–90 % ([Huang and others, 2020](https://doi.org/10.1038/s41377-020-0341-9)). Quantum dots are tiny crystals that turn blue light into pure red and green.
- **WOLED:** filters remove part of the white light, so a fourth, white subpixel adds brightness. Very bright colors look paler.
- **QD-OLED:** quantum dots turn blue light into red and green, with no white subpixel. Bright colors stay strong.

✅ RTINGS compares each TV with an ideal 10,000-nit, BT.2020 one. This is how much of it they cover:

| TV | Panel | Share |
|---|---|---|
| Sony Bravia 9 II (2026) | RGB Mini-LED | [71.8 %](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled) |
| Samsung S95H (2026) | QD-OLED | [67.3 %](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled) |
| Samsung S95F (2025) | QD-OLED | [63.4 %](https://www.rtings.com/tv/learn/qd-oled-vs-woled) |
| LG G5 (2025) | WOLED, four layers | [53.4 %](https://www.rtings.com/tv/learn/qd-oled-vs-woled) |
| LG C5 (2025) | WOLED | [40.0 %](https://www.rtings.com/tv/learn/qd-oled-vs-woled) |

RTINGS adds that, on calibrated TVs, you will not notice much difference with ordinary films.

### RGB Mini-LED and "Micro RGB"

These TVs replace the blue lamps with red, green and blue ones. They are **still LCDs**, with zones and halos. The aim is better color, not better black. Sony calls its version *True RGB* ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)).

- ✅ **Very bright.** In 2026 even the dimmest RGB Mini-LED tested by RTINGS beat the brightest OLED on a full white screen ([RTINGS](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled)).
- ⚠️ **Colors can mix.** A white detail in a zone lit mostly in red can turn reddish. RTINGS calls it *color crosstalk*, and halos can be tinted too. Colored subtitles make it worse, so keep them white ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)). How much depends on the model: FlatpanelsHD found it was "not a major issue" on the Bravia 9 II.
- ❌ "Micro RGB is MicroLED": no. RTINGS says it is the same thing as RGB Mini-LED under another name.
- **"SQD Mini-LED"** (TCL) is the rival idea: blue lamps with improved quantum dots. FlatpanelsHD puts its P3 coverage only 1–2 % below RGB sets ([TCL C8L](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1788246667)).

<details markdown="1">
<summary>For experts: what is inside each panel</summary>

- **WOLED layers.** Older panels stack blue, yellow and blue emitters. The new ones split the yellow into red and green, for four layers ([LG Display](https://www.lgdisplay.com/eng/technology/tandem-woled), manufacturer). Names: *Primary RGB Tandem*, *four-stack*. The generation in between used three layers plus **MLA**, a sheet of microscopic lenses that lets more light out; the four-layer panels no longer need it ([TechRadar](https://www.techradar.com/televisions/lg-displays-new-4-000-nit-four-stack-oled-panel-means-brighter-and-better-oled-tvs)).
- **QD-OLED layers.** Samsung Display says its panels went from four to five light-emitting layers (*Penta Tandem*), with 1.3 times the efficiency and twice the life ([Guru3D](https://www.guru3d.com/story/samsung-display-brands-fivelayer-qdoled-as-pentatandem-premium-tech/)). ❓ These are the maker's figures.
- ⚠️ **"QD-OLED has no color filter."** This is often written. A [teardown of a 2022 Samsung S95B](https://displaydaily.com/palomaki-lights-up-in-blue-white-and-uv-the-qd-oled-structure/) found one above the quantum dots. It is not what makes the colors: it cleans up leftover blue and stops room light from exciting the dots.
- ⚠️ **RGB Mini-LED still uses color filters.** Some articles say they are no longer needed. FlatpanelsHD explains that the zone gives colored light, and the filters still make the final color of each pixel.
- **Fewer zones with RGB.** RTINGS gives the example of a chip that controls 15,000 LEDs: that is 15,000 white zones, or 5,000 RGB ones.
- **Crosstalk, measured.** Adding a white cross to the test pattern cut the color range of a Samsung R95H by about 6 %, and that of the older QN90F by almost nothing ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)).
- **Cheaper "RGB".** Some sets have no red LED: the TCL RM7L uses blue, green and blue, with a red phosphor on one of the blue ones (RTINGS).

</details>

## Motion: sharp or smooth

An OLED pixel changes almost instantly, while liquid crystal needs some milliseconds. So sport and games are sharper on an OLED.

With films the same speed is a drawback. At 24 frames per second each picture stays still for 42 ms, then jumps. An LCD blurs the jump a little, an OLED shows it. This is [stutter](02-frame-rate-and-motion.md#judder-stutter-and-what-you-can-do), and ✅ RTINGS finds it on every OLED ([RTINGS](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled)). It is not a defect, and it is stronger on bright pictures.

VA panels have their own problem: dark tones change slowly and can leave a smear ([RTINGS](https://www.rtings.com/tv/tests/motion/motion-blur-and-response-time)).

<details markdown="1">
<summary>For experts: why a fast pixel does not remove all blur</summary>

Every modern TV holds each picture until the next one, and your eye keeps moving. That blurs motion even if the pixel is instant. At 60 frames per second the calculated blur time is 13.3 ms for an ideal pixel and 13.5 ms for an LCD that responds in 2 ms ([Huang and others, 2020](https://doi.org/10.1038/s41377-020-0341-9)). Slower LCDs do worse.

</details>

## Seen from the side

VA panels lose contrast and color as you move to the side. IPS and ADS hold up better, and OLEDs best of all, with QD-OLED slightly ahead ([RTINGS on angles](https://www.rtings.com/tv/tests/picture-quality/viewing-angle), [on QD-OLED](https://www.rtings.com/tv/learn/what-is-qd-oled)). No setting fixes this. With a VA TV, put the film seats in front and turn the screen toward you.

## Uneven screens and bands

- **Dirty screen effect:** faint patches on a plain color, visible when the camera pans over a pitch or a sky. More common on LCDs. It varies from unit to unit, and [no setting corrects it](https://www.rtings.com/tv/tests/picture-quality/gray-uniformity-dirty-screen-effect-dse).
- **Lines in near-black** on some OLEDs: check a very dark gray picture in a dark room while you can still return the TV.
- **Banding in dark gradients** on some WOLEDs with the four-layer panel. FlatpanelsHD found it on 2025 models, and much less on the [LG G6](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1777546841) with *Smooth Gradation* at its lowest level. That is one of the [justified exceptions](../settings/settings-explained.md#picture-enhancements) to "everything off".

Much of the banding you see is in the film itself, not in the panel ([why](01-image-pipeline.md#banding-is-not-a-gamut-problem)).

## Burn-in, without panic

**Burn-in** is uneven wear. Where a bright logo stays for thousands of hours, those pixels age more and a ghost of it remains.

✅ RTINGS ran 100 TVs for almost three years on a news channel, at maximum brightness. Most reached about 18,000 hours, the same as ten years at five hours a day.

- **Every OLED burned in**, mainly where the news banner and logo stood ([results](https://www.rtings.com/tv/learn/longevity-failures)).
- **Parts of the screen with changing pictures showed no visible burn-in** ([RTINGS, 2026](https://www.rtings.com/tv/learn/oled-burn-in-not-improved-as-expected)).
- ⚠️ **Newer is not clearly safer.** OLEDs of 2020–2023 did no better than a 2017 one after 10,500 hours. They were much brighter, though, and each ran at its own maximum.
- ❓ **The newest panels are an open question.** In a new test, a Samsung S95H and an LG G6 already showed permanent marks after about 600 hours of the same news channel ([RTINGS, 3 November 2026](https://www.rtings.com/tv/learn/longevity-3-0)). That is one unit of each, in a deliberately hard test.
- ❓ **Direct sunlight** may also mark an OLED, even when it is off. In a quick RTINGS trial, 4.5 hours of ultraviolet light left a ring that disappeared after a cleaning cycle. A long test by a window has just started ([RTINGS](https://www.rtings.com/tv/learn/longevity-3-0)). Until then, close the curtains when the sun falls on the screen. 💬

**In practice:** for films and series RTINGS considers burn-in unlikely. The risk is real for all-day news, a computer desktop or one game with fixed graphics. Then lower the brightness, or choose an LCD.

Don't cut the power to an OLED every night. It runs its cleaning cycle in standby: Sony TVs start it only after four hours off ([RTINGS](https://www.rtings.com/tv/tests/longevity)).

## How long they last

✅ In the same test 20 TVs failed completely and 24 partly ([RTINGS, 2025](https://www.rtings.com/tv/learn/longevity-failures)).

| Type | What happened |
|---|---|
| OLED | Few failures, apart from burn-in. RTINGS concludes they last the longest |
| LCD with zones (full array) | About 25 % had LED failures, often in a single zone |
| LCD without local dimming, edge or direct | Almost 60 % failed, partly or completely |

After 10,000 hours, 7 of 11 edge-lit TVs had visible uneven patches, against 14 of 71 other LCDs ([RTINGS](https://www.rtings.com/tv/learn/research/thin-lcd-tvs-break-faster-under-prolonged-use)). The cause is heat packed into a thin edge. Price did not predict life.

Remember the limits: one unit of each model, always at maximum brightness. A lower brightness means less heat and less wear, on every type.

## Energy

- The European label gives **two classes**, one for normal video and one for HDR. HDR can use twice as much ([European Commission](https://energy-efficient-products.ec.europa.eu/product-list/electronic-displays_en)).
- The class compares power with **screen area**, so a large TV can have a better class than a small one and still use more. Look at the kWh.
- The test uses the TV [as it comes out of the box](../settings/settings-explained.md#energy-saving-and-light-sensor), which is often a dim mode. A cinema mode can use more.
- ✅ Adjusted for size, OLEDs of 2025–2026 use about 33 % less power than those of 2020–2021 ([RTINGS](https://www.rtings.com/tv/learn/oled-burn-in-not-improved-as-expected)).

## Projectors, laser TV and MicroLED

**Projectors.** They give a very large picture. The screen is white, so any light in the room lands on it and becomes the black of your film. Our calculation: a 2,000-lumen projector on a plain 100-inch screen gives about 230 nits, and just 10 lux of room light raises black to about 3 nits. That is a contrast of about 70:1. In a truly dark room a good projector is a joy; with lights on, a TV wins.

**Laser TV** is a projector that stands a few centimeters from the wall, with a laser as its lamp. TechRadar compared a Hisense one with a 100-inch Mini-LED TV: it preferred the projector for dark films with the curtains closed, and the TV with the curtains open ([TechRadar, 2024](https://www.techradar.com/televisions/home-theater/want-a-big-home-theater-screen-on-a-budget-i-tested-a-100-inch-tv-and-a-100-inch-ultra-short-throw-projector-side-by-side-and-heres-what-i-learned)). 💬 One reviewer, by eye.

**MicroLED** has a tiny LED for each subpixel, over 24 million on a 4K screen. It switches off pixel by pixel like an OLED ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)). It is also extremely expensive: Samsung's 2024 models started at $110,000 ([Engadget](https://www.engadget.com/a-110000-microled-tv-in-this-economy-144340352.html)).

<details markdown="1">
<summary>For experts: the projector arithmetic</summary>

A 100-inch 16:9 screen measures 2.21 × 1.25 m, or 2.76 m². For a matte white screen with a gain of 1, nits = lumens / (π × area): 2,000 / (3.14 × 2.76) ≈ 231. Room light gives nits = lux / π, so 10 lux become 3.2 nits. The contrast is (231 + 3.2) / 3.2 ≈ 74:1, even before counting the projector's own black. Dark screens that reject side light do better than this; we have not checked by how much ❓.

</details>

## Which panel do I have?

1. **Look up the exact model** in a review. The panel can change with the size. ✅ The 2026 Samsung S95H is QD-OLED at 55, 65 and 77 inches, but WOLED at 48 and 83 ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1782798971)).
2. **In Europe, scan the QR code** on the energy label. The public database it opens also lists the panel technology ([European Commission](https://energy-efficient-products.ec.europa.eu/product-list/electronic-displays_en)).
3. **LCD or OLED?** Show a black picture in a dark room. If the screen glows, it is an LCD. An LCD with zones can also go fully dark, so add a small white object and look for the halo.
4. **VA or IPS?** Walk to the side. If colors fade quickly, it is probably VA.
5. **WOLED or QD-OLED?** Photograph a white area from very close. Subpixels in a triangle mean QD-OLED, in a row WOLED ([RTINGS](https://www.rtings.com/tv/learn/what-is-qd-oled)).

## Choosing one for films

💬 Our advice, based on the measurements above:

| Your situation | Look for | Avoid |
|---|---|---|
| You watch at night with the lights off | Any OLED, WOLED or QD-OLED | LCD without local dimming |
| Some lamps on in the evening | WOLED, or QD-OLED with the lamps kept away from the screen | IPS or ADS without zones |
| A bright living room, mostly by day | Mini-LED with many zones, or a bright WOLED | QD-OLED if gray blacks bother you |
| Seats far to the side | OLED | VA |
| News or a computer on screen all day | Mini-LED or another LCD with zones | OLED |
| A tight budget | An LCD with real local dimming (full array) | Edge-lit sets; "HDR" and "Mini-LED" as mere labels |

**Then check four measurements** in a review of the exact model: contrast with local dimming on, brightness on 10 % and on 100 % of the screen, black level in a lit room, coverage of P3. The [HDR label on the box](04-hdr.md#the-hdr-label-on-the-box) tells you nothing about them.

A larger screen in the right place can matter more than the type of panel, and even the best panel needs the [right picture mode](../settings/settings-explained.md#picture-mode).
