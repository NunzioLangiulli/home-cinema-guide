"""Color, gamma, HDR and motion charts, computed from the published formulas.

  PQ            ITU-R BT.2100, table 4
  roll-off      ITU-R BT.2408, annex 5 (EETF)
  gamuts        primaries from ITU-R BT.709 and BT.2020, Display P3 from W3C CSS Color 4
  spectrum      cie_1931_locus.csv, 380 to 780 nm from the CIE 1931 chromaticity coordinates
                dataset (CIE, 2019, CC BY-SA 4.0), https://doi.org/10.25039/CIE.DS.mifmy4x4
"""
import csv
import math
from pathlib import Path

from .kit import T, chart, dot, legend, num, path, text

M1, M2 = 2610 / 16384, 2523 / 4096 * 128
C1, C2, C3 = 3424 / 4096, 2413 / 4096 * 32, 2392 / 4096 * 32

GAMUTS = {
    "Rec.709": [(0.640, 0.330), (0.300, 0.600), (0.150, 0.060)],
    "P3": [(0.680, 0.320), (0.265, 0.690), (0.150, 0.060)],
    "Rec.2020": [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)],
}
D65 = (0.3127, 0.3290)


def pq_signal(nits):
    """Light in nits -> PQ signal, 0 to 1."""
    y = (nits / 10000) ** M1
    return ((C1 + C2 * y) / (1 + C3 * y)) ** M2


def pq_nits(signal):
    """PQ signal, 0 to 1 -> light in nits."""
    v = signal ** (1 / M2)
    return 10000 * (max(v - C1, 0) / (C2 - C3 * v)) ** (1 / M1)


def roll_off(nits, film_peak, tv_peak):
    """BT.2408 annex 5 roll-off, with both black levels at 0."""
    top = pq_signal(film_peak)
    e = min(pq_signal(nits) / top, 1)
    limit = pq_signal(tv_peak) / top
    knee = 1.5 * limit - 0.5
    if e >= knee:
        t = (e - knee) / (1 - knee)
        e = ((2 * t**3 - 3 * t**2 + 1) * knee + (t**3 - 2 * t**2 + t) * (1 - knee)
             + (-2 * t**3 + 3 * t**2) * limit)
    return pq_nits(e * top)


def gamma_nits(signal, gamma, peak=100):
    return peak * signal**gamma


def area(points):
    pairs = zip(points, points[1:] + points[:1])
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in pairs)) / 2


def locus():
    with open(Path(__file__).with_name("cie_1931_locus.csv"), encoding="utf-8") as f:
        return [(int(r["nm"]), float(r["x"]), float(r["y"])) for r in csv.DictReader(f)]


def gamut_share(name):
    """Share of the CIE 1931 xy diagram covered by a gamut, in percent."""
    return 100 * area(GAMUTS[name]) / area([(x, y) for _, x, y in locus()])


