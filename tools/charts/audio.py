"""Speaker placement, connection and loudness charts for the audio page.

  plan view     ITU-R BS.775-4 (front 60 degree arc, 5.1 surrounds 100 to 120 degrees);
                Dolby Atmos Home Theater Installation Guidelines, 2018 (7.1.4 ranges)
  height        same Dolby guidelines: 45 degrees, 30 to 55 allowed; the bounce is plain geometry
  connections   Dolby (AC-3, TrueHD), Netflix (Atmos in DD+), EBU Tech 3324 (DTS); PCM is calculated
  loudness      EBU R 128 s4, figure 1, case a; Netflix dialogue level -27 LUFS
"""
import math
from html import escape

from .kit import T, chart, num, path, text

EAR = 1.2        # m, seated ear height in the Dolby guidelines
CEILING = 2.5    # m, a common ceiling, inside Dolby's 2.3 to 3.66 m
DISTANCE = 3.0   # m, from the sofa to the front speakers

FRONT = (22, 30)
SURROUND_51 = (100, 120)
SIDE_71 = (90, 110)
REAR_71 = (135, 150)
HEIGHT = (30, 45, 55)

FILM_OVERALL, FILM_DIALOGUE = -17, -29   # LUFS, EBU's example of a film mix
BROADCAST, NETFLIX = -23, -27            # LUFS


def pcm_mbps(channels, bits, rate):
    """Data rate of uncompressed sound, in Mbps."""
    return channels * bits * rate / 1e6


def bounce(ceiling=CEILING, speaker=EAR, distance=DISTANCE, ear=EAR):
    """Sound sent to the ceiling and back: angle at the ear, path length, reflection point from the listener."""
    rise = 2 * ceiling - speaker - ear
    angle = math.atan2(rise, distance)
    return math.degrees(angle), math.hypot(rise, distance), (ceiling - ear) / math.tan(angle)


def level_film(target, anchor):
    """Overall and dialogue loudness after moving the film so that `anchor` lands on `target`."""
    gain = target - anchor
    return FILM_OVERALL + gain, FILM_DIALOGUE + gain


def tip(label, mark):
    return f"<g><title>{escape(label)}</title>{mark}</g>"


def plan(cx, cy, r, name, ranges, speakers):
    px = lambda a, d=1.0: (cx + d * r * math.sin(math.radians(a)), cy - d * r * math.cos(math.radians(a)))
    b = [f'<circle class="grid" cx="{cx}" cy="{cy}" r="{r}"/>', text(cx, cy + r + 24, name, "ink", "middle"),
         f'<path class="outline" stroke-width="3" d="M{cx - 38} {cy - r - 20}h76"/>',
         text(cx + 45, cy - r - 16, "TV")]
    for lo, hi, cls in ranges:
        for side in (-1, 1):
            arc = [px(side * (lo + (hi - lo) * i / 12), 1) for i in range(13)]
            b.append(path([(cx, cy)] + arc, f"soft{cls}", close=True))
    for label, angle, d, cls, info in speakers:
        for side, name_ in ((-1, label), (1, label.replace("L", "R"))) if angle else ((1, label),):
            x, y = px(side * angle, d)
            wide = 12 if len(name_) < 2 else 14
            b.append(tip(info, f'<rect class="f{cls}" x="{x - wide:.1f}" y="{y - 10:.1f}" width="{2 * wide}" height="20" rx="4"/>'
                         + (text(x, y + 4.5, name_, f"on{cls}", "middle") if name_ else "")))
    b += [f'<circle class="ink-dot" cx="{cx}" cy="{cy}" r="7"/>', text(cx, cy + 23, T("You", "Tu"), "ink", "middle")]
    return b


