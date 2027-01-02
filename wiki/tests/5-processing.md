# 5 · Processing tests

> Keep this page open while you play the folder `5-processing`: the same drawing at four sizes. It shows what the TV or box adds when it enlarges a picture. The labels are explained in the [README](../../README.md#reliability-labels).

## What to do

1. **Don't start from the first file: play [5.4](#t5-4) first** and learn how the drawing should look. It is the original, in 4K.
2. Play [5.3](#t5-3), HD, with *Super Resolution*, *AI-SR* or *AI upscaling* **off**, then **on** (on the TV or on the box, whichever [does the enlarging](#how-to-read-the-drawing)).
3. Keep the setting that looks more like 5.4. Not the one that looks sharper.
4. Curious? Do the same with 5.2 and 5.1, the sizes of HD channels and of DVD.

| Test | The question |
|---|---|
| [5.1](#t5-1) | What becomes of a picture as small as a DVD? |
| [5.2](#t5-2) | And of an HD channel at 720p? |
| [5.3](#t5-3) | And of a Blu-ray or an HD film in streaming? |
| [5.4](#t5-4) | What does the original look like? |

## How to read the drawing

![Above, the original: fine rings, a star with thin rays and small writing. Below, the same drawing at 540 lines, enlarged: the finest parts are gone](../../assets/test-stills/5-1.webp)

*Above: the original, 5.4. Below: the smallest version, 5.1, simply enlarged. What is missing was lost when the file was made, and it is not a fault of your TV.*

| Look at | Good | Bad, and what to do |
|---|---|---|
| **The small writing** | Sharper than with the function off | Letters with outlines, or joined together: one level lower |
| **The rings** on the left | They fade into gray toward the edge | New rings, arcs or crosses that 5.4 doesn't have: they are invented |
| **The star**, near its center | The rays melt into gray | Knots and curls: invented |
| **The slanted lines** | Smooth | Small steps, as on a staircase: poor enlargement. Here the function can really help |
| **Every edge** | No outline | Light or dark outlines: lower *Super Resolution*, then *Sharpness* |

**Who does the enlarging?** With the box at 2160p, **the box**. With the TV's own apps, or a box that sends the original size, **the TV**. Try both and keep the better one: [TV or box](../../settings/tv-or-box.md).

**Why it matters.** No method can bring back what the file doesn't contain: it can only guess ([Upscaling](../14-picture-processing.md#upscaling)). A good guess helps an old film. A bold one turns grain into sand and draws faces that were not there. For films from a good source, off or low is the safer choice. 💬 More: [Super resolution and AI-SR](../14-picture-processing.md#super-resolution-and-ai-sr).

<details markdown="1">
<summary>For experts: how they are made</summary>

One 4K drawing, made smaller with a good filter (Lanczos) and stored at 960 × 540, 1,280 × 720, 1,920 × 1,080 and 3,840 × 2,160, in H.264 at very high quality. The rings are a zone plate that reaches lines one pixel wide at the edge. The star has 36 pairs of rays. So every detail that is missing in the small versions was lost when shrinking, and everything new on your screen was added while enlarging.

</details>

<a id="t5-1"></a>

## 5.1 · Detail, 540p

**File:** [01-detail-540p](../../assets/test-pack/5-processing/01-detail-540p.mp4) · 1 minute 30 seconds

**What it stands for.** A DVD, or a stream on a slow line. One pixel has to become sixteen. Here the function makes its largest difference, for better and for worse: letters improve, and invented lines are easy to find.

<a id="t5-2"></a>

## 5.2 · Detail, 720p

**File:** [02-detail-720p](../../assets/test-pack/5-processing/02-detail-720p.mp4) · 1 minute 30 seconds

**What it stands for.** Many HD channels. One pixel becomes nine.

<a id="t5-3"></a>

## 5.3 · Detail, 1080p

**File:** [03-detail-1080p](../../assets/test-pack/5-processing/03-detail-1080p.mp4) · 1 minute 30 seconds

**What it stands for.** Blu-ray and HD streaming, the case you will meet most often. One pixel becomes four. **If you have time for one file only, play this,** then 5.4. The difference between off and on is small: if you can't see it from the sofa, leave it off.

<a id="t5-4"></a>

## 5.4 · Detail, 2160p

**File:** [04-detail-2160p](../../assets/test-pack/5-processing/04-detail-2160p.mp4) · 1 minute 30 seconds

**What it stands for.** The truth, pixel for pixel. Nothing needs to be enlarged. **If you see outlines here too,** they come from *Sharpness*: lower it, with [1.3](1-basics.md#t1-3). If the finest rings look gray from half a meter too, something scales the picture: [0.3](0-start-here.md#t0-3).

**Next:** [folder 6, sound](6-sound.md).