def gamut_chart():
    left, top, size, scale = 52, 66, 380, 380 / 0.9
    px = lambda x, y: (left + x * scale, top + size - y * scale)
    b = []
    for i in range(0, 10, 2):
        v = i / 10
        x, y = px(v, v)
        b += [path([(x, top), (x, top + size)], "grid"), path([(left, y), (left + size, y)], "grid"),
              text(x, top + size + 17, num(v, ".1f"), anchor="middle"), text(left - 8, y + 4, num(v, ".1f"), anchor="end")]
    spectrum = locus()
    b.append(path([px(x, y) for _, x, y in spectrum], "outline", close=True))
    for nm, dx, dy, name in ((450, 44, 3, T("blue", "blu")), (500, 8, 4, ""), (520, 4, -8, T("green", "verde")),
                             (560, 9, 0, ""), (600, 9, 0, ""), (700, 9, 5, T("red", "rosso"))):
        x, y = px(*next((x, y) for w, x, y in spectrum if w == nm))
        b.append(text(x + dx, y + dy, f"{nm} nm" + (f", {name}" if name else ""), "clear"))
    for name, cls in (("Rec.2020", "s3"), ("P3", "s2"), ("Rec.709", "s1")):
        b.append(path([px(*p) for p in GAMUTS[name]], f"line {cls}", close=True))
    x, y = px(*D65)
    b += [dot(x, y, "ink-dot", T("D65, the white of all three: x 0.3127, y 0.3290", "D65, il bianco di tutti e tre: x 0,3127, y 0,3290")), text(x + 10, y + 4, T("D65 white", "Bianco D65"), "ink")]
    b.append(legend(left + 236, top + 16, [
        ("s1", f"Rec.709: {gamut_share('Rec.709'):.0f} %"), ("s2", f"P3: {gamut_share('P3'):.0f} %"),
        ("s3", f"Rec.2020: {gamut_share('Rec.2020'):.0f} %")]))
    b += [text(left + size, top + size + 17, "x", "ink", "end"), text(left - 8, top + 8, "y", "ink", "end")]
    return chart(T("No gamut covers all the colors we can see", "Nessun gamut copre tutti i colori che vediamo"),
                 T("Share of the CIE 1931 diagram. The outline is pure, single-color light",
                   "Quota del diagramma CIE 1931. Il contorno è la luce pura, di un solo colore"), 476, b)


def gamma_chart():
    left, top, w, h, xmax, ymax = 44, 86, 340, 220, 30, 8
    px = lambda s, n: (left + s / xmax * w, top + h - n / ymax * h)
    b = []
    for n in range(0, ymax + 1, 2):
        x, y = px(0, n)
        b += [path([(left, y), (left + w, y)], "grid"), text(left - 8, y + 4, str(n), anchor="end")]
    for s in (0, 10, 20, 30):
        b.append(text(px(s, 0)[0], top + h + 18, f"{s} %", anchor="middle"))
    for gamma, cls in ((2.2, "2"), (2.4, "1")):
        b.append(path([px(s / 2, gamma_nits(s / 200, gamma)) for s in range(0, 61)], f"line s{cls}"))
        for s in (10, 20, 30):
            n = gamma_nits(s / 100, gamma)
            b.append(dot(*px(s, n), f"f{cls}", T(f"Gamma {gamma}, {s} % signal: {n:.2f} nits",
                                                       f"Gamma {num(gamma)}, segnale {s} %: {num(n, '.2f')} nit")))
        x, y = px(20, gamma_nits(0.2, gamma))
        value = num(gamma_nits(0.2, gamma), ".1f")
        b.append(text(x - 10, y - 5, value, "ink clear", "end") if gamma == 2.2 else text(x + 9, y + 14, value, "ink clear"))
        x, y = px(30, gamma_nits(0.3, gamma))
        b.append(text(x + 11, y + 4, f"Gamma {num(gamma)}", "ink"))
    b += [text(18, top - 16, T("nits", "nit")),
          text(left + w, top + h + 36, T("Signal (100 % is white)", "Segnale (100 % è il bianco)"), anchor="end")]
    return chart(T("Gamma 2.2 shows dark tones brighter than 2.4", "Gamma 2,2 mostra i toni scuri più chiari di 2,4"),
                 T("Darkest 30 % of the signal, on a screen set to 100 nits",
                   "Il 30 % più scuro del segnale, su uno schermo regolato a 100 nit"), 354, b)


