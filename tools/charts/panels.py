"""TV panel charts: how each type makes light, room light, halos and full-screen brightness.

  room light   black level at 1,000 lux measured by RTINGS (Samsung S95F, LG G5, 2025); scaled in
               proportion to the light, as RTINGS does; contrast formula from Chen, Tan and Wu,
               Optics Express 25, 33643 (2017), equation 1
  LCD          native contrast 4,894:1, TCL C8L, measured by FlatpanelsHD (2026)
  halo         model after Tan and others, Optics Express 26, 16572 (2018): Gaussian spread of the light
               of each zone, black = backlight / native contrast
  brightness   HDR, most accurate picture mode, measured by FlatpanelsHD (2026)
"""
import math

from .kit import T, chart, dot, num, path, text

WHITE = 200                                       # nits, the white used for the contrast chart
BLACK_1000_LUX = {"QD-OLED": 2.44, "WOLED": 0.35}  # nits, RTINGS
LCD_CONTRAST = 4894                               # native, FlatpanelsHD

SCREEN_MM = 65 * 25.4 * 16 / math.hypot(16, 9)    # width of a 65-inch 16:9 screen
SPOT_NITS, SPOT_MM, HALO_CONTRAST = 1000, 5, 5000
SPREAD = 0.4                                      # Gaussian sigma, in zone widths
ZONE_COLUMNS = {72: 8, 1530: 51, 20736: 192}      # 72: RTINGS counted 144 LEDs in pairs, so 16 x 9 LEDs, 8 x 9 zones

BRIGHTNESS = [  # name, type (English, Italian), nits on 10 % of the screen, nits on the full screen
    ("Hisense UR9S", ("RGB Mini-LED", "Mini-LED RGB"), 3271, 1015),
    ("Sony Bravia 9 II", ("RGB Mini-LED", "Mini-LED RGB"), 3974, 933),
    ("TCL C8L", ("Mini-LED", "Mini-LED"), 3764, 674),
    ("LG G6", ("WOLED, four layers", "WOLED, quattro strati"), 2481, 471),
    ("Samsung S95H", ("QD-OLED", "QD-OLED"), 2704, 458),
    ("Philips OLED811", ("WOLED", "WOLED"), 1570, 271),
]


def contrast(kind, lux):
    """Contrast of a 200-nit white in a room with this light on the screen."""
    if kind == "LCD":  # assumption: its screen reflects as little as the LG G5's
        own, reflected = WHITE / LCD_CONTRAST, BLACK_1000_LUX["WOLED"] * lux / 1000
    else:
        own, reflected = 0, BLACK_1000_LUX[kind] * lux / 1000
    return (WHITE + reflected) / (own + reflected)


def halo(mm, zones):
    """Glow of a black pixel, in nits, at this distance from the centre of the spot."""
    half = SCREEN_MM / ZONE_COLUMNS[zones] / 2
    s = SPREAD * 2 * half * math.sqrt(2)
    light = lambda x: (math.erf((x + half) / s) - math.erf((x - half) / s)) / 2
    return SPOT_NITS / HALO_CONTRAST * light(mm) / light(0)


LAYERS_STYLE = """
.hc-chart .panels-red{fill:#d93a3a}.hc-chart .panels-rline{stroke:#d93a3a}
.hc-chart .panels-edge{stroke:var(--c-mute);stroke-width:1;fill:none}
.hc-chart .panels-film{fill:var(--c-mute);opacity:.55}
.hc-chart .panels-beam{stroke-width:3;fill:none}
.hc-chart .panels-white{stroke:#ffffff;stroke-width:2.4;fill:none}
.hc-chart .panels-shut{fill:#4a5163}
.hc-chart .panels-case{stroke:var(--c-mute);stroke-width:4.4;fill:none}
.hc-chart .panels-leak{stroke-width:1.4;stroke-dasharray:2 3;fill:none}
"""


