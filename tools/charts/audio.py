"""Connection and loudness charts for the audio page. The speaker layouts are in speakers.py.

  connections   Dolby (AC-3, TrueHD), Netflix (Atmos in DD+), EBU Tech 3324 (DTS); PCM is calculated
  loudness      EBU R 128 s4, figure 1, case a; Netflix dialogue level -27 LUFS
"""
from .kit import T, chart, num, path, text, tip

FILM_OVERALL, FILM_DIALOGUE = -17, -29   # LUFS, EBU's example of a film mix
BROADCAST, NETFLIX = -23, -27            # LUFS


def pcm_mbps(channels, bits, rate):
    """Data rate of uncompressed sound, in Mbps."""
    return channels * bits * rate / 1e6


def level_film(target, anchor):
    """Overall and dialogue loudness after moving the film so that `anchor` lands on `target`."""
    gain = target - anchor
    return FILM_OVERALL + gain, FILM_DIALOGUE + gain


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


CHARTS = {"audio-connections": connections_chart, "audio-loudness": loudness_chart}
