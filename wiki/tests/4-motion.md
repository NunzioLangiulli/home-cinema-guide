# 4 · Motion tests

> Keep this page open while you play the folder `4-motion`. It shows how TV, box and player handle the pictures of a film in time. The labels are explained in the [README](../../README.md#reliability-labels).

## What to do

1. Play [0.6a](0-start-here.md#t0-6a) and [0.6b](0-start-here.md#t0-6b) first. If the steps are even and not too smooth, films are fine, and the rest of this folder is for the curious.
2. Something looks wrong and you can't say what? Play [4.8](#t4-8): five faults, one after the other. The one that looks like yours is yours.
3. Keep the TV's information screen open if it has one: it says at how many Hz the signal arrives.

| Test | The question |
|---|---|
| [4.1](#t4-1) to [4.6](#t4-6) | Does the TV follow every speed, and does it invent pictures? |
| [4.7](#t4-7) | Does streaming film run evenly for minutes? |
| [4.8](#t4-8) | What does each motion fault look like? |
| [4.9](#t4-9) | How sharp is a moving picture? |

All the ways to fit the pictures of a film into a TV, with a chart: [How a TV shows 24 fps](../02-frame-rate-and-motion.md#how-a-tv-shows-24-fps).

## How to read the six speeds

![Above, a strip slides behind a fence with clean edges. Below, motion smoothing: the edges around the posts are broken](../../assets/test-stills/4-2.webp)

Files 4.1 to 4.6 hold the same scene at 23.976, 24, 25, 30, 50 and 60 pictures a second. Everything moves at the same speed in all of them: only the number of pictures changes.

| Look at | Right | Wrong, and what to do |
|---|---|---|
| **The fence** in front of the lower strip | Clean edges around the posts | Broken or trembling edges: the TV invents pictures, and gets them wrong where something passes behind something else. **On the TV:** [motion smoothing](../../settings/settings-explained.md#motion-smoothing) off for films |
| **4.2 against 4.6** | 24 is clearly less fluid than 60 | They look alike: motion smoothing is on |
| **The cells** below the picture | They light one after the other, each for the same time. To see it, film them in slow motion with a phone | One is skipped: a lost picture. One stays longer: [judder](../02-frame-rate-and-motion.md#judder-and-stutter) |
| **The TV's information screen** | It follows the file: 24, 50 or 60 Hz | Always 60: turn on [match frame rate](../../settings/settings-explained.md#match-frame-rate-and-dynamic-range), on the box and in the player |
| ***LOST FRAMES*** in 4.6 | You can't read it | You read it: see [4.6](#t4-6) |

**Motion smoothing is not always wrong.** For sport many people like it. For films it gives the look of a live broadcast ([why](../02-frame-rate-and-motion.md#interpolation-and-the-soap-opera-effect)).

<details markdown="1">
<summary>For experts: how they are made</summary>

1080p, H.264. Everything moves 600 pixels a second, a whole number of pixels for each picture at every speed (25 at 24 a second, 10 at 60). No motion blur, so that each single picture is sharp and a slow-motion film shows it clearly. That makes 24 look harsher than a real film: for the look of film use 0.6a.

</details>

<a id="t4-1"></a>

## 4.1 · 23.976 pictures a second

**File:** [01-motion-23.976](../../assets/test-pack/4-motion/01-motion-23.976.mp4) · 40 seconds

**Where you meet it.** Many films in streaming and on disc: 24,000 pictures in 1,001 seconds, an old habit of American TV. The TV should show 23.976 or 24 Hz. For the long test see [4.7](#t4-7).

<a id="t4-2"></a>

## 4.2 · 24 pictures a second

**File:** [02-motion-24](../../assets/test-pack/4-motion/02-motion-24.mp4) · 2 minutes

**Where you meet it.** The speed of cinema. Use this one to judge the fence, and compare it with [4.6](#t4-6). **If the two look alike,** motion smoothing is on.

<a id="t4-3"></a>

## 4.3 · 25 pictures a second

**File:** [03-motion-25](../../assets/test-pack/4-motion/03-motion-25.mp4) · 40 seconds

**Where you meet it.** European series, and films on European TV, which often run 4 % faster. The TV should show 50 Hz. **If it shows 60,** the steps are uneven: [0.6b](0-start-here.md#t0-6b).

<a id="t4-4"></a>

## 4.4 · 30 pictures a second

**File:** [04-motion-30](../../assets/test-pack/4-motion/04-motion-30.mp4) · 40 seconds

**Where you meet it.** Videos on the web and from phones. 60 Hz are right: each picture is shown twice, evenly.

<a id="t4-5"></a>

## 4.5 · 50 pictures a second

**File:** [05-motion-50](../../assets/test-pack/4-motion/05-motion-50.mp4) · 40 seconds

**Where you meet it.** Sport and live programs in Europe. The TV should show 50 Hz. **If it shows 60,** every fifth picture is shown twice, and the motion trembles slightly.

<a id="t4-6"></a>

## 4.6 · 60 pictures a second

**File:** [06-motion-60](../../assets/test-pack/4-motion/06-motion-60.mp4) · 40 seconds

**Where you meet it.** Games, sport on the web, some phone videos. It is the example of truly fluid motion.

**If you read *LOST FRAMES*** in the box at the top, the player or the output drops pictures: output at 60 Hz **on the box**, other apps closed, file copied into its memory. How the words work is explained in [3.6](3-codecs.md#t3-6).

<a id="t4-7"></a>

## 4.7 · Film motion, 23.976 pictures a second

**File:** [07-pan-23.976-long](../../assets/test-pack/4-motion/07-pan-23.976-long.mp4) · 3 minutes · tests box and player

![The street at dusk of test 0.6a](../../assets/test-stills/4-7.webp)

**The question.** The street of 0.6a at the speed of many streaming films, for three minutes. Does it stay even for a long time?

| What you see | What it means, and what to do |
|---|---|
| **Small steps, all equal** | Right |
| **One single hitch every 40 seconds** or so | The box sends 24.000 Hz instead of 23.976: one picture is shown twice every 41.7 seconds. Harmless: change nothing |
| **Two hitches a second** | The box sends 50 Hz. Frame rate match, **on the box** and **in the player** |
| **Uneven steps all the time** | The box sends 60 Hz: the same remedy |
| **Jumps at random** | Pictures get lost: copy the file into the memory of the box and close the other apps |

**Why it matters.** An isolated hitch in a film makes you look for a fault for days. This file tells you whether it is the rounding, which is harmless, or something to fix. The numbers: [the methods](../02-frame-rate-and-motion.md#the-methods).

<a id="t4-8"></a>

## 4.8 · Five motion faults

**File:** [08-faults-60](../../assets/test-pack/4-motion/08-faults-60.mp4) · 2 minutes 30 seconds, 30 for each fault

![A lamp post, enlarged. Above, one sharp post. Below, fault 4: two pictures mixed, and the post is double](../../assets/test-stills/4-8.webp)

*The fault 4, enlarged: above a normal picture, below two pictures in one.*

**There is nothing to pass here.** It is a collection of examples. Watch [0.6a](0-start-here.md#t0-6a), then this. The fault that looks the same is yours, and the screen says what to change.

| Fault | What you see | Where it comes from | What to do |
|---|---|---|---|
| **1. Uneven steps** | A long step, a short one, and so on | 24 pictures in 60 Hz: 3 refreshes, then 2 | Frame rate match, on the box and in the player. On the TV, *Real Cinema* or *Film mode* |
| **2. 25 in 60 Hz** | A small jolt five times a second | 25 pictures in 60 Hz: 3, 2, 3, 2, 2 | The same, or 50 Hz by hand |
| **3. Smoothed** | As fluid as live TV | The TV invents up to 48 of the 60 pictures a second | Motion smoothing off, on the TV |
| **4. Two pictures in one** | Upright edges look double | The player mixes neighboring pictures | Frame rate match; another player |
| **5. Lost pictures** | Even, with a jump once a second | The box or the stick is too slow | File in the memory of the box; restart it |

**The first two look even here?** Then your TV recognizes the pattern and repairs it. Good: for the fault 1 many TVs do. For the fault 2, none of the TVs tested by RTINGS did it completely ([details](../02-frame-rate-and-motion.md#judder-and-stutter)).

⚠️ Play it with the TV at 60 Hz and motion smoothing off. At 50 Hz the file loses pictures of its own, and the examples are no longer true.

What each fault is called, and why it arises: [Judder and stutter](../02-frame-rate-and-motion.md#judder-and-stutter).

<details markdown="1">
<summary>For experts: how it is made</summary>

All five are drawn into a 60 Hz file, so that they don't depend on the box. Measured in the finished file: pictures stay 3 and 2 frames in fault 1; 3, 2, 3, 2 and 2 in fault 2; the third moves at every frame; the last jumps by two steps once a second. Fault 4 mixes two neighboring pictures, each with the weight of its nearness in time.

</details>

<a id="t4-9"></a>

## 4.9 · Sharpness in motion

**File:** [09-sharp-motion-60](../../assets/test-pack/4-motion/09-sharp-motion-60.mp4) · 1 minute 4 seconds · tests the TV

![Four rows with the words Cinema 123, which move at 0, 300, 600 and 960 pixels a second](../../assets/test-stills/4-9.webp)

**The question.** Follow the words with your eyes. Up to which speed can you read them?

| What you see | What it means, and what to do |
|---|---|
| **The row at 300 pixels a second can be read** | Right |
| **600 and 960 are blurred** | Normal on nearly every TV: your eye moves while each picture stands still, and smears it. OLEDs do a little better, because their pixels change faster |
| **A trail behind the letters** | Slow pixels, typical of VA panels in the dark ([motion](../09-tv-panels.md#motion)) |
| **Sharper with *LED Motion Clear*, *Clear Motion* or *OLED Motion*** | The TV inserts black between the pictures. The price: less light and, for some people, flicker |
| **No such function in the menu** | Nothing to set: the blur belongs to the panel |

**For films keep that function off.** At 24 pictures a second, edges become double. For sport and games it can be worth it.

⚠️ The TV must receive 60 Hz, and motion smoothing must be off, or you measure that instead.

<details markdown="1">
<summary>For experts: how it is made</summary>

1080p, 60 pictures a second, steps of 0, 5, 10 and 16 pixels. On a screen that holds each picture for a sixtieth of a second, the blur is as wide as the step.

</details>

**Next:** [folder 5, upscaling](5-processing.md).
