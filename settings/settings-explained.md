# TV settings

> What each setting on your TV does, what to choose, and what goes wrong if you leave it alone. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#reliability-labels).

## What to do

Go down this list in order. "Dark room" means the evening with the lights off or nearly off. "Bright room" means daylight or lamps on.

| Setting | Dark room | Bright room | Where |
|---|---|---|---|
| [Picture mode](#picture-mode) | Filmmaker Mode, or Cinema / Movie | The same, or the brighter cinema mode if your TV has two | <span class="on-tv">TV</span> |
| [Motion smoothing](#motion-smoothing) | Off | Off | <span class="on-tv">TV</span> |
| [Picture size](#overscan-and-aspect) | The one that cuts nothing | The same | <span class="on-tv">TV</span> |
| [Energy saving and light sensor](#energy-saving-and-light-sensor) | Off | Off | <span class="on-tv">TV</span> |
| [Panel brightness](#panel-brightness) | Low: white must not dazzle you | Higher, until the picture is clear | <span class="on-tv">TV</span> |
| [Black level](#brightness-black-point) | Factory value, checked with a pattern | The same | <span class="on-tv">TV</span> |
| [HDMI black level](#hdmi-black-level-range) | Auto | Auto | <span class="on-tv">TV</span> <span class="on-box">Box</span> |
| [Contrast](#contrast) | Factory value of the cinema mode | The same | <span class="on-tv">TV</span> |
| [Sharpness](#sharpness) | 0 on most brands, 50 on most Sony TVs | The same | <span class="on-tv">TV</span> |
| [Color temperature](#color-temperature) | The warmest neutral option, such as *Warm 2* | The same | <span class="on-tv">TV</span> |
| [Gamma](#gamma) | BT.1886 or 2.4 | 2.2 | <span class="on-tv">TV</span> |
| [Local dimming](#local-dimming) (some LCD TVs) | High, one step down if halos bother you | High | <span class="on-tv">TV</span> |
| [Picture enhancements](#picture-enhancements) | Off | Off | <span class="on-tv">TV</span> <span class="on-box">Box</span> |
| [Enhanced HDMI format](#enhanced-hdmi-format) | On for the port of your player | The same | <span class="on-tv">TV</span> |
| [Match frame rate and dynamic range](#match-frame-rate-and-dynamic-range) | On | On | <span class="on-box">Box</span> |
| [HDR tone mapping](#hdr-tone-mapping) | Off or *Static* | *On* or *Active*, if the film looks too dark | <span class="on-tv">TV</span> |

**Three things to know before you start:**

1. **Your TV has several sets of values, not one.** Normal video (SDR) and high dynamic range (HDR10, HDR10+, Dolby Vision) are stored separately, and so is each picture mode. Change a setting while the right kind of film is playing.
2. **The names change with the brand.** We give a few examples here. Look for yours in [Menu names by brand](names-by-brand.md), or on [your TV's own page](../tvs/README.md).
3. **Using a box?** Everything marked TV stays on the TV. Start a film on the box first, then open the TV's menu: many TVs keep separate values for each HDMI port. [TV or box](tv-or-box.md) has the steps.

---

## Picture mode

**Set it to:** *Filmmaker Mode*. If your TV doesn't have it: *Cinema*, *Movie* or *Professional*. The same mode works in a dark and in a bright room; if your TV offers a second, brighter cinema mode, use that one by day.

**What it does.** A picture mode is a ready-made package of all the settings on this page. *Vivid* and *Standard* are made to stand out in a shop. The cinema modes are made to show the film as its makers approved it.

**If you leave it.** The TV usually starts in a shop-like mode: bluish white, colors that are too strong, artificial outlines, films that move like a live broadcast. This one choice fixes most of that.

At first the cinema mode looks dull and yellowish. Watch for ten minutes before you judge: your eyes [get used to it](../wiki/03-color.md#why-the-eye-cant-judge-white). If it is really too dark, raise the [panel brightness](#panel-brightness) instead of going back to *Vivid*.

For sport, news and games use a different mode. Then your film settings stay untouched.

<details markdown="1">
<summary>For experts: what Filmmaker Mode requires, and similar modes</summary>

- ✅ Filmmaker Mode is a trademark of the UHD Alliance, introduced in 2019. It turns off motion interpolation, sharpening, noise reduction and other "enhancements" ([FAQ](https://filmmakermode.com/faq/)). It also asks for a D65 white, the original frame rate and shape, and no overscan unless the content asks for it ([What Hi-Fi](https://www.whathifi.com/advice/what-is-filmmaker-mode-is-it-any-good-and-should-you-turn-it-on), [TechCrunch, 2019](https://techcrunch.com/2019/08/29/filmmaker-mode-will-automatically-turn-off-all-the-dumb-motion-smoothing-and-noise-reduction-on-new-tvs)). It covers SDR and HDR.
- **It is not calibration.** Processing is off, but each panel still leaves the factory with small errors ([why](../wiki/03-color.md#differences-between-identical-tvs)).
- ✅ **"Filmmaker Mode is dark."** The UHD Alliance agrees: the mode works in surroundings of about 5 nits, and in brighter rooms viewers lose shadow detail ([white paper, October 2025](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf)). Its answer is a [correction for room light](#energy-saving-and-light-sensor), not a different mode.
- **Modes of the streaming services.** Some TVs, such as recent Sony ones, switch by themselves to *Netflix Adaptive Calibrated Mode* or *Prime Video Calibrated Mode*. 🎬 They aim at the same accuracy, often with a light sensor ([Digital Trends, 2024](https://youtu.be/c5kzlI6dqyg?t=631)).
- 🎬 Some TVs also change the *color* of white with the room light inside Filmmaker Mode ([Digital Trends, on a Hisense](https://youtu.be/c5kzlI6dqyg?t=487)). That moves away from D65 on purpose. Turn it off if you want the reference.
- 💬 In one video a 20-year-old plasma "looks better" than new TVs in Filmmaker Mode ([video 16:44](https://youtu.be/Ki1QMLMkt0A?t=1004)). It is an impression filmed by a camera, without measurements.

</details>

---

## Motion smoothing

**Set it to:** Off for films and series, in a dark and in a bright room. For sport, choose what you like.

Examples of names: *TruMotion* (LG), *Picture Clarity* (Samsung), *Motionflow* (Sony), *Intelligent Frame Creation* (Panasonic), *Motion styles* (Philips), *Motion Clarity* (TCL), *Ultra Smooth Motion* (Hisense).

**What it does.** A film has 24 pictures per second. The TV invents extra ones and puts them in between, to make movement smoother.

**If you leave it.** Films look like a soap opera or a live broadcast. You may also see tears or halos around people who move. This is the "soap opera effect".

**If films look jerky with it off,** first check that your player sends films [at their own speed](#match-frame-rate-and-dynamic-range). If slow camera movements still bother you, try the **lowest** step: *Cinematic Movement* on LG, *Judder Reduction* at 1 to 3 on Samsung, *Smoothness (Film)* on Sony. It does invent pictures, but few. That is your choice to make, not a mistake.

**Check it** with our [test files](../wiki/16-test-files.md) [0.6a](../wiki/tests/0-start-here.md#t0-6a) and [4.8](../wiki/tests/4-motion.md#t4-8): the second shows what each fault looks like.

Some TVs also have an item such as *LED Motion Clear* or *Clear Motion*. It switches the light of the screen off for an instant between pictures. Movement looks sharper, but the picture gets darker and can flicker. Leave it off for films.

<details markdown="1">
<summary>For experts: judder, stutter and a popular contradiction</summary>

- ✅ Filmmaker Mode switches interpolation off ([FAQ](https://filmmakermode.com/faq/)). Films are normally exposed for 1/48 of a second per picture, and that blur is part of their look ([more](../wiki/02-frame-rate-and-motion.md#shutter-angle-and-motion-blur)).
- ⚠️ One explainer tells you to "stay away from motion smoothing" ([video 33:32](https://youtu.be/Ki1QMLMkt0A?t=2012)) and also to turn on *de-judder* ([video 11:54](https://youtu.be/Ki1QMLMkt0A?t=714)). They are the same technology at different strengths.
- ⚠️ It also blames 3:2 pulldown for the jerkiness. A 120 Hz TV that receives 24p shows every picture five times, so there is no pulldown ([the chart](../wiki/02-frame-rate-and-motion.md#24-50-and-60-hz)). What is left is *stutter*, which fast panels such as OLED make more visible ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence)).
- **A similar name for a different thing.** Some brands have an item that shows 24p evenly and invents nothing: *Real Cinema* on LG, *CineMotion* on Sony, called *Film mode* in Europe. ✅ RTINGS recommends keeping it on ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=383)). On Sony the interpolation is *Motionflow › Smoothness (Film)*, which works "by using frame interpolation" ([Sony](https://helpguide.sony.net/tv/naep2/v1/en/contents/TP1002101663.html)).

</details>

---

## Overscan and aspect

**Set it to:** the option that shows the whole picture, in every room: *Just Scan* (LG), *16:9 Standard* or *Fit to Screen* (Samsung), *Full pixel* (Sony), *Original* (Philips), *Overscan: Off* (most others).

**What it does.** *Overscan* enlarges the picture a little and hides its edges. It is a leftover from the age of picture tubes, when the edges were often untidy. *Zoom* and *Wide* go further and cut or stretch the picture.

**If you leave it.** You may lose a strip on all four sides, and the whole picture becomes softer because the TV has to redraw it at another size.

**Black bars are not a fault.** Many films are wider than a TV. The bars are what is left over, and removing them means cutting off the sides of the film. [Aspect ratios and black bars](../wiki/05-aspect-ratios.md) has the pictures.

To check, play [test pattern 3](../wiki/08-calibration.md#3-sharpness-and-cut-off-edges): you should see its outermost white line on all four sides.

<details markdown="1">
<summary>For experts: when the item is missing or gray</summary>

- ✅ Filmmaker Mode allows overscan only when the content asks for it ([What Hi-Fi](https://www.whathifi.com/advice/what-is-filmmaker-mode-is-it-any-good-and-should-you-turn-it-on)). On the Panasonic we checked, the shape of the picture is locked in that mode ([details](../wiki/05-aspect-ratios.md#what-to-do)).
- Philips: *Original* loses nothing, while *Fit to screen* and *Fill screen* enlarge the picture, according to the manual. So the same words can mean opposite things on two brands.
- Bars do not harm an OLED in normal use: see [Bars and OLED burn-in](../wiki/05-aspect-ratios.md#bars-and-oled-burn-in)

</details>

---

## Energy saving and light sensor

**Set it to:** Off, in a dark and in a bright room. One exception: the room-light correction **inside Filmmaker Mode**, which you can leave on.

**What it does.** Energy saving lowers the light of the screen. The light sensor changes it during the day, as the room gets brighter or darker. Look for these items outside the Picture menu too, under *General* or *Power*.

**If you leave it.** The picture can be much darker than it should be, or change while you watch. ✅ On one LG TV, white fell from 170 to **92 nits** in a dark room with the factory setting, and the highlights of HDR films from 640 to **300**. The saving was about 6 W ([HDTVTest, 2022](https://youtu.be/AiL6ZJXta4U?t=143)). (A *nit* is the unit of brightness of a screen.)

**A warning is normal.** When you choose a cinema mode, the TV may tell you that it will use more power. European rules require that message. Confirm it.

**Prefer not to think about it?** If the same TV is used by day and by night and nobody wants to change the settings, a light sensor is a reasonable compromise. The film will be a little less exact. 💬

<details markdown="1">
<summary>For experts: the approved correction, the EU rule, and where the items hide</summary>

- ✅ **Filmmaker Mode 1.1 (2025)** includes a correction for room light. It opens up the shadows with a change of gamma only, without raising black or changing white and colors. Hollywood colorists set it and 31 members of the ASC and the Colorist Society checked it. It is in "some displays that shipped in 2025" ([UHD Alliance](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf); [the numbers](../wiki/03-color.md#why-filmmaker-mode-looks-dark)). On LG it is called *FILMMAKER MODE Ambient Light*. ⚠️ It is only as good as the TV's sensor. If you see the brightness jump, turn it off.
- ✅ **Why the factory picture is dim.** In the European Union the energy label is measured in the "normal configuration", the one the TV starts with. Choosing a mode that uses more must show a warning ([Regulation (EU) 2019/2021, Annex II](https://www.legislation.gov.uk/eur/2019/2021/annex/II), UK copy).
- **Where to look.** LG: *General › Energy Saving*. Samsung: *Brightness Optimisation*, stored for each picture mode, and *Adaptive Picture*. Sony: *Auto adjust according to ambient light*, or *Light sensor*. Philips (2025): *Light level optimisation* and three similar items, in the *Picture* menu.
- **Items that move with the film.** *Motion Lighting* and similar functions dim the picture when little moves. They belong here too: off.

</details>

---

## Panel brightness

**Set it to:** dark room: low, so that a white scene is comfortable to look at (about 100 nits). Bright room: higher, until the picture looks clear (about 200 nits, or more by day). This is for normal video. [In HDR](#hdr-tone-mapping) leave it where it is, usually at the maximum.

Examples of names: *Backlight*, *OLED Pixel Brightness* (LG), *OLED contrast* (Philips), *Luminance Level* (Panasonic). On recent Samsung, Sony and TCL TVs it is simply *Brightness*.

**What it does.** It sets how much light the whole screen gives, like the dimmer of a lamp. Colors and shadows keep their proportions.

**If you leave it.** In the dark, a screen that is too bright tires your eyes and makes the blacks of an LCD look gray. In daylight, a screen that is too dim looks flat.

**It is the first thing to touch in a bright room**, because it changes nothing else.

⚠️ **The most common mix-up on this page:** on some TVs *Brightness* means the light of the screen, on others it means the [black level](#brightness-black-point). To find out, change it a lot during a bright scene. If the **whites** change clearly, it is the light. If mostly the **dark parts** change, it is the black level.

**No meter?** In the evening, find a scene with snow, a cloudy sky or a white page. If you want to squint, go lower. 💬

<details markdown="1">
<summary>For experts: where 100 and 200 nits come from</summary>

- ✅ **100 nits** is the white of the studio reference for normal video, in a room with about 10 lux ([ITU-R BT.2035](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2035-0-201307-I!!PDF-E.pdf)).
- **200 nits** is the value RTINGS uses for a room with some light; its settings pages say which number gives it on each TV, and we repeat it on [our TV pages](../tvs/README.md).
- ✅ For picture tests in a home, the ITU allows any white from 70 to 500 nits, with 200 lux falling on the screen. For its laboratory tests it adds that the brightness "should be adjusted according to the room illumination" ([ITU-R BT.500-15](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.500-15-202305-I!!PDF-E.pdf), sections 2.1.1 and 2.1.2). So there is no single right value for a lit room.
- The numbers in the menu are not nits, and the same number gives a different light on another TV.
- ✅ The same recommendation prefers the backlight control to changing the signal level, because it keeps all the steps of the picture (section 2.1.6.5).
- *Peak Brightness* or *Peak Luminance* lets small bright areas go above the rest. In a dark room, keep the value of the cinema mode. In HDR, use *High*.
- A lower setting also means less heat and less [wear](../wiki/09-tv-panels.md#burn-in).

</details>

---

## Brightness (black point)

**Set it to:** the factory value of the cinema mode, in every room. Then check it with a [test pattern](../wiki/08-calibration.md#1-black-level).

Examples of names: *Black Level* (LG, Panasonic, Sony, TCL), *Shadow Detail* (Samsung), *Brightness* (Hisense and many older TVs).

**What it does.** It decides where black begins. It works on the darkest parts of the picture only.

**If it is wrong.** Too low, and a dark coat becomes a black patch without folds. Too high, and the night sky turns gray.

![Three versions of the black level pattern. Too low, the bars up to 3 percent are lost. Right, only the two bars below black disappear. Too high, black turns gray and all the bars appear](../assets/charts/black-level.svg)

✅ Our calculation. The bars are drawn much brighter here than on a TV.

**How to check it.** With our video pattern, raise the control until you see the two bars marked −2 and −1. Lower it until they just disappear, with the 2 % bar still visible. Do it in the light you watch films in.

If the shadows are too dark only when the lamps are on, don't touch this setting. Use [gamma](#gamma).

**Check it** with [0.4](../wiki/tests/0-start-here.md#t0-4) of our [test files](../wiki/16-test-files.md).

<details markdown="1">
<summary>For experts: the standard, and patterns without bars below black</summary>

- ✅ The pattern is called PLUGE. It has one stripe a little darker than black and one a little lighter. You adjust until the darker one just disappears and the lighter one stays visible, in SDR and in HDR ([ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf), Annex 3). Our [pattern](../wiki/08-calibration.md#1-black-level) has bars at −2 % and −1 %.
- ⚠️ Free patterns on YouTube, and photos, have nothing below black. With those, lower the control until the 2 % bar disappears, then raise it until you can just see it.
- ⚠️ A popular explainer counts from 0 to 255 ([video 02:12](https://youtu.be/6hAVA6_Sczs?t=132)). In video, black is 16 and white is 235. That is why the next setting exists.
- *Shadow Detail*, *Dark Detail* and *Dark Visibility* lift the shadows rather than move black. Their neutral value is 0 or Off.

</details>

---

## HDMI black level (range)

**Set it to:** Auto, on the TV and on the player, in every room. It matters only for devices connected by HDMI.

Examples of names: *HDMI Black Level* (Samsung), *Video Range* (LG), *HDMI video range* (Sony), *HDMI Dynamic Range* (Hisense). On a computer or console: *RGB range*.

**What it does.** There are two ways to number the steps from black to white. Video uses the *limited* one, computers often the *full* one. The TV and the player must use the same.

**If they disagree.** Either the whole picture looks washed out, with gray blacks, or the shadows disappear into black. It happens mostly with computers and game consoles.

**What to do if you see it:** set the player to *YCbCr* or *Automatic* and the TV to *Auto*. If that fails, set both to *Limited* (on the TV it can be called *Low*).

If the item is gray and you can't change it, there is nothing to do. Samsung allows it only for some signals.

<details markdown="1">
<summary>For experts: the numbers</summary>

- With 8 bits, *limited* puts black at 16 and white at 235; *full* uses 0 and 255. Films and streams are limited ([ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf)).
- Limited signal on a TV set to full: black appears as a gray. Full signal on a TV set to limited: everything below 16 and above 235 is cut off ([BGR](https://bgr.com/2158216/what-hdmi-black-level-means-how-to-adjust-it-correctly/)).
- ⚠️ On older LG TVs this item was called *Black Level*, the name LG now uses for the [black point](#brightness-black-point) ([Sound & Vision](https://www.soundandvision.com/content/lg-oled65c8pua-oled-ultra-hdtv-review-settings)).

</details>

---

## Contrast

**Set it to:** the factory value of the cinema mode, in every room. Don't use it to make the picture brighter: that is the job of the [panel brightness](#panel-brightness).

**What it does.** It decides how bright the *whitest* parts of the picture are. Black stays where it is.

**If it is wrong.** Too high, and clouds, snow and wedding dresses become flat white patches. Too low, and the picture looks gray.

**How to check it.** With our [white pattern](../wiki/08-calibration.md#2-white-level), every bar up to **98 %** must be visible. If one melts into the white, lower *Contrast* until it comes back.

In HDR, leave it at the default, usually the maximum.

**Check it** with [0.5](../wiki/tests/0-start-here.md#t0-5) of our [test files](../wiki/16-test-files.md).

<details markdown="1">
<summary>For experts: codes and tints</summary>

- 98 % is code 231 of the 16 to 235 range (our calculation). The last step before white, 234, is hard to see even on a good TV ([AVS HD 709 manual](https://www.w6rz.net/avshd709/Patterns-Manual.pdf)).
- The same manual warns that too much contrast can tint the grays near white.
- On Philips OLED TVs *OLED contrast* is not this setting: it is the [panel brightness](#panel-brightness).

</details>

---

## Sharpness

**Set it to:** the neutral value of your brand, in every room. **0** on LG, Samsung, Panasonic, TCL and Hisense; **50** on most Sony TVs. Some models differ, such as 10 on the LG UN73: [your TV's page](../tvs/README.md) comes first. If you can't find yours, use a [test pattern](../wiki/08-calibration.md#3-sharpness-and-cut-off-edges).

**What it does.** It does **not** add detail. It draws a dark and a light line along every edge, and your eye takes that for sharpness.

![A gray edge from 25 to 75 percent, neutral and with too much sharpness. The filter makes one side dip to 8 percent and the other rise to 92 percent, which looks like an outline](../assets/charts/sharpening.svg)

✅ Our calculation with a common sharpening filter. TVs use their own, so the exact shape differs.

**If you leave it.** Faces look hard, hair looks like wire, and white outlines appear around people and titles. It also makes the defects of weak streams easier to see.

💬 If you like a little more bite on a soft old film, raise it by a small step. Stop when you see outlines from your seat, and go back to neutral for 4K discs.

<details markdown="1">
<summary>For experts: neutral values, and sharpening against compression</summary>

- RTINGS gives 0 for LG, Samsung, TCL, Hisense and Vizio, and 50 for Sony ([calibration guide](https://www.rtings.com/tv/learn/how-to-calibrate-your-tv)). On the Sony BRAVIA 7 and A95L it used 60, on three Samsung TVs of 2024 (S95D, Q60D, DU8000) 5, and on a 2020 LG LCD 10 ([settings](https://www.rtings.com/tv/reviews/lg/un7300/settings)). Its page for your exact model is the best reference.
- ✅ On recent LG OLEDs the factory value of 10 leaves 4K untouched but sharpens HD, so 0 is the safe choice ([HDTVTest, 2025](https://youtu.be/YQ9E7RK0gDM?t=184)).
- ⚠️ A video suggests more sharpness to "compensate for streaming compression" ([video 19:28](https://youtu.be/Ki1QMLMkt0A?t=1168)). Compression removes fine detail, and no filter brings it back. Even when the exact blur is known, a little noise ruins the reconstruction 🎬 ([*CD / Blur*, 2025](https://youtu.be/xDLxFGXuPEc?t=376)). The gain is an impression, and the blocks get sharper too. The same video does say that sharpening "doesn't create new detail".

</details>

---

## Color temperature

**Set it to:** the warmest neutral option, in a dark and in a bright room. Its name depends on the brand:

| Brand | Option |
|---|---|
| Samsung, Panasonic | *Warm 2* |
| LG | *Warm 40* (2025), *Warm 50* (2023–2024), *Warm 2* (earlier) |
| Sony | *Expert 1*; in HDR *Expert 2* |
| Philips | *Warm* |
| TCL, Hisense | *Warm*, with a number that changes with the model |

**What it does.** It decides whether white is bluish (*cool*) or yellowish (*warm*). Films are made for one exact white, called [D65](../wiki/03-color.md#white-point-d65). The warm option is the one that comes closest.

**If you leave it.** Everything has a blue tint: pale faces, cold sunsets.

**Yes, it looks yellow at first.** Shop modes are very blue, and your eyes are used to them. Watch for a few minutes and the impression fades.

**Turn off "eye comfort" and "blue light" filters** during a film. They tint the picture on purpose. So do the items that adapt the color of white to the room.

**White balance** (*red, green, blue gain and offset*, *2 or 20 points*) is the fine adjustment of the same thing. Don't touch it by eye and don't copy numbers from another TV. You need something that measures: a [phone app](../wiki/08-calibration.md#calibration-with-a-phone) is enough to start.

<details markdown="1">
<summary>For experts: how far off "cool" is, and where the values come from</summary>

- ✅ D65, about 6500 K, is the white of HD, 4K and HDR video ([ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf), [BT.2100](https://www.itu.int/rec/R-REC-BT.2100)). A white of 9300 K is a much larger error than anything calibration deals with ([table](../wiki/08-calibration.md#visible-errors)).
- LG 2025: *Warm 40* according to [HDTVTest](https://youtu.be/YQ9E7RK0gDM?t=120). Sony: RTINGS uses *Expert 1* in SDR and *Expert 2* in HDR on every Sony TV we checked ([example](https://www.rtings.com/tv/reviews/sony/bravia-8-ii-oled/settings)). TCL is *Warm 5* on the 2025 models; Hisense is *Warm 1* on the U8Q, according to FlatpanelsHD.
- What *gain* and *offset* do is in [this chart](../wiki/08-calibration.md#what-calibrating-means).
- 🎬 A video shows how fast the eye adapts ([video 09:46](https://youtu.be/Ki1QMLMkt0A?t=586)). ⚠️ What it says about "bluer" Japanese TV is [only partly documented](../wiki/03-color.md#white-point-d65).

</details>

---

## Gamma

**Set it to:** dark room: *BT.1886* or *2.4*. Bright room: *2.2*. If your TV has a slider without these names, keep the value of the cinema mode, and go one step brighter in a bright room.

**What it does.** It decides how bright the shadows and the middle tones are. Black and white stay where they are. A **higher** number means **darker** shadows.

![Chart of light against signal for the darkest 30 percent of the signal. Gamma 2.2 is above gamma 2.4 everywhere: at 20 percent signal, 2.9 against 2.1 nits](../assets/charts/gamma.svg)

✅ Our calculation, for a screen whose white is 100 nits.

**If it is wrong.** With the lights on and the "dark room" value, you can't see who is in the room in a night scene. In the dark with the "bright room" value, night scenes look foggy.

**This is the most useful change for a bright room**, together with the panel brightness. It gives a dark tone (10 % of the signal) 58 % more light, without touching white or the colors.

**BT.1886 or 2.4?** On an OLED they are the same. On an LCD, prefer *BT.1886*: it keeps more detail in the shadows.

<details markdown="1">
<summary>For experts: the standard, the exceptions, and the evidence for 2.2</summary>

- ✅ [ITU-R BT.1886](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1886-0-201103-I!!PDF-E.pdf) (2011) is the reference curve for screens in a studio: an exponent of 2.4, corrected for the black level of the screen. [More](../wiki/03-color.md#gamma).
- RTINGS gives the same advice: BT.1886 or 2.4 in the dark, 2.2 in a brighter room ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=239)). Its own settings pages use 2.2, because they assume a moderately lit room.
- The correction approved for Filmmaker Mode works the same way: the brighter the room, the lower the exponent ([UHD Alliance](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf), table on p. 4).
- **The name in the menu is not always the truth.** ✅ On the Hisense U8Q, FlatpanelsHD measured *BT.1886* as too dark: the *2.2* setting gave a real 2.4, and *2.0* a real 2.2 ([review](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1759478065)). Our [page for that TV](../tvs/hisense-u8q-2025.md) uses the corrected values.
- **Sliders:** on some Sony TVs RTINGS suggests −2 for a dark room and 0 for a lit one.
- ❌ "Rec.709 introduced the 2.2 curve" ([video 15:12](https://youtu.be/6hAVA6_Sczs?t=912)): it defines the curve of the camera, not of the screen. ❌ "1 % white = 63/255" ([video 14:37](https://youtu.be/6hAVA6_Sczs?t=877)): it is about 31 with gamma 2.2.

</details>

---

## Local dimming

**Set it to:** High, in every room. If you see halos around subtitles, or the picture "breathing", go one step down. OLED TVs and simple LCD TVs don't have this setting.

Examples of names: *Local Dimming* (Samsung, TCL, Hisense), *LED Local Dimming* (LG), *Auto local dimming* (Sony).

**What it does.** An LCD TV has lamps behind the screen. The better ones divide them into zones and turn the lamps down where the picture is dark. Black then looks black instead of gray.

**If you leave it off.** Night scenes look as if there were fog on the screen.

**Its side effect** is the halo: a zone is much larger than a star or a letter, so the light spills around bright things.

![Chart of the calculated glow around a 5 millimeter spot of 1,000 nits on a 65 inch LCD. With 72 zones it spreads more than 15 centimeters to each side, with 1,530 zones about 4, with 20,736 zones about 1. The glow next to the spot is 0.2 nits in all three cases. On an OLED it is zero](../assets/charts/panel-halo.svg)

Our calculation; the model and its limits are in [TV panels](../wiki/09-tv-panels.md#halos).

**How to judge it.** Play a night scene with white subtitles, lights off, from your usual seat.

**Check it** with [0.9](../wiki/tests/0-start-here.md#t0-9) of our [test files](../wiki/16-test-files.md).

<details markdown="1">
<summary>For experts: exceptions and similar names</summary>

- Starting high and stepping down is RTINGS's method ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=334)). ⚠️ On some TVs the higher levels also hide shadow detail: for the Hisense [U8Q](../tvs/hisense-u8q-2025.md) and [U7Q Pro](../tvs/hisense-u7q-pro-2025.md) reviewers prefer *Low*.
- No reference value exists, because studio monitors work in another way.
- **Not the same thing:** *Contrast Enhancer* (Samsung), *Adv. contrast enhancer* (Sony) and *Local Contrast* (TCL) are [picture enhancements](#picture-enhancements). Turn them off.
- *Peak Luminance*, *Peak Brightness* or *Peaking Brightness* decide how bright a lit zone may get. In HDR, use *High*.
- ⚠️ A video says that Filmmaker Mode turns local dimming off ([video 23:50](https://youtu.be/Ki1QMLMkt0A?t=1430)). That depends on the TV. The public list of what the mode disables does not mention it ([FAQ](https://filmmakermode.com/faq/)).

</details>

---

## Picture enhancements

**Set it to:** Off for all of them, in every room. Color and tint stay at their neutral value, usually the middle of the scale. Color space stays on *Auto*.

**What they do.** This is a family of functions that "improve" the picture scene by scene. The names are many, the kinds are few ([how AI-PQ, AI-SR and MEMC work](../wiki/14-picture-processing.md)):

| Kind | Examples of names | What it does to a film |
|---|---|---|
| **Contrast and black** | *Dynamic Contrast*, *Contrast Enhancer*, *Black adjust*, *Local Contrast* | Darker shadows and brighter lights than the film has; detail is lost and brightness jumps |
| **Color** | *Live Colour*, *Colour Booster*, *Dynamic Color* | Stronger colors: orange faces, neon grass |
| **Color space** | *Colour Gamut*, *Color Space*: *Native* or *Wide* | Every color stretched to the limit of the screen. Choose *Auto* |
| **Detail** | *Super Resolution*, *Reality Creation* | Artificial outlines, like too much [sharpness](#sharpness) |
| **Noise reduction** | *Noise Reduction*, *MPEG Noise Reduction* | Wipes away film grain, and fine detail with it |
| **Smooth gradation** | *Smooth Gradation*, *Gradation Clear*, *Gradient* | Hides stripes in skies and fog, and blurs some fine detail |
| **False HDR** | *HDR Enhancer*, *Auto HDR Remastering* | Turns normal video into something that looks like HDR |
| **AI picture** | *AI Picture*, *Adaptive Picture* | Changes several of these at once |

**If you leave them.** The film changes from scene to scene in ways nobody decided, and two of these functions often fight each other.

**Three reasonable exceptions**, always at the **lowest** step:

- *Smooth gradation*, if you often see stripes in skies on streaming services;
- *Noise reduction*, for old recordings and poor TV channels;
- *Super resolution*, for DVDs and very soft sources. 💬

In a bright room, try [panel brightness](#panel-brightness) and [gamma 2.2](#gamma) before any contrast enhancer.

**Check it** with [0.7](../wiki/tests/0-start-here.md#t0-7) and [0.8](../wiki/tests/0-start-here.md#t0-8) of our [test files](../wiki/16-test-files.md).

<details markdown="1">
<summary>For experts: sources, stripes and grain</summary>

- ✅ Filmmaker Mode disables sharpening, noise reduction and similar processing ([FAQ](https://filmmakermode.com/faq/)).
- **Stripes** (*banding*) come from compression and from 8-bit video ([why](../wiki/01-image-pipeline.md#banding)). Some OLEDs add their own in dark gradients, and there the lowest step helps ([panels](../wiki/09-tv-panels.md#screen-uniformity)).
- **Grain** carries the finest detail of a film ([why](../wiki/01-image-pipeline.md#remasters-grain-and-ai)).
- **Color space:** films use Rec.709 or P3, and the signal says which. *Auto* reads it ([gamut](../wiki/03-color.md#gamut)).
- 💬 A video suggests a low dynamic contrast in a very bright room ([video 24:24](https://youtu.be/Ki1QMLMkt0A?t=1464)). It changes the gamma from scene to scene, so we would try the fixed changes first.
- **See it for yourself:** play the [gray steps pattern](../wiki/08-calibration.md#4-and-5-check-the-result) and turn the enhancers on one at a time.

</details>

---

## Enhanced HDMI format

**Set it to:** On, for the HDMI port where your player, box or console is connected. The light in the room doesn't matter. If you use only the TV's own apps, skip it.

Examples of names: *Input Signal Plus* (Samsung), *HDMI Deep Colour: 4K* (LG), *HDMI signal format › Enhanced format* (Sony), *HDMI Ultra HD: Optimal* (Philips).

**What it does.** It lets that port accept the richest signals, such as 4K with HDR. Many TVs come with it switched off, so that old devices work without trouble.

**If you leave it.** You pay for 4K HDR films and get plain ones, without any warning.

**How to check it.** Start an HDR film on the player. A badge with *HDR* or *Dolby Vision* should appear on the TV for a moment. If the screen stays black after the change, the device or the cable can't keep up: turn it off for that port, or try a [Premium High Speed cable](players.md#cable-and-hdmi-port).

<details markdown="1">
<summary>For experts: how much data a film needs</summary>

- ✅ Not much: 4K HDR at 24 Hz takes 8.9 Gbps, at 50 or 60 Hz 17.8 (our calculation, [the arithmetic](players.md#cable-and-hdmi-port)). 💬 The setting still matters for films, because TVs often announce HDR support to the player only when it is on.
- On HDMI 2.1 ports a second step of the setting adds 4K at 120 Hz, for games.

</details>

---

## Match frame rate and dynamic range

**Set it to:** On, both of them. These two settings are usually **on the box or player**, not on the TV. On the TV, keep *Real Cinema* (LG), *CineMotion* or *Film mode* (Sony) on or in automatic.

Examples of names: *Match Content* (Apple TV), *Match content frame rate* (Google TV), *Match Original Frame Rate* (Fire TV). [Streaming boxes and players](players.md) has the steps for each device.

**What they do.** The box sends each film as it is: 24 pictures per second if it has 24, HDR only if it is HDR.

![Diagram of a 24 frames per second SDR film going through a box. With matching on, the box sends 24 Hz SDR and the TV shows even motion in its SDR mode. With matching off, the box repeats frames and turns SDR into HDR, so motion is uneven and the TV uses its HDR mode](../assets/charts/signal-chain.svg)

Our own drawing.

**If you leave them off.** Slow camera movements advance in small jerks, and normal films are shown as if they were HDR, with odd colors and brightness.

The screen may go black for a second or two when a film starts. That is the switch taking place, not a fault.

**Check it** with [0.6a](../wiki/tests/0-start-here.md#t0-6a) and [0.6b](../wiki/tests/0-start-here.md#t0-6b) (even steps) and [0.1](../wiki/tests/0-start-here.md#t0-1) (no HDR logo) of our [test files](../wiki/16-test-files.md). All the other ways to adapt the frames are [here](../wiki/02-frame-rate-and-motion.md#how-a-tv-shows-24-fps).

<details markdown="1">
<summary>For experts: Apple TV as an example, QMS, and why VRR is not the answer</summary>

- **Apple TV 4K:** Format *4K SDR* (50 Hz in Europe, 60 Hz in North America), *Match Dynamic Range* and *Match Frame Rate* on, *YCbCr*, Chroma *4:2:0*, or *4:4:4* if the picture stays stable, Audio Format *Auto* with Dolby Atmos on. Sources and reasons are in [Players](players.md#apple-tv-4k).
- **Chroma.** 💬 The choice between 4:2:0, 4:2:2 and 4:4:4 makes little difference with films, which are stored as 4:2:0 ([why](../wiki/01-image-pipeline.md#chroma-subsampling-444-422-420)).
- **24p without judder** needs a refresh rate that is a multiple of 24 ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence); [chart](../wiki/02-frame-rate-and-motion.md#24-50-and-60-hz)). No special cable is needed.
- ⚠️ A video recommends **VRR** and a VRR cable for this ([video 34:33](https://youtu.be/CFol4HFxVec?t=2073)). VRR is made for games, whose frame rate changes all the time.
- **QMS** (*Quick Media Switching*, HDMI 2.1a) uses the VRR mechanism to change frame rate without the black screen ([HDMI.org](https://hdmi.org/spec2sub/quickmediaswitching), [What Hi-Fi](https://www.whathifi.com/advice/what-is-quick-media-switching-qms-the-latest-hdmi-21-feature-explained)). Both devices must support it, for example an Apple TV 4K from 2022 on with a recent LG or Samsung OLED. A change between SDR and HDR can still blank the screen.
- ✅ *CineMotion* and *Film mode* are the same Sony item: the American guide ([*CineMotion*](https://helpguide.sony.net/tv/musltn1/v1/en-003/print.html)) and the European ones describe them with the same words. It shows 24p evenly and invents nothing.

</details>

---

## HDR tone mapping

**Set it to:** dark room: *Off* or *Static*. Bright room: *On* or *Active* if the film looks too dark, otherwise the same as in the dark. This applies only while an HDR film is playing.

**Leave these at the HDR default**, usually the maximum, in every room: panel brightness and contrast. Leave gamma at its HDR default too. In HDR the film itself says how bright each point should be, and lowering them dims everything.

Examples of names: *Dynamic Tone Mapping* (LG, TCL, Hisense), *HDR Tone Mapping* (Samsung), *HDR tone mapping* (Sony), *HDR Tonemap* (Panasonic).

**What it does.** An HDR film can contain lights that are brighter than your TV can show. The TV must squeeze them into what it has. *Static* uses one rule for the whole film. *Dynamic* decides again for each scene, and usually makes the picture brighter.

![Chart of three tone mapping methods for a 4,000 nit film on an 800 nit TV: clipping, scaling everything, and rolling off the highlights](../assets/charts/tone-mapping.svg)

✅ Our calculation; the methods are explained in [HDR](../wiki/04-hdr.md#tone-mapping).

**If it is wrong.** With *dynamic* on, night scenes can look too bright, and the TV makes choices the director didn't make. With it off on a TV that isn't very bright, some films look too dark. Both are normal; choose by eye with a film you know.

**With Dolby Vision** choose the cinema mode and leave the rest alone: the film carries its own instructions. In a bright room, use the variant that adapts to the light (*Dolby Vision IQ*, *Dolby Vision Bright* or a similar name), or *HDR10+ Adaptive*.

<details markdown="1">
<summary>For experts: static, dynamic, HGIG, and why not to lower the light</summary>

- ✅ PQ, the HDR curve, is absolute: each value means a number of nits ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100)). Lowering the panel light or the contrast breaks that link ([RTINGS](https://youtu.be/GxhZpRxB1b8?t=574), [HDTVTest](https://youtu.be/YQ9E7RK0gDM?t=443)).
- RTINGS: *off* is the most faithful for films, *on* is brighter and less accurate, *HGIG* is for games once the console is calibrated ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=621)).
- There is no required method, so there is no exact reference: each maker decides ([more](../wiki/04-hdr.md#tone-mapping)).
- **Gamma in HDR.** Some TVs show a *Gamma* item with *ST.2084* or a similar name. Leave it: it is the PQ curve.
- ⚠️ "Dolby Vision is backwards compatible with HDR10" ([video 29:22](https://youtu.be/6hAVA6_Sczs?t=1762)) is true for [some profiles only](../wiki/04-hdr.md#hdr10-hdr10-dolby-vision).
- ❌ "400 nits is enough to put HDR on the box" ([video 26:09](https://youtu.be/6hAVA6_Sczs?t=1569)): for TVs [there is no minimum](../wiki/04-hdr.md#hdr-labels-on-tvs).

</details>

---

## Summary: reference and choice

The *reference* is how the film was approved in the studio. A *justified change* moves away from it for a good reason.

| Setting | Reference | Justified change | Avoid |
|---|---|---|---|
| Picture mode | Filmmaker / Cinema | Another mode for sport and games | *Vivid*, *Dynamic* |
| Motion smoothing | Off | Lowest step, if jerky pans bother you; on for sport | High levels with films |
| Picture size | Nothing cut | None | *Zoom*, *Stretch* |
| Energy saving, sensor | Off | The correction inside Filmmaker Mode | *Auto* energy saving |
| Panel brightness (SDR) | About 100 nits, dark room | About 200 nits or more with light in the room | Dazzling white in the dark |
| Black level | Set with a pattern | None | Shadows that disappear |
| HDMI black level | Same on TV and player | None | A mismatch |
| Contrast | Bars up to 98 % visible | None | White patches without detail |
| Sharpness | Neutral for the brand | One small step on soft sources, without outlines | High values |
| Color temperature | D65: *Warm 2*, *Warm 50* or *40*, *Expert 1* | None | *Cool*, *Standard* |
| Gamma | BT.1886 / 2.4 | 2.2 with light in the room | Dynamic gamma |
| Local dimming | None defined | The highest level without annoying halos | Off |
| Enhancements | Off | Smooth gradation at the lowest step | *Dynamic* and *AI* functions |
| HDR tone mapping | Static, following the film | Dynamic or *IQ* in a bright room or on a dimmer TV | Lower light or contrast in HDR |
| White balance | As the mode leaves it, or measured | 2-point correction with a phone app | 10 or 20 points and color controls by eye |