def pq_chart():
    left, top, w, h = 62, 86, 388, 240
    px = lambda s, n: (left + s * w, top + h - (math.log10(n) + 1) / 5 * h)
    b = []
    for e in range(-1, 5):
        n = 10**e
        y = px(0, n)[1]
        b += [path([(left, y), (left + w, y)], "grid"), text(left - 8, y + 4, num(n, ",g"), anchor="end")]
    for s in (0, 25, 50, 75, 100):
        b.append(text(px(s / 100, 1)[0], top + h + 18, f"{s} %", anchor="middle"))
    start = pq_signal(0.1)
    b.append(path([px(s, pq_nits(s)) for s in (start + (1 - start) * i / 120 for i in range(121))], "line s1"))
    for n, label in ((100, T("100 nits: SDR white", "100 nit: bianco SDR")),
                     (203, T("203: white paper in HDR", "203: un foglio bianco in HDR")),
                     (1000, T("1,000: common film peak", "1.000: picco comune nei film")),
                     (4000, T("4,000: brighter masters", "4.000: master più luminosi"))):
        s = pq_signal(n)
        x, y = px(s, n)
        b.append(dot(x, y, "f1", T(f"{n:,} nits = {100 * s:.0f} % of the signal",
                                      f"{num(n, ',')} nit = {100 * s:.0f} % del segnale")))
        b.append(text(x + 11, y + 15, label, "ink") if n == 100 else text(x - 11, y - 8, label, "ink", "end"))
    b += [text(18, top - 16, T("nits, each line is 10 times the one below", "nit, ogni riga vale 10 volte quella sotto")),
          text(left + w, top + h + 36, T("PQ signal", "Segnale PQ"), anchor="end")]
    return chart(T("Half of the HDR signal is for the first 100 nits", "Metà del segnale HDR serve ai primi 100 nit"),
                 T("PQ curve: each signal value is a fixed amount of light",
                   "Curva PQ: a ogni valore del segnale corrisponde una luce precisa"), 374, b)


def tone_chart(film=4000, tv=800):
    left, top, w, h = 58, 152, 392, 210
    lo, xhi, yhi = 10, 4000, 1000
    lx = lambda n: left + math.log(n / lo) / math.log(xhi / lo) * w
    ly = lambda n: top + h - math.log(n / lo) / math.log(yhi / lo) * h
    b = [legend(18, 68, [("s2", T("Clip: exact, then everything above is flat white",
                                    "Taglio: esatto, poi tutto il resto è bianco piatto")),
                         ("s3", T("Scale: all the detail, but the whole film is darker",
                                    "Scala: tutto il dettaglio, ma tutto il film è più scuro")),
                         ("s1", T("Roll off: exact at first, then highlights are compressed",
                                    "Curva: esatta all'inizio, poi comprime le alte luci"))])]
    for n in (10, 100, 1000):
        b += [path([(left, ly(n)), (left + w, ly(n))], "grid"), text(left - 8, ly(n) + 4, num(n, ","), anchor="end")]
    for n in (10, 100, 1000, 4000):
        b.append(text(lx(n), top + h + 18, num(n, ","), anchor="middle"))
    xs = [lo * (xhi / lo) ** (i / 160) for i in range(161)]
    ways = (("2", T("Clip", "Taglio"), lambda n: min(n, tv)), ("3", T("Scale", "Scala"), lambda n: n * tv / film),
            ("1", T("Roll off", "Curva"), lambda n: roll_off(n, film, tv)))
    for cls, name, f in ways:
        b.append(path([(lx(n), ly(f(n))) for n in xs if f(n) >= lo], f"line s{cls}"))
        for n in (100, 800):
            b.append(dot(lx(n), ly(f(n)), f"f{cls}",
                         T(f"{name}: {n:,} nits in the film become {f(n):.0f} on the TV",
                           f"{name}: {num(n, ',')} nit nel film diventano {f(n):.0f} sulla TV")))
    for n, f, dx, dy, anchor, name in ((100, ways[2][2], -11, -7, "end", T("A face: ", "Un volto: ")), (100, ways[1][2], 11, 13, "start", ""),
                                      (800, ways[0][2], -12, 0, "end", T("A lamp: ", "Una lampada: ")),
                                      (800, ways[2][2], 9, 18, "start", ""), (800, ways[1][2], 11, 13, "start", "")):
        b.append(text(lx(n) + dx, ly(f(n)) + dy, f"{name}{round(f(n), -1):.0f}", "ink clear", anchor))
    b += [text(18, top - 16, T("nits on the TV, each line is 10 times the one below", "nit sulla TV, ogni riga vale 10 volte quella sotto")),
          text(left + w, top + h + 36, T("nits in the film", "nit nel film"), anchor="end")]
    return chart(T("A roll-off keeps faces bright and highlights detailed", "La curva salva i volti e il dettaglio nelle alte luci"),
                 T(f"Calculated for a {film:,}-nit film on an {tv}-nit TV, not measured",
                   f"Calcolato per un film da {num(film, ',')} nit su una TV da {tv} nit, non misurato"), 410, b)


