"""Aspect ratio charts, drawn to scale from published dimensions.

  screen shares     our arithmetic: narrower ratio divided by wider ratio, on a 16:9 TV
  35 mm cameras     SMPTE 59-1998, styles A (non-anamorphic) and B (anamorphic)
  VistaVision       FIAF Film Atlas, entry 163 (camera negative)
  65 mm, 5 perf.    ANSI/SMPTE 215-1995
  IMAX 15/70        SMPTE 417M-2005
  35 mm projection  SMPTE 195-2000, style B (20.96 x 17.53 mm)
"""
from .kit import T, chart, num, text

TV = 16 / 9
SHAPES = (1.33, 1.85, 2.00, 2.20, 2.39, 2.76)

# Camera frames, width and height in millimeters
FRAMES = {"academy": (22.0, 16.0), "scope": (22.0, 18.59), "vistavision": (37.38, 25.32),
          "65": (52.48, 23.01), "imax": (70.41, 51.61)}
SCOPE_PRINT = (20.96, 17.53)  # the part of a 35 mm anamorphic print that is projected
SQUEEZE = 2


def share_used(ratio, screen=TV):
    """Share of the screen that the picture fills, 0 to 1."""
    return min(ratio, screen) / max(ratio, screen)


def lost_by_zoom(ratio, screen=TV):
    """Share of the picture cut away when it is enlarged until it fills the screen."""
    return 1 - share_used(ratio, screen)


def area_vs_academy(name):
    (w, h), (aw, ah) = FRAMES[name], FRAMES["academy"]
    return w * h / (aw * ah)


def extra_picture(ratio, base=2.39):
    """How much more picture a taller frame shows at the same width, 0 to 1."""
    return base / ratio - 1


def box(x, y, w, h, cls, more=""):
    return f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"{more}/>'


def tip(content, *parts):
    return f"<g><title>{content}</title>" + "".join(parts) + "</g>"


def tv_chart():
    w, gap, h = 140, 12, 140 / TV
    names = {1.33: T("old TV, silent films", "vecchia TV, film muti"), 1.85: T("“flat” films", "film “flat”"),
             2.00: T("many series", "molte serie"), 2.20: T("70 mm films", "film in 70 mm"),
             2.39: T("“scope” films", "film “scope”"), 2.76: "Ultra Panavision 70"}
    b = []
    for i, r in enumerate(SHAPES):
        x, y = 18 + i % 3 * (w + gap), 66 + i // 3 * (h + 56)
        pw, ph = (w * share_used(r), h) if r < TV else (w, h * share_used(r))
        used = f"{100 * share_used(r):.0f} %"
        b.append(tip(T(f"{r:.2f}:1 fills {used} of the screen", f"{num(r, '.2f')}:1 riempie il {used} dello schermo"),
                     box(x, y, w, h, "black"), box(x + (w - pw) / 2, y + (h - ph) / 2, pw, ph, "f1"),
                     box(x, y, w, h, "outline"), text(x + w / 2, y + h / 2 + 4.5, used, "on1", "middle")))
        b += [text(x, y + h + 18, f"{num(r, '.2f')}:1", "ink"), text(x, y + h + 34, names[r])]
    return chart(T("Most film shapes leave part of a 16:9 TV black", "Quasi tutti i formati lasciano bande nere su una TV 16:9"),
                 T("Blue: the picture and its share of the screen. Black: bars. To scale",
                   "Blu: l'immagine e la sua quota di schermo. Nero: bande. In scala"), 334, b)


