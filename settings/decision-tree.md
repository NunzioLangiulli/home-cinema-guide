# Find your settings: a decision tree

> Answer a few simple questions and follow the links. This page **does not add new advice**: every answer points to the section of the guide that explains what to set and why. If a summary here ever disagrees with the linked section, the linked section is right (and please [report it](../CONTRIBUTING.md)).

Labels: ✅ verified · 🎬 reported · ⚠️ simplified · ❌ incorrect · ❓ unverified · 💬 opinion ([details](../README.md#how-to-read-the-reliability-labels)).

**How to use it.** Go through the questions in order. Questions 1–2 decide most of the picture; questions 3–6 add targeted steps; question 7 is sound. Whatever you answer, start with [Before you start](../QUICK-START.md#before-you-start-5-minutes): update the firmware, photograph your menus, and judge the TV in your usual light.

---

**Is your TV in the list?** [Find your TV](../tvs/README.md) gives you a checklist with its own menu names; the questions below help with everything else.

---

## 1. How much time do you want to spend?

| If you have… | Do this | Details |
|---|---|---|
| **About 15 minutes**, no theory | The five most important settings, then check the source | [Level 1](../QUICK-START.md#level-1--the-five-things-that-matter-most-15-min), [Level 1b](../QUICK-START.md#level-1b--the-source-matters-as-much-as-the-tv) |
| **About 45 minutes** and a few free test patterns | Black level, contrast, sharpness, color temperature, gamma, in that order | [Level 2](../QUICK-START.md#level-2--adjustments-with-test-patterns-45-min) |
| **An evening** and a phone | White balance with a phone-camera app (the option this guide recommends for most people) | [Level 3](../QUICK-START.md#level-3--calibrating-white-balance-with-your-phone-one-evening), [Calibration](../wiki/08-calibration.md#in-short) |
| **More**: you want measured precision | Colorimeter and software (free options exist) | [For enthusiasts who want to measure](../wiki/08-calibration.md#for-enthusiasts-who-want-to-measure) |

Each level builds on the one before: don't skip Level 1 to get to calibration ([recommended order](../wiki/08-calibration.md#recommended-order)).

---

## 2. What is the room like when you watch?

The guide distinguishes two cases: a **dark** room (the reference, like the grading suite where the film was approved) and a room **with light** (a justified deviation). There is no separate "dim" setting; if in doubt, try both on a film you know.

| If the room is… | Do this | Details |
|---|---|---|
| **Dark** (evening, lights off) | Stay close to the reference: Filmmaker Mode, gamma **2.4 / BT.1886**, a dim neutral bias light behind the TV | [Gamma](settings-explained.md#gamma), [The room](../QUICK-START.md#level-2c--the-room), [Reference viewing environment](../wiki/03-color.md#the-reference-viewing-environment) |
| **With light** (daytime, lamps on) | Keep Filmmaker Mode, **raise the panel light**, switch gamma to **2.2**, remove reflections. Don't fix it with saturation or dynamic contrast | [Panel brightness](settings-explained.md#panel-brightness), [Gamma](settings-explained.md#gamma), [Why Filmmaker Mode looks dark](../wiki/03-color.md#why-filmmaker-mode-looks-dark) |

✅ Why the bright-room path changes gamma and not colors: the UHD Alliance's ambient light compensation, approved by colorists, opens up the shadows with a gamma-only correction ([wiki](../wiki/03-color.md#why-filmmaker-mode-looks-dark)).

The room-light adjustments above are for **SDR**. For HDR, see question 3.

---

## 3. What do you watch?

Remember that **SDR, HDR10, HDR10+ and Dolby Vision have separate settings memories**: adjust each one while content in that format is playing ([Before you start, point 4](../QUICK-START.md#before-you-start-5-minutes)).

| If you watch… | Do this | Details |
|---|---|---|
| **SDR** (most TV, many streams, Blu-ray) | Questions 1–2 cover it | [Level 1](../QUICK-START.md#level-1--the-five-things-that-matter-most-15-min), [Level 2](../QUICK-START.md#level-2--adjustments-with-test-patterns-45-min) |
| **HDR10** (UHD Blu-ray, 4K streams) | Repeat mode, motion, sharpness and color temperature in HDR; leave panel light and contrast at **maximum**; choose a tone-mapping behavior | [Level 2, step 8](../QUICK-START.md#8-repeat-for-hdr), [HDR tone mapping](settings-explained.md#hdr-tone-mapping) |
| **Dolby Vision or HDR10+** | Same as HDR10, in that format's own memory. In a bright room, the room-adaptive variants (Dolby Vision IQ, HDR10+ Adaptive) are the intended option | [HDR tone mapping](settings-explained.md#hdr-tone-mapping), [HDR10, HDR10+, Dolby Vision](../wiki/04-hdr.md#hdr10-hdr10-dolby-vision) |
| **Also sports, games or 60 fps video** | Keep films in the reference mode; make a **second memory** (another picture mode) for the rest | [Level 2b, point 3](../QUICK-START.md#level-2b--motion-if-24p-stutters), [Picture mode](settings-explained.md#picture-mode) |

Which HDR formats your TV supports depends on the brand (for example, the guide's table lists Samsung without Dolby Vision): see [HDR10, HDR10+, Dolby Vision](../wiki/04-hdr.md#hdr10-hdr10-dolby-vision).

---

## 4. What kind of panel do you have?

| If your TV is… | Do this | Details |
|---|---|---|
| **LCD or Mini-LED** | Set local dimming; step it down only if you see blooming or "pumping" | [Level 2, step 6](../QUICK-START.md#6-local-dimming-lcdmini-led-only), [Local dimming](settings-explained.md#local-dimming) |
| **OLED** (or a fast Mini-LED) and pans in 24 fps films look jerky | Check the source sends 24p first; only then try the lowest de-judder level | [Level 2b](../QUICK-START.md#level-2b--motion-if-24p-stutters), [Judder and stutter](../wiki/02-frame-rate-and-motion.md#judder-stutter-and-what-you-can-do) |
| **OLED** and motion looks fine | Nothing extra: local dimming does not apply | [Local dimming](settings-explained.md#local-dimming) |

---

## 5. Where does the picture come from?

| If you watch through… | Do this | Details |
|---|---|---|
| **The TV's own apps** | Questions 1–4 cover it | [Level 1](../QUICK-START.md#level-1--the-five-things-that-matter-most-15-min) |
| **An external box** (Apple TV, Shield, Fire TV, Google TV…) | Turn on the enhanced HDMI format for that port; set the box to **match dynamic range and frame rate** | [Enhanced HDMI format](settings-explained.md#enhanced-hdmi-format), [Match frame rate and dynamic range](settings-explained.md#match-frame-rate-and-dynamic-range) (with an Apple TV 4K example) |
| **A disc player** (UHD Blu-ray) | Enhanced HDMI format ON; check the HDMI black level matches the player | [Enhanced HDMI format](settings-explained.md#enhanced-hdmi-format), [HDMI black level](settings-explained.md#hdmi-black-level-range), [Disc vs streaming](../wiki/01-image-pipeline.md#compression-the-real-bottleneck) |
| **A PC or console** | Check the HDMI black level (limited vs full): a mismatch is a common mistake | [HDMI black level](settings-explained.md#hdmi-black-level-range) |

---

## 6. What brand is your TV, and what phone do you have?

| If you need… | Go to | Notes |
|---|---|---|
| **The menu name** of a setting on your TV | Your brand's column in [Names by brand](names-by-brand.md) | ❓ The whole table is unverified row by row: menus change every year. For your exact model, RTINGS's "settings" page or the manual is more reliable |
| **Phone calibration with an iPhone** | *TV Calibrator* (free iPhone app) | [The TV Calibrator app](../wiki/08-calibration.md#the-tv-calibrator-app-iphone) |
| **Phone calibration with a Samsung TV** | Samsung *Smart Calibration* (SmartThings app, Galaxy phone or iPhone) | [Other phone-based options](../wiki/08-calibration.md#other-phone-based-options) |
| **Apple TV Color Balance** | Read the caveats first: it corrects the box, not the TV, and independent tests found mixed results | [Other phone-based options](../wiki/08-calibration.md#other-phone-based-options) |

---

## 7. How do you listen?

| If your sound comes from… | Do this | Details |
|---|---|---|
| **The TV speakers** | Dialogue enhancement; night mode / DRC if needed | [Practical settings](../wiki/06-audio.md#practical-settings), [Why dialogue is hard to understand](../wiki/06-audio.md#why-dialogue-is-hard-to-understand) |
| **A soundbar** over HDMI | TV output to eARC/ARC, format Passthrough / Bitstream / Auto; dialogue enhancement if needed | [Level 2d](../QUICK-START.md#level-2d--audio), [Practical settings](../wiki/06-audio.md#practical-settings) |
| **An AV receiver** with speakers | Passthrough as above; run the receiver's microphone calibration; raise the center channel 2–3 dB if dialogue is hard to hear | [Level 2d](../QUICK-START.md#level-2d--audio), [Why dialogue is hard to understand](../wiki/06-audio.md#why-dialogue-is-hard-to-understand) |
| **Dolby Atmos** (soundbar, upfiring modules or ceiling speakers) | Check placement and levels against the Dolby guidelines | [Atmos in practice](../wiki/06-audio.md#atmos-in-practice) |
| **Lossless tracks** (TrueHD, DTS-HD) from a disc player | Player straight to the receiver, or through a TV with **eARC** (ARC is not enough) | [Practical settings](../wiki/06-audio.md#practical-settings) |

---

## Whatever you answered

| Do this | Details |
|---|---|
| Turn off content recognition (ACR) and personalized ads (5 minutes) | [Level 2e](../QUICK-START.md#level-2e--privacy-5-min-recommended), [Privacy and ACR](../wiki/07-privacy-acr.md) |
| Tick off what you did | [Printable checklist](../QUICK-START.md#printable-checklist) |
| Look up a term you don't know | [Glossary](../wiki/00-glossary.md) |