def angles_chart():
    r, cy = 92, 178
    mid = lambda pair: sum(pair) / 2
    front = [("C", 0, 1, 1, T("Center, 0°: almost all the dialogue", "Centrale, 0°: quasi tutti i dialoghi")),
             ("L", 30, 1, 1, T("Front left and right, 22–30° from the center", "Frontali sinistro e destro, 22–30° dal centro"))]
    b = plan(120, cy, r, "5.1", [(*FRONT, 1), (*SURROUND_51, 2)], front + [
        ("Ls", mid(SURROUND_51), 1, 2, T("Surrounds, 100–120°", "Surround, 100–120°"))])
    # Heights: in line with L and R, 45 degrees up, so as far in front and behind as the ceiling is above the ears
    side, along = math.sin(math.radians(30)), (CEILING - EAR) / DISTANCE
    a = math.degrees(math.atan2(side, along))
    d = math.hypot(side, along)
    up = T("Height speakers on the ceiling, in line with L and R", "Diffusori sul soffitto, in linea con L e R")
    b += plan(360, cy, r, "7.1.4", [(*FRONT, 1), (*SIDE_71, 2), (*REAR_71, 2)], front + [
        ("Ls", mid(SIDE_71), 1, 2, T("Side surrounds, 90–110°", "Surround laterali, 90–110°")),
        ("Lb", mid(REAR_71), 1, 2, T("Rear surrounds, 135–150°", "Surround posteriori, 135–150°")),
        ("", a, d, 3, up), ("", 180 - a, d, 3, up)])
    rows = (("f1", T("L, C, R: left, center, right. C at 0°, L and R at 22–30°", "L, C, R: sinistro, centrale, destro. C a 0°, L e R a 22–30°")),
            ("f2", T("Ls, Rs: surrounds, at 100–120° in 5.1 and 90–110° in 7.1.4", "Ls, Rs: surround, a 100–120° nel 5.1 e 90–110° nel 7.1.4")),
            ("f2", T("Lb, Rb: back surrounds, at 135–150°", "Lb, Rb: surround posteriori, a 135–150°")),
            ("f3", T("On the ceiling: height speakers, in line with L and R", "Sul soffitto: diffusori d'altezza, in linea con L e R")))
    for i, (cls, label) in enumerate(rows):
        y = 328 + i * 22
        b += [f'<rect class="{cls}" x="18" y="{y - 11}" width="14" height="14" rx="3"/>', text(40, y, label)]
    b.append(text(18, 328 + 4 * 22, T("The “.1” is the subwoofer, not drawn here.", "Il “.1” è il subwoofer, qui non disegnato.")))
    return chart(T("Front speakers by the TV, surrounds beside and behind you", "Frontali accanto alla TV, surround ai lati e dietro di te"),
                 T("Seen from above. Tinted: the allowed angles, seen from your seat",
                   "Vista dall'alto. Zone colorate: angoli ammessi, visti dal tuo posto"), 432, b)


