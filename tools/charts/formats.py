"""Charts about video and audio formats: when they arrived, how much they save, where sound is decoded."""
from html import escape

from .kit import T, chart, path, text

# Data for the same quality in 4K, H.264 = 1. HEVC: formal viewing tests (Tan and others, 59 % less than AVC).
# AV1 and VVC: 18 % and 42 % less than HEVC, by PSNR (ITU Journal, vol. 3 no. 1, 2020). Two different methods, joined.
HEVC = 1 - .59
SAVINGS = (("H.264", 1.0), ("HEVC (H.265)", HEVC), ("AV1", HEVC * (1 - .18)), ("VVC (H.266)", HEVC * (1 - .42)))

FIRST, LAST = 1990, 2028
LANES = (  # first edition of the standard, or first public use
    (1, ("Video codecs", "Codec video"), ((1995, "MPEG-2"), (2003, "H.264"), (2013, "HEVC, VP9"), (2018, "AV1"), (2020, "VVC"), (2026, "AV2"))),
    (2, ("HDR formats", "Formati HDR"), ((2014, "Dolby Vision"), (2015, "HDR10, HLG"), (2017, "HDR10+"), (2026, "Dolby Vision 2"))),
    (3, ("Sound formats", "Formati audio"), ((1992, "Dolby Digital"), (1993, "DTS"), (2004, "Dolby Digital Plus"), (2006, "TrueHD, DTS-HD"),
                                          (2012, "Atmos"), (2014, "AC-4"), (2015, "DTS:X"))),
)


def savings_chart():
    left, w, top = 18, 380, 80
    b = []
    for i, (name, data) in enumerate(SAVINGS):
        y = top + i * 44
        value = f"{100 * data:.0f}"
        b.append(f'<g><title>{escape(name)}: {value}</title>' + text(left, y, name, "ink")
                 + f'<rect class="f{1 if i < 2 else 2}" x="{left}" y="{y + 7}" width="{data * w:.1f}" height="14" rx="3"/>'
                 + text(left + data * w + 8, y + 19, value, "ink") + "</g>")
    y = top + len(SAVINGS) * 44 + 4
    b += [f'<rect class="f1" x="{left}" y="{y - 9}" width="11" height="11" rx="2"/>',
          text(left + 17, y, T("judged by viewers", "giudicato da spettatori")),
          f'<rect class="f2" x="{left + 190}" y="{y - 9}" width="11" height="11" rx="2"/>',
          text(left + 207, y, T("measured by software", "misurato da un programma"))]
    return chart(T("Each generation needs less data", "Ogni generazione ha bisogno di meno dati"),
                 T("Data for the same quality in 4K, H.264 = 100. Approximate", "Dati a pari qualità in 4K, H.264 = 100. Approssimativo"), y + 18, b)


def timeline_chart():
    left, w, top, row = 24, 432, 78, 21
    px = lambda year: left + (year - FIRST) / (LAST - FIRST) * w
    b, y = [], top
    for lane, name, items in LANES:
        b.append(text(18, y, T(*name), "ink"))
        for year, label in items:
            y += row
            late = year > 2010
            b.append(f'<g><title>{escape(label)}: {year}</title>' + path([(left, y), (left + w, y)], "grid")
                     + f'<circle class="dot f{lane}" cx="{px(year):.1f}" cy="{y}" r="5.5"/>'
                     + text(px(year) + (-10 if late else 10), y + 4.5, f"{label}, {year}", "clear", "end" if late else "start") + "</g>")
        y += 32
    axis = y - 16
    b.append(path([(left, axis), (left + w, axis)], "outline"))
    for year in range(1990, 2026, 5):
        b += [path([(px(year), axis), (px(year), axis + 5)], "outline"), text(px(year), axis + 20, str(year), anchor="middle")]
    return chart(T("When each format arrived", "Quando è arrivato ogni formato"),
                 T("First edition of the standard, or first public use", "Prima edizione dello standard o primo uso pubblico"), axis + 34, b)


def box(x, y, w, h, lines, cls="panel"):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'
    for i, line in enumerate(lines):
        out += text(x + w / 2, y + h / 2 + 4.5 + (i - (len(lines) - 1) / 2) * 17, line, "ink" if not i else "", "middle")
    return out


def arrow(x1, x2, y, cls):
    return path([(x1, y), (x2, y)], f"line s{cls}") + f'<path class="f{cls}" d="M{x2 + 7} {y}l-9 -5v10z"/>'


def paths_chart():
    b = []
    film, player, bar = T("Film", "Film"), T("TV or box", "TV o box"), T("Soundbar", "Soundbar")
    rows = ((1, T("1. Decoding in the player", "1. Decodifica nel lettore"), T("decodes", "decodifica"), "PCM", T("shows PCM", "mostra PCM")),
            (3, T("2. Passthrough", "2. Passthrough"), T("passes it on", "inoltra"), T("original", "originale"), T("decodes, shows Atmos", "decodifica, mostra Atmos")))
    for i, (cls, title, job, cable, result) in enumerate(rows):
        y = 78 + i * 118
        b += [text(18, y, title, "ink"), box(18, y + 14, 78, 62, [film, "Atmos"]), arrow(100, 134, y + 45, 3),
              box(146, y + 14, 92, 62, [player, job]), arrow(242, 294, y + 45, cls),
              text(271, y + 34, cable, anchor="middle"), box(306, y + 14, 166, 62, [bar, result])]
    return chart(T("The sound is decoded once: where?", "L'audio si decodifica una volta: dove?"),
                 T("The display of the soundbar tells you which path is in use", "Il display della soundbar dice quale strada è in uso"), 290, b)


CHARTS = {"codec-savings": savings_chart, "formats-timeline": timeline_chart, "sound-paths": paths_chart}