def film_chart():
    k = 4  # pixels per millimeter
    size = {n: (w * k, h * k) for n, (w, h) in FRAMES.items()}

    def frame(name, x, y):
        w, h = size[name]
        mm = " × ".join(num(v, ".1f") for v in FRAMES[name]) + " mm"
        times = "× " + num(area_vs_academy(name), ".0f" if name in ("academy", "imax") else ".1f")
        return mm, tip(T(f"{mm}: {times} the area of an Academy frame", f"{mm}: {times} l'area di un fotogramma Academy"),
                       box(x, y, w, h, "f1", ' rx="3"'), text(x + w / 2, y + h / 2 + 4.5, times, "on1", "middle"))

    b, base = [], 66 + size["vistavision"][1]
    for name, x, label in (("academy", 18, "35 mm Academy"), ("scope", 144, "35 mm scope"), ("vistavision", 270, "VistaVision (35 mm)")):
        mm, drawing = frame(name, x, base - size[name][1])
        b += [drawing, text(x, base + 18, label, "ink"), text(x, base + 34, mm)]
    y = base + 58
    mm, drawing = frame("65", 18, y)
    x = 18 + size["65"][0] + 14
    b += [drawing, text(x, y + 30, T("65 mm, 5 perforations", "65 mm, 5 perforazioni"), "ink"), text(x, y + 47, mm),
          text(x, y + 64, "Todd-AO, Ultra Panavision 70")]
    y += size["65"][1] + 24
    mm, drawing = frame("imax", 18, y)
    x = 18 + size["imax"][0] + 14
    b += [drawing, text(x, y + 80, "IMAX 15/70", "ink"), text(x, y + 97, mm),
          text(x, y + 114, T("65 mm film,", "pellicola 65 mm,")), text(x, y + 131, T("running sideways", "in orizzontale"))]
    return chart(T("An IMAX frame has ten times the area of 35 mm", "Un fotogramma IMAX è dieci volte il 35 mm"),
                 T("Negative in the camera, to scale. Numbers: area vs 35 mm Academy",
                   "Negativo nella cinepresa, in scala. Numeri: area rispetto all'Academy"), round(y + size["imax"][1] + 20), b)


def scene(x, y, w, h):
    """Two people and a moon, in a frame of any shape. All sizes follow the frame, so squeezing it squeezes them."""
    round_ = 1 / 2.39  # a circle in the 2.39 film
    def oval(cx, cy, r, cls):
        return f'<ellipse class="{cls}" cx="{x + cx * w:.1f}" cy="{y + cy * h:.1f}" rx="{r * round_ * w:.1f}" ry="{r * h:.1f}"/>'
    out = [box(x, y, w, h, "panel"), oval(0.5, 0.42, 0.27, "f2")]
    for cx in (0.065, 0.935):
        out += [oval(cx, 0.45, 0.10, "ink-dot"),
                box(x + (cx - 0.045) * w, y + 0.58 * h, 0.09 * w, 0.42 * h, "ink-dot")]
    return "".join(out)


def zoom_chart():
    w, h, left = 200, 200 / TV, 54
    film_h = w / 2.39
    grow = h / film_h
    lost, used = 100 * lost_by_zoom(2.39), 100 * share_used(2.39)
    wide = w * grow
    rows = (
        (scene(left, 0, w, film_h), film_h, (T("Original size", "Formato originale"), T("The whole film.", "Tutto il film."),
         T(f"{100 - used:.0f} % of the screen", f"Il {100 - used:.0f} % dello schermo"), T("stays black", "resta nero"))),
        (scene(left - (wide - w) / 2, 0, wide, h), h, (T("Zoom", "Zoom"), T(f"{lost:.0f} % of the film is", f"Il {lost:.0f} % del film"),
         T("cut off: the two", "è tagliato: le due"), T("people are gone", "persone spariscono"))),
        (scene(left, 0, w, h), h, (T("Stretch", "Allungato"), T("Everything is", "Tutto diventa"),
         T(f"{100 * (grow - 1):.0f} % too tall: the", f"più alto del {100 * (grow - 1):.0f} %: la"), T("moon is an egg", "luna è un uovo"))),
    )
    b = []
    for i, (drawing, dh, lines) in enumerate(rows):
        y = 66 + i * (h + 22)
        at = lambda s: f'<g transform="translate(0 {y + (h - dh) / 2:.1f})">{s}</g>'
        if i == 1:  # the part outside the TV is drawn pale
            b += [f'<g class="aspect-lost">{at(drawing)}</g>',
                  f'<clipPath id="aspect-zoom-tv"><rect x="{left}" y="{y:.1f}" width="{w}" height="{h:.1f}"/></clipPath>',
                  f'<g clip-path="url(#aspect-zoom-tv)">{at(drawing)}</g>']
        else:
            b += [box(left, y, w, h, "black"), at(drawing)]
        b.append(box(left, y, w, h, "outline"))
        b += [text(308, y + 36 + 17 * n, s, "" if n else "ink") for n, s in enumerate(lines)]
    return chart(T("Filling the screen damages a 2.39 film", "Riempire lo schermo rovina un film in 2,39"),
                 T("The same picture on a 16:9 TV, three ways. Calculated, to scale",
                   "La stessa immagine su una TV 16:9, in tre modi. In scala"), round(66 + 3 * h + 2 * 22 + 20), b,
                 ".hc-chart .aspect-lost{opacity:.28}")