def height_chart():
    scale, left = 62, 18
    width, listener = 5.0, 3.3
    px = lambda x, y, top: (left + x * scale, top + (CEILING - y) * scale)
    b = []

    def room(top, name):
        x0, y0 = px(0, CEILING, top)
        b.append(f'<rect class="outline" x="{x0:.1f}" y="{y0:.1f}" width="{width * scale:.1f}" height="{CEILING * scale:.1f}"/>')
        b.append(text(left, top - 9, name, "ink"))

    def person(top):
        x, y = px(listener, EAR, top)
        b.append(f'<circle class="ink-dot" cx="{x:.1f}" cy="{y:.1f}" r="8"/>'
                 f'<path class="outline" d="M{x:.1f} {y + 9:.1f}V{y + 38:.1f}h-22V{y + 74:.1f}"/>')

    rise = CEILING - EAR
    top = 92
    room(top, T("Speakers in the ceiling", "Diffusori nel soffitto"))
    ear = px(listener, EAR, top)
    for side in (-1, 1):
        wedge = [px(listener + side * rise / math.tan(math.radians(HEIGHT[2] - (HEIGHT[2] - HEIGHT[0]) * i / 10)), CEILING, top) for i in range(11)]
        limit = left + width * scale
        wedge = [(min(x, limit), y if x <= limit else ear[1] + (y - ear[1]) * (limit - ear[0]) / (x - ear[0])) for x, y in wedge]
        b.append(path([ear] + wedge, "soft3", close=True))
        x, y = px(listener + side * rise / math.tan(math.radians(HEIGHT[1])), CEILING, top)
        b.append(path([(x, y + 4), ear], "line s3"))
        b.append(tip(T("Ceiling speaker, 45° above the ears", "Diffusore a soffitto, 45° sopra le orecchie"),
                     f'<rect class="f3" x="{x - 13:.1f}" y="{y - 2:.1f}" width="26" height="11" rx="3"/>'))
    person(top)
    notes = 344
    for i, line in enumerate((T("45° is ideal", "45° è l'ideale"), T("30–55° is fine", "30–55° va bene"),
                              T("Direct sound", "Suono diretto"))):
        b.append(text(notes, top + 24 + i * 20, line, "ink" if not i else ""))

    top = 300
    angle, length, back = bounce()
    room(top, T("Upfiring speakers or soundbar", "Diffusori o soundbar rivolti in alto"))
    ear, spk = px(listener, EAR, top), px(listener - DISTANCE, EAR, top)
    hit = px(listener - back, CEILING, top)
    b.append(path([spk, ear], "line s2 dash"))
    b.append(path([spk, hit, ear], "line s3"))
    b.append(tip(T(f"Reflection: {length:.1f} m of travel, arriving from {angle:.0f}° above",
                   f"Riflessione: {num(length, '.1f')} m di percorso, arriva da {angle:.0f}° sopra"),
                 f'<circle class="dot f3" cx="{hit[0]:.1f}" cy="{hit[1]:.1f}" r="5"/>'))
    b.append(tip(T("Speaker with a driver aimed at the ceiling", "Diffusore con un altoparlante rivolto al soffitto"),
                 f'<rect class="f3" x="{spk[0] - 10:.1f}" y="{spk[1] - 5:.1f}" width="20" height="20" rx="3"/>'
                 f'<path class="outline" d="M{spk[0]:.1f} {spk[1] + 15:.1f}V{top + CEILING * scale:.1f}"/>'))
    person(top)
    b.append(text((spk[0] + ear[0]) / 2, ear[1] + 19, T("some sound arrives directly", "una parte arriva diretta"), anchor="middle"))
    for i, line in enumerate((T(f"Arrives from {angle:.0f}°", f"Arriva da {angle:.0f}°"),
                              T(f"Path {length:.1f} m, not {DISTANCE:.0f}", f"Percorso {num(length, '.1f')} m, non {DISTANCE:.0f}"),
                              T("Needs a flat,", "Serve un soffitto"), T("hard ceiling", "piatto e rigido"))):
        b.append(text(notes, top + 24 + i * 20, line, "ink" if not i else ""))
    return chart(T("Upfiring speakers use the ceiling as a mirror", "I diffusori rivolti in alto usano il soffitto come specchio"),
                 T("Side view to scale: ceiling 2.5 m, ears 1.2 m, sofa at 3 m",
                   "Vista di lato, in scala: soffitto 2,5 m, orecchie 1,2 m, divano a 3 m"), 474, b)


def connections():
    """(group, name, Mbps): the most each format needs."""
    return (
        (1, ("Dolby Digital 5.1", "Dolby Digital 5.1"), 0.640),
        (1, ("DTS 5.1", "DTS 5.1"), 1.5),
        (1, ("Stereo PCM, 48 kHz 16 bit", "PCM stereo, 48 kHz 16 bit"), pcm_mbps(2, 16, 48000)),
        (2, ("Atmos in streaming (Dolby Digital Plus)", "Atmos in streaming (Dolby Digital Plus)"), 0.768),
        (3, ("7.1 PCM, 48 kHz 24 bit", "PCM 7.1, 48 kHz 24 bit"), pcm_mbps(8, 24, 48000)),
        (3, ("Dolby TrueHD, with or without Atmos", "Dolby TrueHD, con o senza Atmos"), 18),
        (3, ("7.1 PCM, 192 kHz 24 bit", "PCM 7.1, 192 kHz 24 bit"), pcm_mbps(8, 24, 192000)),
    )