CADENCES = (
    (("60 Hz, frames shown 3 and 2 times: uneven", "60 Hz, fotogrammi mostrati 3 e 2 volte: irregolare"), [3, 2] * 3, 1000 / 60),
    (("120 Hz, every frame shown 5 times: even", "120 Hz, ogni fotogramma mostrato 5 volte: regolare"), [5] * 6, 1000 / 120),
    (("48 Hz, every frame shown twice: even", "48 Hz, ogni fotogramma mostrato due volte: regolare"), [2] * 6, 1000 / 48),
    (("50 Hz, film sped up to 25 fps: even, 4 % faster",
     "50 Hz, film accelerato a 25 fps: regolare, 4 % più veloce"), [2] * 6, 1000 / 50),
)


def cadence_chart():
    left, w, total = 18, 444, 250
    b = []
    for row, (name, repeats, refresh) in enumerate(CADENCES):
        y, t = 78 + row * 62, 0
        b.append(text(left, y - 6, T(*name), "ink"))
        for i, n in enumerate(repeats):
            ms = n * refresh
            x0, x1 = left + t / total * w, left + (t + ms) / total * w
            cls = "f1" if row or n != 3 else "f2"
            b.append('<g><title>' + T(f'Film frame {"ABCDEF"[i]}: on screen for {ms:.1f} ms',
                                       f'Fotogramma {"ABCDEF"[i]}: sullo schermo per {num(ms, ".1f")} ms') + '</title>'
                     f'<rect class="{cls}" x="{x0 + 1:.1f}" y="{y}" width="{x1 - x0 - 2:.1f}" height="24" rx="4"/>'
                     + text((x0 + x1) / 2, y + 16.5, f'{"ABCDEF"[i]} {ms:.0f}', "on" + cls[1], "middle") + "</g>")
            t += ms
    b.append(text(left, 78 + 4 * 62 - 14, T("Six film frames, a quarter of a second. Numbers are milliseconds.",
                                             "Sei fotogrammi, un quarto di secondo. I numeri sono millisecondi.")))
    return chart(T("At 60 Hz, a 24 fps film moves in uneven steps", "A 60 Hz un film a 24 fps si muove a passi irregolari"),
                 T("How long each film frame stays on the screen", "Quanto resta sullo schermo ogni fotogramma del film"), 330, b)


