# Picture processing: super resolution, AI and motion

> SR, AI-SR, AI-PQ and MEMC are not formats. They are things that a TV or a box does to the picture after decoding it. This page explains what each one does, when it helps and when it harms. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

| Function | For films | When it can be useful |
|---|---|---|
| **AI-PQ** (automatic picture) | Off | TV programs and sport, if you like the result |
| **AI-SR**, **Super Resolution** | Off with 4K and good HD | Lowest step with DVD and very soft streams |
| **MEMC** (motion smoothing) | Off | Sport; films only if jerky pans really bother you, lowest step |
| **Dynamic contrast** | Off | A bright room, after trying [gamma 2.2](../settings/settings-explained.md#gamma) |

Two rules save a lot of trouble:

1. **Only one device should process.** If the box upscales with AI and the TV sharpens as well, you get two layers of outlines. Choose the better one and switch the other off.
2. **Filmmaker Mode switches most of this off** on the TV, but not on the box. Look in the box's own picture menu too.

Recommended values are in [Picture enhancements](../settings/settings-explained.md#picture-enhancements) and [Motion interpolation](../settings/settings-explained.md#motion-interpolation).

## Every screen has to upscale

A 4K screen has 8.3 million pixels, an HD film 2.1. Something must fill in the other three out of four, whatever your settings. What differs is how:

| Method | How it works | Result |
|---|---|---|
| **Repeat the pixels** | Each pixel becomes a small square | Jagged edges; useful only for test patterns and old games |
| **Simple filter** (bilinear, bicubic) | Averages the neighbors | Smooth and a little soft |
| **Better filter** (Lanczos and similar) | Looks at more neighbors | Sharper, with faint outlines |
| **Super resolution (SR)** | Finds edges and textures and redraws them sharper | Crisp, sometimes artificial |
| **AI super resolution (AI-SR)** | A neural network, trained on pairs of small and large pictures, guesses what should be there | Crisp; it can invent |

**No method can bring back what the file does not contain.** It can only make a likely guess. That is fine for a logo or a letter, and less so for a face in the background.

## Super resolution and AI-SR

**History.** TVs with a "super resolution" chip appeared around 2010 ❓. 💬 The AI version needs a part of the chip made for neural networks (NPU). ✅ MediaTek, whose chips are in many TVs, describes its AI-SR as real-time upscaling to the screen's resolution that also touches sharpness and color and reduces noise and jagged edges ([MediaTek](https://i.mediatek.com/digital-tv)). Among TV boxes, Amlogic uses the name: a maker of boxes gives its S905X5 chip a unit of 3.2 to 4 TOPS (trillions of operations per second) for it ([Homatics](https://www.homatics.com/blogs/smart-home-guides/the-next-step-in-home-entertainment-amlogic-s905x5-and-homatics-vision)). Boxes with other chips, such as the Google TV Streamer, don't advertise it.

⚠️ Sellers write "HD becomes near-4K". That is advertising. We found no independent measurement of AI-SR on TV boxes. ❓

| Helps | Harms |
|---|---|
| DVD and HD with clean edges: animation, text, graphics | Film grain: it is taken for noise, or sharpened into sand |
| Soft streams at 720p | Faces far away, hair, grass: invented texture |
| | Pictures that are already sharp |

**Check it:** our [detail files](16-test-files.md#processing-files) show the same drawing at 540p, 720p, 1080p and 2160p. With AI-SR on, compare the small ones with the 2160p one, which is the truth.

## AI-PQ

**In short:** PQ here means *picture quality*. It has nothing to do with the PQ curve of HDR.

**How it works.** ✅ The chip recognizes faces and kinds of scenes while you watch, and changes saturation, brightness, sharpness and noise reduction to suit ([MediaTek](https://i.mediatek.com/digital-tv)). Other makers use the same idea under names such as *AI Picture*, *AiPQ Engine* or *scene detection*.

| Strong points | Weak points |
|---|---|
| No settings to learn | The film's look changes from scene to scene, and nobody chose it |
| Can help poor TV channels | It adds to the other enhancers |
| | You can't see what it is doing |

With Dolby Vision it may already be off. ✅ A report on a Hisense U75 found in its system log that the AI picture is locked off in Dolby Vision ([CleanYourTV](https://github.com/Gathin23/cleanyourtv/blob/main/examples/hisense-u75-hengshan/README.md)). That is one model; others may differ.

**Check it:** in our *constant-center* file the center never changes and only the surroundings do: night, sky, grass, snow. If the center changes, AI-PQ or dynamic contrast is working.

💬 For films we keep it off. The colorist has already done this job, scene by scene, and knew what the scene was for.

## MEMC: motion smoothing

**In short:** the technical name of what TVs sell as *TruMotion*, *Motionflow* or *Auto Motion Plus*. It stands for *motion estimation, motion compensation*.

**How it works.**

1. **Estimation:** the chip compares two pictures, block by block, and works out where each block has moved.
2. **Compensation:** it builds new pictures in which each block is part of the way along.

From 24 pictures per second you get 60 or 120, and most of them never existed.

**Why halos appear.** When a person walks in front of a wall, part of the wall is uncovered. That part exists in only one of the two pictures, so there is nothing to compare it with, and the movement is guessed wrongly. ✅ This is the known origin of the halo around moving people ([US patent 8,537,283](https://patents.google.com/patent/US8537283), background section). Thin repeated objects, such as fences, confuse it as well.

| Strong points | Weak points |
|---|---|
| Sport and pans become easier to follow | The "soap opera effect" in films |
| Less stutter on fast screens such as OLED | Halos and tears around moving things |
| Less blur on LCD | Delay: wrong for video games |

**Check it:** our [motion files](16-test-files.md#motion-files) have a picture that slides behind a fence. Broken edges around the posts are the mark of MEMC. If the 24 file moves as smoothly as the 60 one, it is on. The slow pan *pan-24* shows it even better: it must advance in small steps, all equal.

Why films look right at 24 is explained in [Frame rate and motion](02-frame-rate-and-motion.md#interpolation-and-the-soap-opera-effect).

## Other names you may find

| Name | What it is | For films |
|---|---|---|
| **Noise reduction (NR, DNR, MPEG NR)** | Blurs what it takes for noise | Off: it removes grain and detail. [Check it](16-test-files.md#settings-files) with *noise-reduction-24* |
| **De-contour, smooth gradation** | Hides stripes in skies | Off, or lowest step |
| **SDR to HDR, HDR enhancer, AI-HDR** | Stretches normal video to look like HDR | Off |
| **Local contrast, dynamic tone mapping** | Changes brightness area by area or scene by scene | See [HDR tone mapping](../settings/settings-explained.md#hdr-tone-mapping) |
| **MJC, FRC** | Other names for MEMC | Off |
| **Black frame insertion (BFI)** | Darkens the screen between pictures | Off: the picture gets dark, and [edges double](02-frame-rate-and-motion.md#the-methods-one-by-one) |

On a box, set the output so that it does *not* turn everything into HDR or Dolby Vision. SDR films should leave the box as SDR ([why](../settings/settings-explained.md#match-frame-rate-and-dynamic-range)).

<details markdown="1">
<summary>For experts: testing a processing function properly</summary>

- Change **one** function at a time, with the same file, in the same picture mode. Take a photo of each with the phone's exposure locked.
- Pause may switch the processing off or change it. Judge while the file is playing.
- Upscaling happens in the box if its output is set to 4K, in the TV if the output follows the source. To test the TV's upscaler, set the box to output 1080p, or play the file from a USB stick in the TV.
- A file at 2160p should not be changed at all by SR. If it is, the function is also sharpening.
- The circle with finer and finer rings in the detail files is the severest part. New rings or waves that the 2160p file doesn't have are invented.
- A neural network can't be described by a curve, and its version changes with the firmware. Any judgment holds for the day it was made.

</details>