def layers_chart():
    cols = [18, 91, 161, 230, 302, 377, 440]  # light, quantum dots, polarizer, liquid crystal, filter, polarizer, eye
    wide = [40, 22, 9, 26, 22, 9, 22]
    heads = [(("Light", ""), ("Luce", "")), (("Quantum", "dots"), ("Punti", "quantici")),
             (("Polarizer", ""), ("Polariz-", "zatore")), (("Liquid", "crystal"), ("Cristalli", "liquidi")),
             (("Color", "filter"), ("Filtro", "colore")), (("Polarizer", ""), ("Polariz-", "zatore")),
             (("You", "see"), ("Cosa", "vedi"))]
    end, pitch, lane = 436, 112, 15  # where the light arrives, height of a drawing and of a subpixel
    fill = {"r": "panels-red", "g": "f3", "b": "f1", "w": "white"}
    line = {"r": "panels-rline", "g": "s3", "b": "s1"}
    b = []
    for x, w, (en, it) in zip(cols, wide, heads):
        for i in (0, 1):
            if T(en[i], it[i]):
                b.append(text(x + w / 2 if x > 18 else x, 76 + 15 * i, T(en[i], it[i]), anchor="middle" if x > 18 else "start"))

    def beam(x0, x1, y, color, leak=False):
        d = f'd="M{x0:.1f} {y:.1f}H{x1:.1f}"'
        if color == "w":
            return f'<path class="panels-case" {d}/><path class="panels-white" {d}/>' if not leak else f'<path class="outline panels-leak" {d}/>'
        return f'<path class="{"panels-leak" if leak else "panels-beam"} {line[color]}" {d}/>'

    def cell(i, y, h, cls, edge=True, inset=0):
        x, w = cols[i] + inset, wide[i] - 2 * inset
        return (f'<rect class="{cls}" x="{x}" y="{y:.1f}" width="{w}" height="{h:.1f}" rx="2"/>'
                + (f'<rect class="panels-edge" x="{x}" y="{y:.1f}" width="{w}" height="{h:.1f}" rx="2"/>' if edge else ""))

    rows = [
        ("lcd", T("LCD with local dimming (Mini-LED)", "LCD con local dimming (Mini-LED)"),
         T("Blue LEDs light a whole zone. A black pixel can only block that light.",
           "I LED blu illuminano una zona. Un pixel nero può solo fermare la luce.")),
        ("rgb", T("RGB Mini-LED, Micro RGB", "Mini-LED RGB, Micro RGB"),
         T("Red, green and blue LEDs in each zone. The rest is still an LCD.",
           "LED rossi, verdi e blu in ogni zona. Il resto è sempre un LCD.")),
        ("woled", "WOLED", T("Every pixel makes white light; filters color it. Black is off.",
                             "Ogni pixel fa luce bianca, i filtri la colorano. Il nero è spento.")),
        ("qd", "QD-OLED", T("Blue pixels and quantum dots. No polarizer: a lit room grays black.",
                            "Pixel blu e punti quantici. Senza polarizzatore il nero di giorno è grigio.")),
    ]
    for n, (kind, name, note) in enumerate(rows):
        top = 128 + n * pitch
        b.append(text(18, top - 9, name, "ink"))
        lanes = ["r", "w", "g", "b"] if kind == "woled" else ["r", "g", "b"]
        h = 3 * lane / len(lanes) + 1
        height = h * len(lanes)
        for k, c in enumerate(lanes):
            y, mid, off = top + k * h, top + (k + .5) * h, c == "b"
            if kind in ("lcd", "rgb"):
                b.append(beam(cols[0] + wide[0], cols[1] if kind == "lcd" else cols[3], mid, "b" if kind == "lcd" else "w"))
                if kind == "lcd":
                    b.append(beam(cols[1] + wide[1], cols[3], mid, "w"))
                b.append(beam(cols[3] + wide[3], cols[4], mid, "w"))
                b.append(beam(cols[4] + wide[4], cols[5], mid, c))  # the second polarizer stops the light of a black pixel
                b.append(beam(cols[5] + wide[5], end, mid, c, off))
                b.append(cell(3, y, h, "panels-shut" if off else "white"))
            elif not off:
                if kind == "woled":  # the light of the white subpixel goes straight on
                    b.append(beam(cols[0] + wide[0], end if c == "w" else cols[4], mid, "w"))
                else:
                    b += [beam(cols[0] + wide[0], cols[1], mid, "b"), beam(cols[1] + wide[1], end, mid, c)]
                if kind == "woled" and c != "w":
                    b.append(beam(cols[4] + wide[4], end, mid, c))
            if kind in ("woled", "qd"):
                b.append(cell(0, y, h, "black" if off else "white" if kind == "woled" else "f1"))
            if kind == "qd" and not off:  # blue passes through clear material
                b.append(cell(1, y, h, fill[c]))
            if c != "w":  # the white subpixel has no filter
                b.append(cell(4, y, h, fill[c]))
            b.append(cell(6, y, h, "black" if off else fill[c]))
        if kind == "lcd":
            b += [cell(0, top - 3, height + 6, "f1"), cell(1, top, height, "soft3"), cell(2, top, height, "panels-film", False)]
        if kind == "rgb":
            b += [cell(0, top - 3 + k * (height + 6) / 3, (height + 6) / 3, fill[c]) for k, c in enumerate("rgb")]
            b.append(cell(2, top, height, "panels-film", False))
        if kind != "qd":
            b.append(cell(5, top, height, "panels-film", False))
        b.append(text(18, top + height + 19, note))
    b += [text(18, 128 + 4 * pitch - 8, T("In each drawing the blue subpixel shows black. In an LCD the last",
                                          "In ogni disegno il subpixel blu mostra nero. Nell'LCD la sua luce si")),
          text(18, 128 + 4 * pitch + 9, T("polarizer has to stop its light, and a little leaks out (dots).",
                                          "ferma solo all'ultimo polarizzatore, e un po' sfugge (puntini)."))]
    return chart(T("An LCD blocks its light, an OLED pixel turns off", "L'LCD blocca la luce, il pixel OLED si spegne"),
                 T("Path of the light, from the back to your eyes. Simplified, not to scale",
                   "Percorso della luce, dal retro agli occhi. Semplificato, non in scala"), 600, b, LAYERS_STYLE)