def connections_chart():
    left, w, top = 18, 350, 80
    groups = {1: T("Optical cable, ARC and eARC", "Cavo ottico, ARC ed eARC"), 2: T("ARC and eARC, not optical", "ARC ed eARC, non il cavo ottico"),
              3: T("Only eARC, or HDMI straight to the receiver", "Solo eARC, o HDMI diretto al sintoamplificatore")}
    b, y, last = [], top, 0
    for group, name, rate in connections():
        if group != last:
            y += 12 if last else 0
            b.append(text(left, y, groups[group], "ink"))
            y, last = y + 21, group
        label = f"{num(rate, '.2f' if rate < 1 else '.1f' if rate != 18 else 'g')} Mbps"
        width = max(rate / 36.864 * w, 2)
        b.append(tip(f"{T(*name)}: {label}", text(left, y, T(*name))
                     + f'<rect class="f{group}" x="{left}" y="{y + 6}" width="{width:.1f}" height="11" rx="3"/>'
                     + text(left + width + 8, y + 16, label)))
        y += 38
    return chart(T("Lossless surround needs eARC or a direct HDMI link", "Surround senza perdita: serve eARC o HDMI diretto"),
                 T("Highest data rate in use for each format, to scale", "Bitrate massimo in uso per ogni formato, in scala"), round(y - 6), b)


def loudness_rows():
    return ((("Talk show at the broadcast level", "Talk show al livello delle TV"), BROADCAST, BROADCAST),
            (("Film leveled on its overall loudness", "Film regolato sul volume complessivo"), *level_film(BROADCAST, FILM_OVERALL)),
            (("Film leveled on its dialogue, as Netflix asks", "Film regolato sui dialoghi, come chiede Netflix"), *level_film(NETFLIX, FILM_DIALOGUE)))


def loudness_chart():
    left, w, lo, hi, top = 36, 408, -40, -8, 80
    px = lambda v: left + (v - lo) / (hi - lo) * w
    axis = top + 3 * 58 - 6
    quieter = level_film(NETFLIX, FILM_DIALOGUE)[1] - level_film(BROADCAST, FILM_OVERALL)[1]
    voices, whole = (lambda v: T(f"voices −{-v}", f"voci −{-v}")), (lambda v: T(f"whole film −{-v}", f"tutto il film −{-v}"))
    b = []
    for i, (name, overall, dialogue) in enumerate(loudness_rows()):
        y = top + i * 58
        b.append(text(18, y, T(*name), "ink"))
        y += 24
        if overall != dialogue:
            b.append(path([(px(dialogue), y), (px(overall), y)], "outline"))
            b.append(tip(T(f"Whole film {overall} LUFS", f"Tutto il film {overall} LUFS").replace("-", "−"),
                         f'<circle class="dot f2" cx="{px(overall):.1f}" cy="{y}" r="7"/>'))
            b.append(text(px(overall) + 13, y + 4.5, whole(overall)))
            b.append(text(px(dialogue) - 13, y + 4.5, voices(dialogue), "ink", "end"))
        else:
            b.append(text(px(dialogue) + 13, y + 4.5, voices(dialogue), "ink"))
        b.append(tip(T(f"Voices {dialogue} LUFS", f"Voci {dialogue} LUFS").replace("-", "−"),
                     f'<circle class="dot f1" cx="{px(dialogue):.1f}" cy="{y}" r="7"/>'))
    # Every point carries its value, so the scale is a plain ruler at the bottom
    b.append(path([(px(lo), axis), (px(hi), axis)], "outline"))
    for v in range(lo, hi + 1, 10):
        b += [path([(px(v), axis), (px(v), axis + 5)], "outline"), text(px(v), axis + 20, f"−{-v}", anchor="middle")]
    b.append(text(px(hi), axis + 38, T("LUFS, louder to the right", "LUFS, più forte verso destra"), anchor="end"))
    return chart(T(f"How a film is leveled can make its voices {quieter} dB quieter",
                   f"A seconda della regolazione, le voci calano di {quieter} dB"),
                 T("Calculated from the EBU's example of a very dynamic film", "Calcolato dall'esempio EBU di un film molto dinamico"),
                 axis + 54, b)


CHARTS = {"speaker-angles": angles_chart, "height-speakers": height_chart,
          "audio-connections": connections_chart, "audio-loudness": loudness_chart}
