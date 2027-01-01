# Aspect ratios and black bars

> Why films leave black bars on your TV, what to do about them, and how cinema ended up with so many shapes. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

| Situation | What to do |
|---|---|
| Any film, any TV | Set the [picture size](../settings/settings-explained.md#overscan-and-aspect) to the option that changes nothing: *Just Scan* or *Original* on LG, *16:9 Standard* or *Fit to screen* on Samsung, *Full pixel* on Sony, *Original* on Philips. Then leave it there |
| Black bars above and below | Nothing. The film is wider than the TV, and the bars are correct |
| Black bars at the sides (old series, classics, some new films) | Nothing. The picture is narrower than the TV |
| An old 4:3 series looks fat | Something is stretching it. Choose *Original*, *Auto* or *4:3* on the TV, then check the player |
| The bars come and go during the film | Nothing. The film [changes shape on purpose](#imax-and-films-that-change-shape) |
| Subtitles appear inside the bar | Good: they do not cover the picture. Another reason not to zoom |
| You fear the bars will mark an OLED | Watch films normally and vary what you watch ([details](#can-the-bars-damage-an-oled)) |
| A projector with an ultra-wide screen | This is the one place where enlarging makes sense ([details](#ultra-wide-projector-screens)) |

**Bars at the top, the bottom *and* both sides** are different. The picture has been shrunk twice, once by the video file and once by the player or the TV. Check the picture size on both. If the frame is part of the file itself, zooming is a fair repair.

⚠️ TV manuals often treat bars as a fault. Philips suggests *Fill screen* and Samsung suggests setting the TV to full screen ([Philips](https://www.documents.philips.com/assets/20260612/2ee00c7cf21142feb22eb467005ac88c.pdf), [Samsung](https://www.samsung.com/uk/support/model/QE55S95FATXXU/) manuals). For films, ignore that advice. **Filmmaker Mode** can settle it for you: on the Panasonic we checked, the shape cannot be changed at all in that mode ([manual](https://help.na.panasonic.com/wp-content/uploads/2025/10/TV77Z8BAP_eHELP_ENG.pdf)).

## Why there are bars

The **aspect ratio** is the width of a picture divided by its height. A TV is 16:9, which is 1.78:1: for every meter of height it is 1.78 meters wide. Films are made in many other shapes. When the two do not match, part of the screen stays empty, and empty means black.

![Six drawings of a 16:9 TV. A 1.33 picture fills 75 percent of the screen, 1.85 fills 96, 2.00 fills 89, 2.20 fills 81, 2.39 fills 74 and 2.76 fills 64](../assets/charts/aspect-tv.svg)

✅ Our calculation, to scale.

You can remove the bars only by losing something else:

![A 2.39 film on a 16:9 TV in three ways. In the original size 26 percent of the screen is black. Zoomed, 26 percent of the film is cut off and two people at the edges disappear. Stretched, everything is 34 percent too tall](../assets/charts/aspect-zoom.svg)

✅ Our calculation. The scene is invented, the proportions are exact.

- **Zoom** enlarges the picture and cuts 13 % from each side. Two people talking at the edges of the frame may vanish.
- **Stretch** keeps everything and makes it 34 % too tall.
- **"Smart" stretch** modes change the shape by different amounts across the picture, so people change width as they walk across it.

💬 The director and the cinematographer chose that rectangle and placed things inside it. If the picture feels small, a bigger screen or a closer seat helps more than a zoom.

## How much of the screen the bars take

| Film shape | Black part of a 16:9 TV | Where you find it |
|---|---|---|
| 1.19 | 33 %, at the sides | First sound films; *The Lighthouse* ([American Cinematographer](https://theasc.com/article/stormy-isle-the-lighthouse/)) |
| 1.33 (4:3) | 25 %, at the sides | Silent films, older TV programs, *Zack Snyder's Justice League* ([Den of Geek](https://www.denofgeek.com/movies/zack-snyder-justice-league-4-3-aspect-ratio/)) |
| 1.37 (Academy) | 23 %, at the sides | Hollywood from 1932 to the early 1950s |
| 1.66 | 7 %, at the sides | Many European films; *The Brutalist* ([RedShark](https://www.redsharknews.com/why-epic-period-drama-movie-the-brutalist-was-shot-on-vistavision)) |
| 1.78 (16:9) | None | TV programs |
| 1.85 ("flat") | 4 % | Very many films |
| 2.00 | 11 % | *House of the Dragon* ([American Cinematographer](https://theasc.com/article/crafting-legacy-for-house-of-the-dragon/)), *Stranger Things* ([British Cinematographer](https://britishcinematographer.co.uk/tim-ives-asc-goes-back-to-the-future-for-stranger-things-3/)) |
| 2.20 | 19 % | 70 mm films; the scenes of *Oppenheimer* not shot in IMAX |
| 2.39 ("scope") | 26 % | Most big adventure films |
| 2.76 | 36 % | *Ben-Hur* (1959), *The Hateful Eight* ([American Cinematographer](https://theasc.com/article/wide-wide-west-the-hateful-eight/)) |

✅ Our calculation: black part = 1 − (narrower ratio ÷ wider ratio). On a 55-inch TV, a 2.39 film leaves two bars of about 9 cm each; on a 65-inch TV, about 10 cm.

A side effect: a 4:3 series and a 2.39 film use almost the same share of the screen. The film only *looks* bigger because it reaches both sides.

<details markdown="1">
<summary>For experts: pixels really used, and cinema files</summary>

- A 2.39 film in a 3840 × 2160 file fills 3840 × **1607** pixels (3840 ÷ 2.39; real files round to a nearby even number). That is 6.2 million pixels out of 8.3, or 74 %. In HD it fills 1920 × 803.
- On discs the bars are part of the picture itself, which is always 16:9. Nothing is hidden under them, so no TV setting can bring back "missing" picture.
- Digital cinema uses two main shapes. ✅ At 4K, *flat* (1.85) is 3996 × 2160 pixels and *scope* (2.39) is 4096 × 1716; at 2K they are 1998 × 1080 and 2048 × 858 ([SMPTE ST 428-1](https://pub.smpte.org/latest/st428-1/st428-1-2019.pdf), table A.1).
- So a 4K scope film loses a little width at home: 3840 pixels instead of 4096, or 6 % fewer in each direction.
- Other shapes travel inside those two, with bars in the cinema file as well. An old 1.33 film, for example, is placed in a flat file with black sides ([ISDCF](https://www.isdcf.com/registry/projectoraspectratios/)).
- "2.35", "2.39" and "2.40" usually mean the same kind of film. The [history below](#why-scope-has-three-numbers) explains why there are three numbers.

</details>

## Can the bars damage an OLED?

An OLED pixel ages as it lights up. Under a black bar the pixels rest, so after thousands of hours that area could end up slightly brighter than the rest.

✅ RTINGS tested this on one 2016 LG OLED that showed bars for almost **5,000 hours**, two hours out of every five and a half. The bars were just becoming visible on plain full-screen colors, and not in normal content. Their conclusion: they do not expect bars to cause problems ([RTINGS](https://www.rtings.com/tv/learn/permanent-image-retention-burn-in-lcd-oled)).

⚠️ Manufacturers are more cautious. Philips lists black bars among the still images to avoid for long periods ([manual](https://www.documents.philips.com/assets/20260612/2ee00c7cf21142feb22eb467005ac88c.pdf)). 💬 Our reading: a film every evening is not a worry, a screen that shows the *same* bars all day long is a different matter. Leave the TV's pixel shift and panel care functions on.

## Ultra-wide projector screens

Some home cinemas have a 2.35 or 2.40 screen. There the film's shape and the screen's shape match, and the bars can fall outside the screen. There are two ways ([High-Def Digest](https://bluray.highdefdigest.com/news/show/HD_Advisor_Tutorial__2351_Constant_Height_Projection/2798)):

| | Zoom the projector | Anamorphic lens |
|---|---|---|
| How it works | The picture is enlarged until the bars fall above and below the screen | The projector stretches the film over all its pixels, and a special lens widens it back |
| Good | Cheap; some projectors remember the positions (*lens memory*) | Uses every pixel, brighter |
| Less good | Dimmer picture, faint light above and below the screen | Expensive, needs matching video processing |

**Watch the subtitles.** Many discs print them inside the lower bar, so on this kind of screen they land on the wall. Check that your player or projector can move them up. Films that change shape are also a problem, because the tall scenes spill over the screen.

<details markdown="1">
<summary>For experts: how much light you lose</summary>

✅ Our calculation, for a 2.39 screen compared with a 16:9 picture of the same height, assuming the projector gives the same light at every zoom position.

- **Zoom:** the picture becomes 1.34 times larger in both directions, so its area grows 1.81 times and brightness falls to **55 %**.
- **Anamorphic lens:** only the width grows, by 1.34 times, so brightness falls to **74 %**, minus what the extra glass absorbs.

Real zoom lenses pass a different amount of light at each position, so measure your own.

</details>

## IMAX and films that change shape

Some films switch between two shapes. The scenes shot with IMAX cameras are taller, and at home they fill the TV, while the rest keeps its bars.

![Four frames of the same width. Compared with a 2.39 picture, 1.90 shows 26 percent more, 1.78 shows 34 percent more and 1.43 shows 67 percent more](../assets/charts/aspect-imax.svg)

✅ Our calculation, for frames of the same width. The extra picture is drawn half above and half below; in real films it can be divided differently.

| Shape | Where |
|---|---|
| **1.43** | IMAX film (*15/70*) in the tallest cinemas, and some digital IMAX cinemas with two laser projectors |
| **1.90** | Most digital IMAX cinemas; *IMAX Enhanced* on Disney+ |
| **1.78** | IMAX scenes on many discs, cut to the shape of the TV |

✅ The first two come from the technical notes for *Oppenheimer* ([in70mm.com](https://in70mm.com/presents/1970_imax/2023_oppenheimer/format/index.htm)).

**The version matters.** The same film can have different shapes on disc and in streaming:

- *The Dark Knight* on 4K disc moves between 2.39 and 1.78 ([High-Def Digest](https://ultrahd.highdefdigest.com/52415/thedarkknight4kultrahdbluray.html)).
- *Oppenheimer* moves between 2.20 and 1.78 on disc, and stays at 2.20 in streaming ([High-Def Digest](https://ultrahd.highdefdigest.com/123580/oppenheimer4kultrahdbluray.html)).
- *Interstellar* kept its bars throughout in streaming when a journalist checked in 2023 ([TechRadar](https://techradar.com/streaming/entertainment/oppenheimer-is-coming-to-streaming-at-the-end-of-november-but-heres-why-im-buying-it-on-4k-blu-ray-instead)).
- On **Disney+**, IMAX Enhanced titles open up to 1.90, "up to 26 % more picture". It began in November 2021 with 13 Marvel films, in selected scenes ([Disney+](https://press.disneyplus.com/news/imax-enhanced-on-disney-plus-launches-november-12-disney-plus-day)); the [current page](https://disneyplus.com/IMAXEnhanced) also lists newer titles. To choose, open the film's **Versions** tab: it offers *IMAX Enhanced* and *Widescreen* ([Disney+ help](https://help.disneyplus.com/article/disneyplus-imax-enhanced)).

Even the disc does not show the whole IMAX film frame: cutting 1.43 to 1.78 removes about 20 % of its height.

💬 More picture is not always better picture. A film composed for 2.39 and opened up for IMAX may have empty space above the heads ([video 35:04](https://youtu.be/JYg0rBfAz6U?t=2104)). Where both versions exist, choose the one you enjoy.

<details markdown="1">
<summary>For experts: the IMAX frame</summary>

- ✅ The IMAX film camera exposes 70.41 × 51.61 mm on 65 mm film ([SMPTE 417M](https://pub.smpte.org/latest/st417/st0417-2005_stable2015.pdf)). At most 69.60 × 48.56 mm is projected, a ratio of 1.435 ([SMPTE 419M](https://pub.smpte.org/pub/st419/st0419-2005_stable2016.pdf)).
- ⚠️ Many sites, and the [Film Atlas](https://mail.filmatlas.com/entry/288), give the camera height as 52.63 mm. The Film Atlas itself adds 2.032 inches, which is 51.61 mm, so we follow the standard.
- "15/70" means 15 perforations per frame, on 70 mm film for projection. The film runs sideways.
- ⚠️ "IMAX can't be edited digitally" ([video 32:52](https://youtu.be/JYg0rBfAz6U?t=1972)): IMAX negatives are routinely scanned, in 8K for *Oppenheimer* (see [image pipeline](01-image-pipeline.md#imax-70-mm)). Cutting the negative by hand is for the film prints.
- 1.90 is close to the full chip of a digital cinema projector: 4096 ÷ 2160 = 1.896.

</details>

## A short history of aspect ratios

| Year | Format | Shape | What was new |
|---|---|---|---|
| 1890s | Silent 35 mm film | about 1.33 | Four perforations per frame; the shape TV later copied |
| Late 1920s | Sound on film (*Movietone*) | about 1.19 | The soundtrack takes space from the picture |
| 1932 | **Academy** | 1.37 | One agreed size for cameras and projectors |
| 1952 | **Cinerama** | 2.59 | Three films side by side on a curved screen |
| 1953 | **CinemaScope** (Fox) | 2.55, then 2.35 | A lens squeezes a wide picture onto normal film |
| 1953 | Cropped widescreen | 1.66 to **1.85** | Top and bottom covered in the projector |
| 1954 | **VistaVision** (Paramount) | 1.66 to 2.00, usually 1.85 | Film runs sideways: a negative 2.7 times larger |
| 1955 | **Todd-AO** | 2.20 | 65 mm negative, 70 mm prints |
| 1957 | **Ultra Panavision 70** (first called *MGM Camera 65*) | 2.76 | 65 mm plus a mild squeeze |
| 1970 | **IMAX** | 1.43 | A frame ten times larger than 35 mm |
| 1984 | **16:9** proposed | 1.78 | One shape for many |

✅ Sources: FIAF's Film Atlas ([Academy](https://filmatlas.com/entry/114), [Cinerama](https://www.filmatlas.com/entry/148), [CinemaScope](https://www.filmatlas.com/entry/149), [VistaVision](https://www.filmatlas.com/entry/163), [Todd-AO](https://www.filmatlas.com/entry/169), [Ultra Panavision 70](https://www.filmatlas.com/entry/181), [IMAX](https://mail.filmatlas.com/entry/288)), the [American WideScreen Museum](https://widescreenmuseum.com/widescreen/evolution.htm) for cropped widescreen, and [Mark Schubin](https://www.sportsvideo.org/wp-content/uploads/2013/10/Searching-for-the-Perfect-Aspect-Ratio.pdf) for 16:9.

**Why cinema went wide.** In 1950, 9 % of American homes had a TV; by 1954 it was 56 % ✅ ([US Census Bureau](https://www2.census.gov/library/publications/2004/compendia/statab/123ed/hist/hs-42.pdf)). Cinemas were losing their audience, and Hollywood offered what a small, almost square screen could not. The wide shapes that leave bars on your TV today began there.

![Camera negatives drawn to scale. Compared with a 35 mm Academy frame, a 35 mm scope frame has 1.2 times the area, VistaVision 2.7 times, 65 mm with five perforations 3.4 times and IMAX 15/70 ten times](../assets/charts/aspect-film.svg)

✅ Our calculation from [SMPTE 59](https://pub.smpte.org/latest/st59/st0059-1998_stable2015.pdf), [SMPTE 215](https://pub.smpte.org/latest/st215/st0215-1995_stable2015.pdf), [SMPTE 417M](https://pub.smpte.org/latest/st417/st0417-2005_stable2015.pdf) and, for VistaVision, the [Film Atlas](https://www.filmatlas.com/entry/163). A larger negative means finer grain and more detail.

### How a wide film fits on narrow film

An **anamorphic** lens squeezes the picture sideways while filming. In the cinema a second lens widens it again.

![A 35 mm scope print and its projection. On the film the picture is 20.96 by 17.53 millimeters and everything looks thin; the lens makes it twice as wide, which gives 2.39 to 1](../assets/charts/aspect-squeeze.svg)

✅ Our calculation from [SMPTE 195](https://pub.smpte.org/pub/st195/st0195-2000.pdf): 2 × 20.96 ÷ 17.53 = 2.39.

Not every 2.39 film is anamorphic. Many are shot with normal lenses and cropped: *Titanic*, for example, was shot in **Super 35**, which uses the full width of the film ([DVDfever](https://dvd-fever.co.uk/titanic)).

### Why "scope" has three numbers

⚠️ "The standard moved to 2.39 in 1970" is almost right. The film did not become wider: the visible strip became slightly *lower*, to hide the joins between shots. John Pytlak of Kodak traced it through the journals of the SMPTE, the engineers' society that writes these standards ([American WideScreen Museum](https://widescreenmuseum.com/widescreen/apertures.htm)):

| Published | Projected area (inches) | Shape after the 2× lens |
|---|---|---|
| March 1957 | 0.912 × 0.715 | 2.55, with magnetic sound |
| December 1957 | 0.839 × 0.715 | 2.35 |
| Proposed September 1970, published October 1971 | 0.838 × 0.700 | 2.39 |
| August 1993 | 0.825 × 0.690 | 2.39 |

"2.35" survived as a habit, and "2.40" is 2.39 rounded.

<details markdown="1">
<summary>For experts: dates and details that sources disagree on</summary>

- **Academy, 1931 or 1932?** The American WideScreen Museum says 1931. The Film Atlas cites the documents: the Academy wrote to the studios on 16 February 1932, asking for a camera frame of 0.868 × 0.631 inches "effective immediately". The projected frame was 0.825 × 0.600 inches, or 1.375.
- **CinemaScope** was first shown at 2.66, in spring 1953, with the sound on a separate film. *The Robe* opened at 2.55 on 16 September 1953. The change to 2.35 is dated 1955 by the museum and 1956 by the Film Atlas; the standard followed in December 1957.
- **VistaVision negative.** The Film Atlas gives 37.38 × 25.32 mm, the museum 1.495 × 0.991 inches (37.97 × 25.17 mm) and [Kodak](https://www.kodak.com/content/products-brochures/Film/Film-Format-Choices-Infographic.pdf) 37.72 × 24.92 mm. The areas differ by less than 2 %. "Twice the size of 35 mm" is right against a full 35 mm frame; against the Academy frame it is 2.7 times.
- **70 mm: 2.20 or 2.21?** The projected area in [SMPTE 152](https://pub.smpte.org/latest/st152/st0152-2003_stable2010.pdf) is 48.56 × 22.10 mm, or 2.197. The Film Atlas gives 2.21 for Todd-AO.
- **Ultra Panavision 70.** 2.197 × 1.25 gives 2.75; the name on the poster is 2.76. The first film shot this way, *Raintree County* (1957), was only shown in 35 mm; *Ben-Hur* (1959) was the first shown at 2.76. The Film Atlas counts nine films before 1966, *American Cinematographer* ten.
- **US television.** A video gives 1 % of homes in 1946 ([video 09:58](https://youtu.be/JYg0rBfAz6U?t=598)). ⚠️ An industry estimate says 0.1 % ([Early Television Museum](https://earlytelevision.org/us_tv_sets.html)). The Census table starts in 1950.
- ❌ "2.76 is the widest format ever" ([video 25:44](https://youtu.be/JYg0rBfAz6U?t=1544)): the finale of Abel Gance's *Napoléon* (1927) widens to [three times the normal picture](https://www.bfi.org.uk/features/napoleon-highlights-abel-gance-silent-film), on three screens. Three 1.33 frames side by side make 4:1.

</details>

## Why TVs are 16:9

16:9 was a compromise. On 4 May 1984 Kerns Powers, an engineer at RCA Laboratories, proposed it to the SMPTE group working on high-definition production. He looked for the shape that treats the narrowest pictures (1.33) and the widest (2.35) equally ✅ ([Schubin, SMPTE Journal, 1996](https://www.sportsvideo.org/wp-content/uploads/2013/10/Searching-for-the-Perfect-Aspect-Ratio.pdf)).

The answer is the *geometric mean*: √(1.33 × 2.35) = 1.77. It was rounded to 16:9, which suited the electronics. Your TV gives a 4:3 series and a 2.35 film almost the same area, 75 % and 76 % of the screen.

<details markdown="1">
<summary>For experts: praise and second thoughts</summary>

- The shape was meant for **shooting**: a camera frame that could contain every other format. It became the shape of the *display* within a few years.
- Not everybody agreed. In 1994 the American Society of Cinematographers asked for a 2:1 TV instead, as "an adequate, if not ideal" standard (quoted by Schubin).
- 💬 Ten years after the working group's choice, Powers himself said the choice was less obvious than it had seemed, according to a column in [TV Tech](https://tvtechnology.com/opinions/so-everyone-is-wrongnow-what).
- ⚠️ The vote is often called unanimous. Schubin writes that this has been disputed.
- A standards committee had already recommended about 1.8:1 in 1930, for a wide film that never succeeded.

</details>

## Why so many series are 2:1

A 2:1 picture has thin bars, 11 % of the screen. It looks wider than ordinary TV and still fills most of a TV or a phone.

For *House of the Dragon* the makers wanted 2.4, and HBO refused. They settled on 2:1 ([American Cinematographer](https://theasc.com/article/crafting-legacy-for-house-of-the-dragon/)). 💬 2:1 is a compromise: wider than TV, with bars thin enough for a broadcaster to accept.

❌ 2:1 is not a Netflix invention. The cinematographer **Vittorio Storaro** proposed it as one shape for both cinema and TV, halfway between 65 mm film and high-definition TV, first under the name *Univision* and then *Univisium* ([his proposal](https://cinematography.net/Files/univision.pdf), [2001 interview](https://theasc.com/article/novel-approach-to-dune-storaro/)). It is older still: a process called Superscope used 2:1 in the 1950s ([American Cinematographer](https://theasc.com/article/summary-of-current-widescreen-systems-of-photography/)).

A video adds other reasons why streaming services accept bars ([video 35:35](https://youtu.be/JYg0rBfAz6U?t=2135)): fewer pixels to draw in visual effects 🎬, black areas that need almost no data ⚠️ (true, but a small gain), and bars that simply "feel like cinema" 💬.

## When the TV version shows more, or less

Older tapes, DVDs and TV broadcasts often filled the 4:3 screen. There were two ways to do it:

- **Pan and scan** cuts the sides of a wide film and moves the visible part to follow the action. A 2.39 film loses 44 % of its picture ✅ (our calculation).
- **Open matte** uncovers parts of the film frame that the cinema had hidden above and below. You see *more*, but nobody meant you to: microphones and the tops of sets can appear ([American WideScreen Museum](https://widescreenmuseum.com/widescreen/evolution.htm)).

⚠️ *Titanic* is the usual example of "more picture on the old tape". It was only partly so: some shots showed more above and below, and lost some of the sides ([DVDfever](https://dvd-fever.co.uk/titanic)).

⚠️ *The Shining* was shown at 1.85 in American cinemas and 1.66 in Europe, then sold on DVD at 1.33. Which one did Kubrick prefer? A storyboard note, widely reproduced, asks to compose for 1.85 and protect the 1.33 area ([Alternate Ending](https://www.alternateending.com/blog/kubrick-and-his-ratios/amp)). ❓ We have not seen the original document, and the debate is still open.

## Aspect ratio as an artistic choice

- *The Lighthouse* uses 1.19, the shape of the first sound films, to look old and closed in ([American Cinematographer](https://theasc.com/article/stormy-isle-the-lighthouse/)).
- *Mommy* is square, 1:1, and opens to 1.85 twice. In 2016 Netflix UK showed it in the wrong shape; the director protested, and his distributor said it would be corrected ([CBC](https://amp.cbc.ca/news/entertainment/xavier-dolan-mommy-netflix-1.3388973)).
- *Zack Snyder's Justice League* is 1.33 because it was composed for tall IMAX screens ([Den of Geek](https://www.denofgeek.com/movies/zack-snyder-justice-league-4-3-aspect-ratio/)).
- 🎬 Wes Anderson changes shape within a film ([video 28:28](https://youtu.be/JYg0rBfAz6U?t=1708)).

In all these films the bars are part of the design. Zooming would remove the very thing the director chose.