def room_chart():
    left, top, w, h = 78, 92, 372, 250
    lo, hi = 1, 6  # powers of ten of the contrast
    px = lambda lux, c: (left + math.log10(lux) / 3 * w, top + (hi - math.log10(c)) / (hi - lo) * h)
    b = [text(18, top - 18, T("Contrast, each line is 10 times the one below", "Contrasto, ogni riga vale 10 volte quella sotto"))]
    for e in range(lo, hi + 1):
        y = px(1, 10**e)[1]
        b += [path([(left, y), (left + w, y)], "grid"), text(left - 8, y + 4, num(10**e, ","), anchor="end")]
    for lux in (1, 10, 100, 1000):
        b.append(text(px(lux, 10)[0], top + h + 18, num(lux, ","), anchor="middle"))
    b.append(text(left + w, top + h + 36, T("Light falling on the screen, in lux", "Luce che arriva sullo schermo, in lux"), anchor="end"))
    b.append(text(18, top + h + 60, T("LCD: contrast measured (4,894:1), reflections assumed equal to the G5.",
                                      "LCD: contrasto misurato (4.894:1), riflessi ipotizzati uguali al G5.")))
    names = {"LCD": ("3", T("LCD, no local dimming", "LCD, senza local dimming")),
             "QD-OLED": ("2", "QD-OLED (Samsung S95F)"), "WOLED": ("1", "WOLED (LG G5)")}
    for kind, (cls, name) in names.items():
        b.append(path([px(10 ** (i / 40), contrast(kind, 10 ** (i / 40))) for i in range(121)], f"line s{cls}"))
        for lux in (10, 100, 1000):
            c = round(contrast(kind, lux), -1 if contrast(kind, lux) > 100 else 0)
            b.append(dot(*px(lux, c), f"f{cls}", T(f"{name}, {lux:,} lux: about {c:,.0f}:1", f"{name}, {num(lux, ',')} lux: circa {num(c, ',.0f')}:1")))
    x, y = px(4, contrast("WOLED", 4))
    b.append(text(x + 10, y - 6, names["WOLED"][1], "ink clear"))
    x, y = px(60, contrast("QD-OLED", 60))
    b.append(text(x - 8, y + 28, names["QD-OLED"][1], "ink clear", "end"))
    x, y = px(1, contrast("LCD", 1))
    b.append(text(x + 4, y + 18, names["LCD"][1], "ink clear"))
    return chart(T("A lit room cuts contrast, most of all on a QD-OLED", "La luce in stanza toglie contrasto, soprattutto ai QD-OLED"),
                 T("Calculated from black levels measured by RTINGS, white at 200 nits",
                   "Calcolato dai livelli del nero misurati da RTINGS, bianco a 200 nit"), 418, b)