def held(rate, hz, span=200):
    """Film pictures shown by a screen that only repeats them: (start, length, picture), in milliseconds."""
    ticks = [n * rate // hz for n in range(round(span * hz / 1000))]
    return [(ticks.index(k) * 1000 / hz, ticks.count(k) * 1000 / hz, k) for k in sorted(set(ticks))]


def motion_rows():
    """The same fifth of a second of a pan, treated in nine ways: (name, [(start, length, label, kind, tip)])."""
    def plain(rate, hz):
        pieces = held(rate, hz)
        uneven = len({round(d, 3) for _, d, _ in pieces[:-1]}) > 1
        longest = max(d for _, d, _ in pieces)
        return [(t, d, "ABCDEF"[k], "f2" if uneven and d == longest else "f1", "") for t, d, k in pieces]
    sixty = 1000 / 60
    film = 1000 / 24
    return (
        (T("24 in 60 Hz: 3 and 2 times", "24 in 60 Hz: 3 e 2 volte"), plain(24, 60)),
        (T("24 in 50 Hz: 2 times, but two a second 3 times", "24 in 50 Hz: 2 volte, ma due al secondo 3 volte"), plain(24, 50)),
        (T("25 in 60 Hz: 3, 2, 3, 2, 2", "25 in 60 Hz: 3, 2, 3, 2, 2"), plain(25, 60)),
        (T("24 in 24, 48, 72 or 120 Hz: even", "24 in 24, 48, 72 o 120 Hz: regolare"), plain(24, 120)),
        (T("25 in 50 Hz: even", "25 in 50 Hz: regolare"), plain(25, 50)),
        (T("Motion smoothing: most pictures are invented", "Interpolazione: quasi tutte le immagini sono inventate"),
         [(n * sixty, sixty, "ABCDEF"[n * 2 // 5] if n % 5 == 0 else "", "f1" if n % 5 == 0 else "f3",
           "" if n % 5 == 0 else T("Invented picture", "Immagine inventata")) for n in range(12)]),
        (T("Blending: two pictures in one", "Fusione: due immagini in una"),
         [(n * sixty, sixty, "ABCDEF"[n * 2 // 5] + ("+" + "ABCDEF"[n * 2 // 5 + 1] if n % 5 else ""), "f1" if n % 5 == 0 else "f2", "") for n in range(12)]),
        (T("Black frames between pictures, here at 120 Hz", "Fotogrammi neri fra le immagini, qui a 120 Hz"),
         [(n * 1000 / 120, 1000 / 120, "", "black" if n % 2 else "f1", T("Black", "Nero") if n % 2 else "") for n in range(24)]),
        (T("A lost picture: C is missing, B stays twice as long", "Un'immagine persa: manca C, B resta il doppio"),
         [(0, film, "A", "f1", ""), (film, 2 * film, "B", "f2", ""), (3 * film, film, "D", "f1", ""), (4 * film, 200 - 4 * film, "E", "f1", "")]),
    )


def motion_chart():
    left, w, total = 18, 444, 200
    b = []
    for row, (name, pieces) in enumerate(motion_rows()):
        y = 82 + row * 50
        b.append(text(left, y - 6, name, "ink"))
        for t, d, label, kind, tip in pieces:
            d = min(d, total - t)
            x0, x1 = left + t / total * w, left + (t + d) / total * w
            gap = 0 if kind == "black" else 1
            tip = tip or T(f"Picture {label or 'on'}: {d:.1f} ms", f"Immagine {label or 'accesa'}: {num(d, '.1f')} ms")
            b.append(f'<g><title>{tip}</title><rect class="{kind}" x="{x0 + gap:.1f}" y="{y}" width="{x1 - x0 - 2 * gap:.1f}" height="20" rx="{0 if kind == "black" else 3}"/>'
                     + (text((x0 + x1) / 2, y + 14.5, label, "on" + kind[1], "middle") if label else "") + "</g>")
    y = 82 + 9 * 50 - 8
    for x, kind, label in ((left, "f1", T("Picture of the film", "Immagine del film")), (left + 150, "f2", T("Too long, or mixed", "Troppo lunga, o mista")), (left + 310, "f3", T("Invented", "Inventata"))):
        b.append(f'<rect class="{kind}" x="{x}" y="{y - 10}" width="12" height="12" rx="3"/>' + text(x + 18, y, label))
    return chart(T("Nine ways to show the same pan", "Nove modi di mostrare la stessa panoramica"),
                 T("A fifth of a second. Each letter is a picture of the film", "Un quinto di secondo. Ogni lettera è un'immagine del film"), 540, b)


CHARTS = {"gamut": gamut_chart, "gamma": gamma_chart, "pq-curve": pq_chart,
          "tone-mapping": tone_chart, "cadence": cadence_chart, "motion-methods": motion_chart}
