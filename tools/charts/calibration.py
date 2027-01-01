"""Calibration charts: black level, sharpening, white balance controls, and tests of phone tools.

  light         ITU-R BT.1886, annex 1, with perfect black: light = white x signal^2.4
  black bars    the same levels as tools/build_patterns.py
  sharpening    unsharp mask: signal + amount x (signal - blurred signal)
  phone tools   published measurements, see PHONE_TESTS
"""
import math
from itertools import groupby

from .kit import T, chart, dot, num, path, text

GAMMA = 2.4
BARS = (-2, -1, 1, 2, 3, 4, 5)  # percent of the signal
SHIFT = 3                       # how far the control is off in the black level chart, percent of the signal
DRAWN = 7                       # how many times the signal is multiplied in the drawing

# Average color error (delta E) measured by professionals, before and after.
PHONE_TESTS = {
    "LG C9": (3.5, 1.94, 0.78),   # HDTVTest, 2021, as reported by AFTVnews: factory, Apple TV Color Balance, professional
    "S90C": (3, 5, 12),           # Wybierz.tv, 2025, error of white: before, Smart Calibration with iPhone, with Galaxy S23
}


def light(signal, gain=1, offset=0):
    """Light for a signal from 0 to 1, as a share of white."""
    return max(gain * signal + offset, 0) ** GAMMA


def visible(shift):
    """Bars that differ from the background when the black control is off by `shift` percent."""
    return [b for b in BARS if max(b + shift, 0) != max(shift, 0)]


def sharpened(signal, amount, blur=1.2):
    """Unsharp mask on a row of pixels; the ends repeat."""
    reach = 6
    weights = [math.exp(-(d / blur) ** 2 / 2) for d in range(-reach, reach + 1)]
    out = []
    for i, value in enumerate(signal):
        around = [signal[min(max(i + d, 0), len(signal) - 1)] for d in range(-reach, reach + 1)]
        soft = sum(w * v for w, v in zip(weights, around)) / sum(weights)
        out.append(value + amount * (value - soft))
    return out


def light_change(signal, gain=1, offset=0):
    """Change of the light in percent."""
    return 100 * (light(signal, gain, offset) / light(signal) - 1)


def gray(percent):
    v = round(255 * min(max(percent, 0), 100) / 100)
    return f"#{v:02x}{v:02x}{v:02x}"


def black_chart():
    b = []
    rows = ((-SHIFT, T("Brightness too low: the bars up to 3 % are lost", "Luminosit\u00e0 troppo bassa: le barre fino al 3 % spariscono")),
            (0, T("Right: every bar from 1 % up is there", "Giusta: ci sono tutte le barre dall'1 % in su")),
            (SHIFT, T("Too high: black turns gray, the bars below it appear", "Troppo alta: il nero \u00e8 grigio, compaiono le barre sotto il nero")))
    for i, (shift, name) in enumerate(rows):
        y = 84 + i * 122
        ground = max(shift, 0) * DRAWN
        b.append(text(18, y - 9, name, "ink"))
        b.append(f'<rect x="18" y="{y}" width="444" height="88" rx="6" fill="{gray(ground)}"/>')
        for k, bar in enumerate(BARS):
            x = 33 + k * 60.5
            tip = T(f"{bar} % signal", f"Segnale {bar} %") + ": " + (
                T("visible", "visibile") if bar in visible(shift) else T("not visible", "non visibile"))
            b.append(f'<g><title>{tip}</title><rect x="{x:.1f}" y="{y + 11}" width="51" height="48" fill="{gray(max(bar + shift, 0) * DRAWN)}"/></g>')
            b.append(text(x + 25.5, y + 77, f"{bar} %".replace("-", "\u2212"), "calibration-label", "middle"))
    b.append(text(18, 442, T("Drawn much brighter than on a TV, so that the steps can be seen here.",
                             "Disegnate molto pi\u00f9 chiare che sulla TV, per far vedere i gradini anche qui.")))
    return chart(T("The right setting hides only the bars below black", "Il livello giusto nasconde solo le barre sotto il nero"),
                 T(f"Calculated: the control {SHIFT} % too low, right, and {SHIFT} % too high",
                   f"Calcolato: controllo troppo basso del {SHIFT} %, giusto, troppo alto del {SHIFT} %"), 458, b,
                 ".hc-chart .calibration-label{fill:#b4bac6}")