def squeeze_chart():
    k = 5.4
    w, h = SCOPE_PRINT[0] * k, SCOPE_PRINT[1] * k
    y, x2 = 72, 462 - w * SQUEEZE
    mid = (18 + w + x2) / 2
    ratio = SQUEEZE * SCOPE_PRINT[0] / SCOPE_PRINT[1]
    b = [scene(18, y, w, h), box(18, y, w, h, "outline"), scene(x2, y, w * SQUEEZE, h), box(x2, y, w * SQUEEZE, h, "outline"),
         f'<path class="line s1" d="M{mid - 32:.1f} {y + h / 2:.1f}h62m-9 -7l9 7l-9 7"/>',
         text(mid, y + h / 2 - 14, T("lens: × 2", "lente: × 2"), "ink", "middle"),
         text(18, y + h + 20, T("On the film", "Sulla pellicola"), "ink"),
         text(18, y + h + 37, " × ".join(num(v, ".2f") for v in SCOPE_PRINT) + " mm"),
         text(x2, y + h + 20, T("On the screen", "Sullo schermo"), "ink"),
         text(x2, y + h + 37, T(f"twice as wide: {ratio:.2f}:1", f"largo il doppio: {num(ratio, '.2f')}:1"))]
    return chart(T("Anamorphic: squeezed on film, wide on screen", "Anamorfico: stretto su pellicola, largo in sala"),
                 T("35 mm “scope” print, projected area from SMPTE 195, to scale",
                   "Copia “scope” 35 mm, area proiettata da SMPTE 195, in scala"), round(y + h + 56), b)


def imax_chart():
    w, gap, top = 102, 12, 86
    tallest = w / 1.43
    names = {2.39: (T("“Scope”", "“Scope”"), T("cinemas", "al cinema")), 1.90: (T("IMAX digital,", "IMAX digitale,"), "Disney+"),
             1.78: (T("IMAX scenes", "Scene IMAX"), T("on 4K discs", "su dischi 4K")), 1.43: ("IMAX 15/70", T("film", "pellicola"))}
    b = []
    for i, (r, lines) in enumerate(names.items()):
        x, h, core = 18 + i * (w + gap), w / r, w / 2.39
        y, mid = top + (tallest - h) / 2, top + tallest / 2
        extra = f"+{100 * extra_picture(r):.0f} %"
        more = T(f"{r:.2f}:1", f"{num(r, '.2f')}:1") + ("" if r == 2.39 else T(f": {extra} picture compared with 2.39", f": {extra} di immagine rispetto a 2,39"))
        b.append(tip(more, box(x, y, w, h, "f2"), box(x, mid - core / 2, w, core, "f1")))
        if r != 2.39:
            b.append(text(x + w / 2, y - 7, extra, "ink", "middle"))
        b.append(text(x, top + tallest + 22, f"{num(r, '.2f')}:1", "ink"))
        b += [text(x, top + tallest + 38 + 16 * n, s) for n, s in enumerate(lines)]
    return chart(T("IMAX shapes show 26 to 67 % more picture than 2.39", "I formati IMAX mostrano dal 26 al 67 % di immagine in più"),
                 T("Blue: the 2.39 picture. Orange: what is added at the same width",
                   "Blu: l'immagine 2,39. Arancione: l'aggiunta a pari larghezza"), round(top + tallest + 72), b)


CHARTS = {"aspect-tv": tv_chart, "aspect-zoom": zoom_chart, "aspect-film": film_chart,
          "aspect-squeeze": squeeze_chart, "aspect-imax": imax_chart}
