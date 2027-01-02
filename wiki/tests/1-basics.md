# 1 · Black, white and sharpness

> Keep this page open while you play the folder `1-basics`: black, white, sharpness, grays and shape. They measure more finely than the [ten steps](0-start-here.md). The labels are explained in the [README](../../README.md#reliability-labels).

## What to do

1. Do the [ten steps](0-start-here.md) first. If they were all right, you can skip this folder.
2. Choose the **picture mode you use for films**, and set the room as you watch films.
3. Play the files in order: 1.1, 1.2 and 1.3 set something, 1.4 and 1.5 check the result.

| Test | The question |
|---|---|
| [1.1](#t1-1) | At which percent do you start to see the shadows? |
| [1.2](#t1-2) | Up to which percent can you tell the bars from the white? |
| [1.3](#t1-3) | Halos around the edges? Is the picture cut off? |
| [1.4](#t1-4) | Are all grays there, and really gray? |
| [1.5](#t1-5) | Is a circle round? |

**Can you trust what you see?** Four checks:

- The picture mode is the same as for films. The player may use its own.
- In 1.3, the outer white line is visible on all four sides.
- In 1.3, the 1-pixel lines are separate lines and not an even gray.
- In 1.1, the bars −2 and −1 appear when you raise the black level a lot. If they never do, the player cuts them off: use the 2 % bar.

They are for normal video (SDR) and don't switch the TV to HDR. They are also [on their own](../08-calibration.md#test-patterns-for-black-and-sharpness), as videos and pictures, and [in the TV's browser](https://nunziolangiulli.github.io/home-cinema-guide/tv/).

<a id="t1-1"></a>

## 1.1 · Black level

**File:** [01-black-level](../../assets/patterns/1-black-level.mp4) · 3 minutes · tests player and TV

![Three versions of the pattern: too low, the bars up to 3 percent are lost; right, only the bars below black are missing; too high, black is gray and all the bars show](../../assets/charts/black-level.svg)

**The question.** Seven bars, from −2 to 5 %. Which is the first that you see?

| What you see, in a dark room | What it means, and what to do |
|---|---|
| **2 %** and every bar to its right | Right |
| **1 %** too | Very good: it is the first step above black |
| **2 % is missing, 3 % is there** | Nearly right. **On the TV:** raise the black level one step at a time until 2 % shows. [0.4](0-start-here.md#t0-4) is the rough check: if the two disagree, follow this one |
| **−2 or −1** | Black is too high. **On the TV:** lower the black level until they go out |
| **Nothing below 4 or 5 %** | Too low. **On the TV:** raise it until 2 % shows |
| **Nothing up to 5 %**, even after raising it | The range of the signal is wrong: [HDMI black level](../../settings/settings-explained.md#hdmi-black-level-range) on *Auto* |

**The procedure.** Raise the black level until you see −2 and −1. Lower it until both just go out. Check that 2 % is still there. The names of this control, brand by brand, are under [0.4](0-start-here.md#t0-4).

**Why the bars blink.** All of them go out for one second in every four: a faint bar is much easier to notice when it appears and disappears.

**Why it matters.** See [Brightness](../../settings/settings-explained.md#brightness-black-point). The shadows of a night scene live between 1 and 5 %.

<details markdown="1">
<summary>For experts: how it is made</summary>

Codes 12, 14, 18, 20, 23, 25 and 27, with black at 16. Codes 12, 16 and 20 are those of the PLUGE signal of [ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf), table 2; the finer steps are ours. HEVC, 8 bits, 4K. The edges of the bars sit on the blocks of the codec, so that they come out exact. We checked the codes in the finished file.

</details>

<a id="t1-2"></a>

## 1.2 · White level

**File:** [02-white-level](../../assets/patterns/2-white-level.mp4) · 3 minutes · tests player and TV

**The question.** Five bars in a white box, from 95 to 99 %. Up to which one can you see?

| What you see | What it means, and what to do |
|---|---|
| **Every bar up to 98 %** | Right |
| **99 %** too | Excellent: few TVs show it clearly |
| **98 % or 97 % is missing** | The TV cuts the white. **On the TV:** lower [Contrast](../../settings/settings-explained.md#contrast) until it comes back |
| **All of them are missing** | The range of the signal is wrong, or *Dynamic contrast* is on. First the [HDMI black level](../../settings/settings-explained.md#hdmi-black-level-range), then the [enhancers](../../settings/settings-explained.md#picture-enhancements) |
| **The white has a color**, pink or blue | It is the color temperature, or a channel that clips: lower *Contrast* a little and look at [1.4](#t1-4) |

**Why it matters.** Clouds, snow, a wedding dress: their detail lies in these last steps. [0.5](0-start-here.md#t0-5) asks the same question in a simpler way.

<details markdown="1">
<summary>For experts: how it is made</summary>

Codes 224, 226, 228, 231 and 233 on a white of 235. Black surrounds the box, so that the TV has both extremes in the picture. The bars blink as in 1.1.

</details>

<a id="t1-3"></a>

## 1.3 · Sharpness and edges

**File:** [03-sharpness](../../assets/patterns/3-sharpness.mp4) · 3 minutes · tests player and TV

**The question.** Does the TV draw outlines that are not in the film? And does it cut off the edges?

**Go close:** judge the 1-pixel lines from about half a meter. On a 43-inch 4K TV a pixel is a quarter of a millimeter, and from the sofa even a perfect TV shows an even gray.

| What you see | What it means, and what to do |
|---|---|
| **Clean edges**, and the 1-pixel lines are separate | Right |
| **Light or dark outlines** around squares, circles and lines | *Sharpness* is adding them. **On the TV:** lower [Sharpness](../../settings/settings-explained.md#sharpness) until they go away |
| **The 1-pixel lines turn into an even gray**, seen from close up | *Sharpness* too low, or the picture is scaled. Raise it a little; if nothing changes, play [0.3](0-start-here.md#t0-3) |
| **The outer white line is missing** on one or more sides | The TV enlarges the picture. **On the TV:** picture size on *Just Scan*, *Original* or *Fit* ([overscan](../../settings/settings-explained.md#overscan-and-aspect)) |

**How much is cut off?** The thin frames show it: they lie at 1, 2.5 and 5 % from the edge. The first one that you see tells you the loss.

**Zero is not always neutral.** On some TVs the neutral point of *Sharpness* is 0, on others 10 or 50: the pattern decides, not the number.

**Why it matters.** An outline looks like sharpness for five minutes and like a cartoon for two hours. It also covers the real detail.

<details markdown="1">
<summary>For experts: how it is made</summary>

Lines of 1, 2 and 3 pixels, upright and level, at 25 and 75 % on a gray of 50 %: not black and white, because a halo needs room to show on both sides. Squares, circles and single lines of 1 to 16 pixels make the outlines easy to find.

</details>

<a id="t1-4"></a>

## 1.4 · Gray steps

**File:** [04-gray-steps](../../assets/patterns/4-gray-steps.mp4) · 3 minutes · tests everything together

**The question.** From black to white: is every step there, and is it gray?

| What you see | What it means, and what to do |
|---|---|
| **Eleven different steps, all gray** | Right. The first, 0, is black like the background: you find it only by its number |
| **Two steps alike** at the dark or the bright end | Black level or *Contrast*: go back to [1.1](#t1-1) and [1.2](#t1-2) |
| **All steps bluish** | Color temperature too cool. **On the TV:** *Warm*, *Warm 2* or *Warm 50* ([color temperature](../../settings/settings-explained.md#color-temperature)) |
| **Some steps pink or green** | The white balance drifts. Small drifts are normal; large ones need a [calibration](../08-calibration.md) |
| **Very fine steps** in the dark ramp | Normal: this file has 8 bits |
| **Wide jumps or stripes** in the ramps | The processing of the TV. Turn off *Dynamic contrast* and the other [enhancers](../../settings/settings-explained.md#picture-enhancements) |

**Your eye gets used to a tint** in a few minutes and then sees it as white. Compare with daylight on white paper, or look away for a moment. [Why the eye can't judge white](../03-color.md#why-the-eye-cant-judge-white).

**The lower ramp** goes only to 25 %. Note where you first see light, then turn the enhancers on and off: if the point moves, they change the shadows.

<details markdown="1">
<summary>For experts: how it is made</summary>

Steps of 10 %. The ramps contain every 8-bit code from 16 to 235, and from 16 to 71: no code is skipped, so each jump you see is made on the way.

</details>

<a id="t1-5"></a>

## 1.5 · Shape

**File:** [05-shape](../../assets/patterns/5-shape.mp4) · 3 minutes · tests player and TV

**The question.** Is the picture stretched?

| What you see | What it means, and what to do |
|---|---|
| **A round circle** | Right |
| **An egg**, wider than tall | The picture is stretched. **On the TV:** aspect ratio on *Original*, *16:9* or *Just Scan*. Check the player too: it may have its own zoom |
| **The lines marked 1.85:1 are missing** at the top and bottom | The picture is enlarged: see [1.3](#t1-3) |

**If you are not sure,** measure the circle with a tape: height and width must be equal.

**What the lines show.** They mark where the picture of a film ends: 2.39:1 for most widescreen films, 1.85:1 for many others, 4:3 for old ones. What lies outside is the black bars, and it is right that they are there: [Aspect ratios](../05-aspect-ratios.md).

<details markdown="1">
<summary>For experts: how it is made</summary>

A circle of 1,440 pixels in diameter on a grid of 240, centered on the corner between four pixels. The shapes measure 3,840 × 2,076 (1.85:1), 3,840 × 1,606 (2.39:1) and 2,880 × 2,160 (4:3) pixels.

</details>

**Next:** [folder 2, HDR](2-hdr.md).