EDGE = [25] * 12 + [75] * 12  # percent of the signal, one value per pixel


def sharpness_chart(amount=1.0):
    left, top, w, h = 58, 188, 392, 190
    px = lambda i, v: (left + i / len(EDGE) * w, top + h - v / 100 * h)
    rows = ((EDGE, "s1", T("Neutral", "Neutra")), (sharpened(EDGE, amount), "s2", T("Too sharp", "Eccessiva")))
    b = []
    for k, (row, _, name) in enumerate(rows):
        y = 66 + k * 52
        i = 0
        for color, run in groupby(gray(v) for v in row):  # one rectangle per color: no seams between equal pixels
            n = len(list(run))
            b.append(f'<rect x="{px(i, 0)[0]:.1f}" y="{y}" width="{n / len(EDGE) * w:.1f}" height="40" fill="{color}" shape-rendering="crispEdges"/>')
            i += n
        b.append(text(left + 10, y + 25, name, "on1"))
    for v in (0, 25, 50, 75, 100):
        y = px(0, v)[1]
        b += [path([(left, y), (left + w, y)], "grid"), text(left - 8, y + 4, f"{v} %", anchor="end")]
    for row, cls, name in reversed(rows):
        points = [p for i, v in enumerate(row) for p in (px(i, v), px(i + 1, v))]
        b.append(path(points, f"line {cls}"))
    sharp = rows[1][0]
    low, high = min(sharp), max(sharp)
    i, j = sharp.index(low), sharp.index(high)
    x, y = px(i + .5, low)
    b.append(dot(x, y, "f2", T(f"Darkest pixel: {low:.0f} % instead of 25 %", f"Pixel pi\u00f9 scuro: {low:.0f} % invece di 25 %")))
    b.append(text(x - 14, y + 5, T(f"dark halo, {low:.0f} %", f"alone scuro, {low:.0f} %"), "ink", "end"))
    x, y = px(j + .5, high)
    b.append(dot(x, y, "f2", T(f"Brightest pixel: {high:.0f} % instead of 75 %", f"Pixel pi\u00f9 chiaro: {high:.0f} % invece di 75 %")))
    b.append(text(x + 14, y + 5, T(f"light halo, {high:.0f} %", f"alone chiaro, {high:.0f} %"), "ink"))
    b.append(text(px(24, 0)[0], px(0, 62)[1], T("the film's edge: 25 % to 75 %", "il bordo nel film: da 25 % a 75 %"), "ink", "end"))
    b.append(text(18, top - 14, T("signal", "segnale")))
    b.append(text(left + w, top + h + 20, T("24 pixels across the edge", "24 pixel a cavallo del bordo"), anchor="end"))
    return chart(T("Too much sharpness adds lines the film does not have", "Troppa nitidezza aggiunge righe che nel film non ci sono"),
                 T("An edge between dark and light gray, calculated with a common filter",
                   "Un bordo tra grigio scuro e chiaro, calcolato con un filtro comune"), 414, b)


GAIN, OFFSET = 1.02, 0.01  # one small step of each control


