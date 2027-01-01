# Frame rate and motion

> Why films move differently from sport, what makes them jerky, and which settings help. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

| What you watch | Setting |
|---|---|
| Films and series | [Motion smoothing](../settings/settings-explained.md#motion-interpolation) **off**. On your [box or player](../settings/players.md#what-to-do), turn on "match frame rate". On the TV, keep the item that shows films evenly on (*Real Cinema* on LG, *Film mode* or *CineMotion* on Sony) |
| Films that still look too jerky, often on an OLED | The lowest step of motion smoothing, often called *de-judder*. It invents a few pictures, so it is your choice. A dimmer picture in a dark room also helps |
| Sport and live events | Smoothing to taste, saved in a separate picture mode |
| Video games | Game mode, with VRR (variable refresh rate) on |

## Films are 24, TV is 50 or 60

Cinema shows **24 pictures per second**. ✅ The number dates back to 1927, a compromise between sound and the cost of film ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence)). TV grew up on the frequency of the power grid: 60 per second in North America, 50 in Europe. You can't divide 60 or 50 evenly by 24, and that is where the trouble starts.

**Hz** (hertz) means "times per second": a 60 Hz TV refreshes its picture 60 times per second.

![Chart of how long six film frames stay on screen. At 60 Hz they alternate between 50 and 33 milliseconds; at 120 Hz and 48 Hz each lasts 42; at 50 Hz with the film sped up each lasts 40](../assets/charts/cadence.svg)

✅ At 60 Hz each frame should be shown 2.5 times, which is impossible, so frames are shown 3 and 2 times in turn (**3:2 pulldown**). One stays for 50 ms, the next for 33. A slow camera pan then moves in uneven steps. At 120 Hz every frame is shown 5 times and the steps are even again.

## Judder, stutter and what you can do

✅ RTINGS separates two effects that are often confused ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence)):