def halo_chart():
    left, top, w, h, span, peak = 58, 152, 392, 190, 150, 0.25
    px = lambda mm, n: (left + (mm + span) / (2 * span) * w, top + h - n / peak * h)
    zones = {72: "2", 1530: "3", 20736: "1"}
    mm = {z: SCREEN_MM / c for z, c in ZONE_COLUMNS.items()}
    b = []
    for i, (z, cls) in enumerate(zones.items()):
        y = 72 + 20 * i
        size = f"{mm[z] / 10:.2g}"
        b += [f'<path class="line s{cls}" d="M18 {y}h20"/>',
              text(45, y + 4.5, T(f"{z:,} zones: each {size} cm wide", f"{num(z, ',')} zone: ognuna larga {size.replace('.', ',')} cm"))]
    for n in (0, 0.1, 0.2):
        y = px(0, n)[1]
        b += [path([(left, y), (left + w, y)], "grid"), text(left - 8, y + 4, num(n), anchor="end")]
    b.append(text(18, top - 8, T("nits", "nit")))
    for d in (-150, -100, -50, 0, 50, 100, 150):
        b.append(text(px(d, 0)[0], top + h + 18, str(abs(d) // 10), anchor="middle"))
    b.append(text(left + w, top + h + 36, T("Distance from the bright spot, in cm", "Distanza dal punto luminoso, in cm"), anchor="end"))
    for z, cls in zones.items():
        tip = T(f"{z:,} zones: black next to the spot glows at about {halo(0, z):.1f} nits",
                f"{num(z, ',')} zone: il nero accanto al punto brilla a circa {num(halo(0, z), '.1f')} nit")
        b.append(f"<g><title>{tip}</title>" + path([px(d / 2, halo(d / 2, z)) for d in range(-2 * span, 2 * span + 1) if halo(d / 2, z) > 0.0004], f"line s{cls}") + "</g>")
    x0, x1 = px(-SPOT_MM / 2, 0)[0], px(SPOT_MM / 2, 0)[0]
    b.append(f'<rect class="ink-dot" x="{x0:.1f}" y="{top}" width="{x1 - x0:.1f}" height="{h}"/>')
    b.append(text(px(8, 0)[0], top + 12, T("Bright spot: 5 mm, 1,000 nits", "Punto luminoso: 5 mm, 1.000 nit"), "ink"))
    b.append(text(px(8, 0)[0], top + 27, T("(far off this scale)", "(molto fuori scala)")))
    b.append(text(px(-span, 0)[0] + 4, top + h - 8, T("OLED: always 0", "OLED: sempre 0"), "ink"))
    return chart(T("More zones make the halo smaller, not dimmer", "Più zone: alone più piccolo, non più debole"),
                 T("Calculated glow of black pixels on a 65-inch LCD with 5,000:1 contrast",
                   "Luce calcolata dei pixel neri, LCD da 65 pollici, contrasto 5.000:1"), 396, b)


def brightness_chart():
    left, w, top, step, xmax = 18, 444, 126, 46, 4500
    px = lambda n: left + n / xmax * w
    b = ['<circle class="f1" cx="24" cy="70" r="5"/>', text(36, 74.5, T("Whole screen white", "Tutto lo schermo bianco")),
         '<circle class="f2" cx="216" cy="70" r="5"/>', text(228, 74.5, T("White on 10 % of the screen", "Bianco sul 10 % dello schermo"))]
    bottom = top + step * (len(BRIGHTNESS) - 1) + 20
    for n in (0, 1000, 2000, 3000, 4000):
        b += [path([(px(n), top - 26), (px(n), bottom)], "grid"),
              text(px(n), bottom + 16, num(n, ","), anchor="start" if n == 0 else "middle")]
    for i, (name, kind, small, full) in enumerate(BRIGHTNESS):
        y = top + i * step
        b.append(f'<text x="{left}" y="{y - 11}" class="clear" text-anchor="start"><tspan class="ink clear">{name}</tspan> · {T(*kind)}</text>')
        b.append(path([(px(full), y + 6), (px(small), y + 6)], "outline"))
        b.append(dot(px(full), y + 6, "f1", T(f"{name}, whole screen: {full:,} nits", f"{name}, tutto lo schermo: {num(full, ',')} nit")))
        b.append(dot(px(small), y + 6, "f2", T(f"{name}, 10 % of the screen: {small:,} nits", f"{name}, 10 % dello schermo: {num(small, ',')} nit")))
        b.append(text(px(full) - 9, y + 10.5, num(full, ","), "ink clear", "end"))
        b.append(text(px(small) + 9, y + 10.5, num(small, ","), "ink clear"))
    b.append(text(left + w, bottom + 34, T("nits", "nit"), anchor="end"))
    return chart(T("All six TVs dim when the whole screen is white", "Tutte e sei le TV perdono luce se lo schermo è tutto bianco"),
                 T("HDR, most accurate picture mode. Measured by FlatpanelsHD, 2026",
                   "HDR, modalità immagine più accurata. Misure di FlatpanelsHD, 2026"), bottom + 46, b)


CHARTS = {"panel-layers": layers_chart, "panel-room-light": room_chart,
          "panel-halo": halo_chart, "panel-brightness": brightness_chart}