def controls_chart():
    left, top, w, h, ymax = 52, 86, 398, 210, 30
    px = lambda s, v: (left + (s - 10) / 90 * w, top + h - v / ymax * h)
    b = []
    for v in (0, 10, 20, 30):
        b += [path([(left, px(10, v)[1]), (left + w, px(10, v)[1])], "grid"), text(left - 8, px(10, v)[1] + 4, f"+{v} %" if v else "0", anchor="end")]
    for s in range(10, 101, 10):
        b.append(text(px(s, 0)[0], top + h + 18, str(s), anchor="middle"))
    for args, cls, name in (({"gain": GAIN}, "1", "Gain"), ({"offset": OFFSET}, "2", "Offset")):
        b.append(path([px(s, light_change(s / 100, **args)) for s in range(10, 101)], f"line s{cls}"))
        for s in (10, 30, 100):
            v = light_change(s / 100, **args)
            b.append(dot(*px(s, v), f"f{cls}", T(f"{name}, at {s} % signal: +{v:.1f} % light", f"{name}, segnale {s} %: +{num(v, '.1f')} % di luce")))
    x, y = px(16, light_change(.16, offset=OFFSET))
    b.append(text(x + 12, y - 4, T("Offset: strong in the shadows, weak near white", "Offset: forte nelle ombre, debole vicino al bianco"), "ink"))
    b.append(text(px(100, 0)[0], px(0, 6.4)[1], T("Gain: the same share for every tone", "Gain: la stessa quota per ogni tono"), "ink", "end"))
    b.append(text(left + w, top + h + 36, T("Signal in % (100 is white)", "Segnale in % (100 \u00e8 il bianco)"), anchor="end"))
    b.append(text(18, top - 16, T("extra light", "luce in pi\u00f9")))
    return chart(T("Offset moves the dark tones, gain moves them all", "L'offset sposta i toni scuri, il gain li sposta tutti"),
                 T("Calculated: offset raised by 1 % of the signal, gain by 2 %, gamma 2.4", "Calcolato: offset +1 % del segnale, gain +2 %, gamma 2,4"), 344, b)


def phone_chart():
    left, w, top_value = 18, 444, 13
    groups = (
        ("LG C9 OLED", T("Apple TV Color Balance, average error, by HDTVTest, 2021", "Color Balance di Apple TV, errore medio, HDTVTest, 2021"),
         (T("Before", "Prima"), T("After, with an iPhone", "Dopo, con un iPhone"), T("After a professional", "Dopo un professionista")), PHONE_TESTS["LG C9"]),
        ("Samsung S90C QD-OLED", T("Samsung Smart Calibration, error of white, by Wybierz.tv, 2025", "Samsung Smart Calibration, errore del bianco, Wybierz.tv, 2025"),
         (T("Before", "Prima"), T("After, with an iPhone", "Dopo, con un iPhone"), T("After, with a Galaxy S23", "Dopo, con un Galaxy S23")), PHONE_TESTS["S90C"]))
    b = []
    for g, (tv, who, names, values) in enumerate(groups):
        y = 80 + g * 172
        b += [text(left, y, tv, "ink"), text(left, y + 17, who)]
        for i, (name, v) in enumerate(zip(names, values)):
            yy = y + 28 + i * 40
            cls = "calibration-before" if not i else ("f1" if v < values[0] else "f2")
            about = "" if v != 12 else T("almost ", "quasi ")
            verdict = "" if not i else T(", better", ", meglio") if v < values[0] else T(", worse", ", peggio")
            b.append(text(left, yy + 12, f"{name}: {about}{num(v)}{verdict}"))
            b.append(f'<g><title>{tv}, {name}: \u0394E {num(v)}</title><rect class="{cls}" x="{left}" y="{yy + 17}" width="{v / top_value * w:.1f}" height="10" rx="3"/></g>')
    b.append(text(left, 414, T("The two tests used different methods: compare only within a TV.",
                               "Metodi diversi nei due test: confronta solo i valori della stessa TV.")))
    return chart(T("Automatic phone tools can help or do harm", "La calibrazione automatica col telefono aiuta o peggiora"),
                 T("Measured color error (\u0394E): shorter is better", "Errore di colore misurato (\u0394E): pi\u00f9 corto \u00e8 meglio"), 430, b,
                 ".hc-chart .calibration-before{fill:var(--c-mute);opacity:.6}")


CHARTS = {"black-level": black_chart, "sharpening": sharpness_chart, "white-balance-controls": controls_chart, "phone-tests": phone_chart}