| | Judder | Stutter |
|---|---|---|
| What you see | Uneven steps | Even steps, but each one visible |
| Cause | Frames shown for different times (3:2) | Only 24 pictures per second, on a screen that changes picture very fast |
| Can you fix it? | **Yes**: send the film at 24 pictures per second ("24p") to a TV that shows it evenly | **No**, only hide it with smoothing |
| Where it is worst | Streaming boxes fixed at 60 Hz | [OLED TVs](09-tv-panels.md#motion-sharp-or-smooth), bright pictures |

You do not always need a 120 Hz TV: many 60 Hz sets can drop to 48 Hz for films. ✅ In one RTINGS test group, 17 TVs out of 70 could not remove judder.

**European series at 25 fps** are a harder case. ✅ RTINGS found that no TV it tested could remove the judder completely when a 25 fps series arrives in a 60 Hz signal. [Frame-rate matching](../settings/players.md#why-the-player-matters) on the player avoids it by sending 50 Hz.

**Brightness makes both more visible.** ✅ In a 2019 study, a film at 24 fps (frames per second) on a dim cinema screen looked as jerky as about 31 fps on one four times brighter ([Chapiro, Atkins and Daly](https://doi.org/10.1145/3338696); small groups of viewers, authors from Dolby). So a film that was smooth at the cinema can look jerkier on a bright TV.

<details markdown="1">
<summary>For experts: VRR, QMS and a contradiction</summary>

- ⚠️ One video presents **VRR** (variable refresh rate) as the fix for films ([video 34:33](https://youtu.be/CFol4HFxVec?t=2073)). VRR was made for games, whose frame rate changes all the time. For films you need frame-rate matching.
- A related feature, **QMS** (HDMI 2.1a), uses the VRR mechanism to switch to 24p **without the black screen**, if both the player and the TV support it.
- ⚠️ Another video recommends de-judder ([video 11:54](https://youtu.be/Ki1QMLMkt0A?t=714)) and later tells you to avoid motion smoothing ([video 33:32](https://youtu.be/Ki1QMLMkt0A?t=2012)). They are the same technology at different strengths.
- Cinematographers limit the speed of pans partly because of these effects. A video cites a pan-speed calculator at [phfx.com](https://phfx.com/tools/panSpeedCalc/), no longer reachable in November 2026.

</details>

## Interpolation and the soap opera effect

Motion smoothing guesses pictures that were never filmed and puts them between the real ones. Movement becomes fluid, and films start to look like live TV. The name comes from soap operas, which were shot on video at 50 or 60 pictures per second 🎬 ([video 07:39](https://youtu.be/CFol4HFxVec?t=459)).

💬 Many directors dislike it: "liquid diarrhea" for Rian Johnson, and a public campaign by Tom Cruise and Christopher McQuarrie. Their view is the reason Filmmaker Mode turns it off.

It can also erase a choice. 🎬 In *Spider-Man: Into the Spider-Verse*, Miles is animated at 12 poses per second at first, to show that he is still clumsy ([video 14:29](https://youtu.be/CFol4HFxVec?t=869)). Smoothing fills in the gaps.

**New in 2026:** [Dolby Vision 2 and HDR10+ Advanced](04-hdr.md#the-new-formats-dolby-vision-2-and-hdr10-advanced) let the film itself say how much smoothing to use.

## Shutter angle: why motion blur is part of the "look"

Each film frame is normally exposed for half of its time: a **180° shutter**, ✅ 1/48 of a second at 24 fps ([video 27:02](https://youtu.be/CFol4HFxVec?t=1622)). Moving things blur slightly, and that blur helps 24 pictures look like motion.

🎬 Shorter exposures look sharp and nervous. *Saving Private Ryan* used a 45° shutter, about 1/192 s, for the landing ([video 28:41](https://youtu.be/CFol4HFxVec?t=1721)); *Gladiator* and *Children of Men* did something similar.

## Why TV is 50/60 Hz

<details markdown="1">
<summary>The history, for the curious</summary>

- 🎬 Early TVs locked their picture rate to the power grid to avoid visible bars ([video 20:58](https://youtu.be/CFol4HFxVec?t=1258)).
- 🎬 With color (1953) the American rate became **59.94 Hz**, so that old black-and-white sets kept working ([video 22:07](https://youtu.be/CFol4HFxVec?t=1327)). The FCC approved the system on 17 December 1953. Most US programs were in color only from 1965, and color sets outsold the others only in 1972 ([Technology Connections](https://youtu.be/InrDRGTPqnE?t=629), with more in [*How Analog Color TV Works*](https://youtu.be/dX649lnKAU0)).
- 🎬 In Europe films on TV were **sped up by 4 %**, from 24 to 25 fps: *Home Alone* went from about 103 to 99 minutes ([video 11:21](https://youtu.be/Ki1QMLMkt0A?t=681)). Voices became higher unless the pitch was corrected ([video 23:41](https://youtu.be/CFol4HFxVec?t=1421)).
- 🎬 *Friends* and *Seinfeld* were shot on film at 24 fps ([video 24:49](https://youtu.be/CFol4HFxVec?t=1489)). That is why HD versions exist.

</details>

## Why 24 fps

<details markdown="1">
<summary>The history, for the curious</summary>

- 🎬 Silent films had no fixed speed, often 16 to 20 fps by hand. Sound needed a constant one ([video 12:24](https://youtu.be/CFol4HFxVec?t=744), [video 16:39](https://youtu.be/CFol4HFxVec?t=999)).
- ✅ At 24 fps, one minute of 35 mm film is exactly **90 feet** (16 frames per foot) ([video 17:14](https://youtu.be/CFol4HFxVec?t=1034)).
- 🎬 Projectors show each frame two or three times, so that the light flickers 48 or 72 times per second and the eye does not notice ([video 12:24](https://youtu.be/CFol4HFxVec?t=744)).
- ⚠️ "Persistence of vision" is a simplification, as the video admits. Today apparent motion is explained by how the brain links separate pictures (*beta movement*, *phi phenomenon*) ([video 11:17](https://youtu.be/CFol4HFxVec?t=677)).
- ⚠️ "We don't have rolling shutters in our digital cameras" ([video 28:41](https://youtu.be/CFol4HFxVec?t=1721)) is probably a slip: most digital cameras do have one.

</details>

## Films at higher frame rates

✅ *The Hobbit* (2012) was one of the first big films released at a high frame rate, 48 fps, and reactions were mixed: some said it lost the look of cinema ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence), [video 18:17](https://youtu.be/CFol4HFxVec?t=1097)). Ang Lee's films at 120 fps and parts of *Avatar: The Way of Water* have not changed the standard.

💬 If a director *chose* a high frame rate, watching it that way is what respects the film.
