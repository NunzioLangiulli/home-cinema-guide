"""Image pipeline charts: data rates, chroma subsampling, bit depth, bitrates at home.

  master, cinema   DCI Digital Cinema System Specification 1.5.1 (4096 x 2160, 12 bits, 250 Mbit/s)
  4K disc          100 Mbit/s for the picture: Blu-ray specification as quoted by Dolby's authoring guide
  Y'CbCr, codes    ITU-R BT.709 (8 bits: 16 to 235; 10 bits: 64 to 940)
  streaming        median bitrates per service, 4KFilmDb, read 2026-12-30
  discs            video bitrates listed in ten DVDBeaver reviews, read 2026-12-30
"""
from .kit import T, chart, num, path, text

FPS = 24
MASTER = 4096 * 2160 * 3 * 12 * FPS / 1e6      # Mbit/s, three 12-bit values per pixel
UHD_RAW = 3840 * 2160 * 1.5 * 10 * FPS / 1e6   # Mbit/s, 4:2:0 and 10 bits, before compression
DCP, DISC = 250, 100

STREAMS = [("Paramount+", 12), ("Disney+", 15), ("Netflix", 16), ("Prime Video", 19), ("HBO Max", 21), ("Apple TV+", 26)]
UHD_DISCS = [46.14, 53.13, 59.20, 63.76, 72.92, 77.99, 78.01, 79.94, 83.70, 88.85, 89.64, 90.86, 92.12]
HD_DISCS = [17.00, 21.27, 26.49, 33.88, 33.92, 35.36, 35.62, 35.67, 35.69, 36.40, 38.80]
PURE_STREAM, KALEIDESCAPE = (30, 80), 80       # companies' own figures

DARK = (0.05, 0.10)                            # the part of the signal in the bit depth chart


def median(values):
    s = sorted(values)
    return s[len(s) // 2] if len(s) % 2 else (s[len(s) // 2 - 1] + s[len(s) // 2]) / 2


def rect(x, y, w, h, cls="", tip="", fill="", rx=0):
    look = f'class="{cls}"' if cls else f'fill="{fill}" shape-rendering="crispEdges"'  # no seams between neighbors
    r = f'<rect {look} x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"' + (f' rx="{rx}"' if rx else "")
    return f"{r}><title>{tip}</title></rect>" if tip else r + "/>"


# 1. From the master to a stream ------------------------------------------------------------------

def path_chart():
    left, w = 18, 444
    low, high = STREAMS[0][1], STREAMS[-1][1]
    rows = (
        (MASTER, T("Finished film, 4K, uncompressed", "Film finito, 4K, non compresso"), "",
         T("12 bits, full color in every pixel", "12 bit, colore completo in ogni pixel")),
        (DCP, T("Cinema file (DCP)", "File per il cinema (DCP)"),
         T(f"up to 250 Mbps, 1/{MASTER / DCP:.0f}", f"fino a 250 Mbps, 1/{MASTER / DCP:.0f}"),
         T("Compressed. Still 12 bits and full color", "Compresso. Ancora 12 bit e colore completo")),
        (DISC, T("4K Blu-ray", "Blu-ray 4K"),
         T(f"up to 100 Mbps, 1/{MASTER / DISC:.0f}", f"fino a 100 Mbps, 1/{MASTER / DISC:.0f}"),
         T("10 bits, one color sample for every 4 pixels", "10 bit, un campione di colore ogni 4 pixel")),
        (high, T("4K stream", "Streaming 4K"),
         T(f"{low} to {high} Mbps, 1/{MASTER / low:.0f} to 1/{MASTER / high:.0f}",
           f"da {low} a {high} Mbps, da 1/{MASTER / low:.0f} a 1/{MASTER / high:.0f}"),
         T("Same picture format as the disc, less data to describe it",
           "Stesso formato del disco, meno dati per descriverlo")),
    )
    b = []
    for i, (rate, name, value, note) in enumerate(rows):
        y = 84 + i * 74
        width = rate / MASTER * w
        b += [text(left, y - 8, name, "ink"),
              rect(left, y, width, 22, "f1", T(f"{rate:,.0f} Mbps", f"{num(rate, ',.0f')} Mbps"))]
        if value:
            b.append(text(left + width + 9, y + 15.5, value))
        else:
            b.append(text(left + 12, y + 15.5, f"{num(rate, ',.0f')} Mbps", "on1"))
        b.append(text(left, y + 39, note))
    return chart(T("From master to stream: under 1 % of the data", "Dal master allo streaming: meno dell'1 % dei dati"),
                 T("Picture data per second at 24 fps, bars to scale", "Dati dell'immagine al secondo a 24 fps, barre in scala"),
                 362, b)


# 2. Chroma subsampling ---------------------------------------------------------------------------

N = 8
WARM, COOL = (235, 70, 40), (40, 70, 130)
SCHEMES = {"4:4:4": (1, 1), "4:2:2": (2, 1), "4:2:0": (2, 2)}   # pixels per color sample, across and down


def to_ycc(rgb):
    """BT.709 brightness and two color differences, from R'G'B' values of 0 to 255."""
    r, g, b = rgb
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return y, (b - y) / 1.8556, (r - y) / 1.5748


def to_rgb(y, cb, cr):
    r, b = y + 1.5748 * cr, y + 1.8556 * cb
    g = (y - 0.2126 * r - 0.0722 * b) / 0.7152
    return tuple(min(255, max(0, round(v))) for v in (r, g, b))


def sample_picture():
    """Eight by eight pixels: a warm shape with a slanted edge on a cool background."""
    return [[to_ycc(WARM if x > 6.4 - 0.75 * y else COOL) for x in range(N)] for y in range(N)]


def subsample(picture, across, down):
    """Average the color of each block; brightness stays as it is."""
    out = [row[:] for row in picture]
    for y0 in range(0, N, down):
        for x0 in range(0, N, across):
            block = [(y, x) for y in range(y0, y0 + down) for x in range(x0, x0 + across)]
            cb, cr = (sum(picture[y][x][k] for y, x in block) / len(block) for k in (1, 2))
            for y, x in block:
                out[y][x] = (picture[y][x][0], cb, cr)
    return out


def values_per_pixel(across, down):
    return 1 + 2 / (across * down)


def chroma_chart():
    cell, size, gap, left = 17, 136, 18, 18
    picture = sample_picture()
    rows = (T("Brightness: one value per pixel, always", "Luminosità: un valore per pixel, sempre"),
            T("Color: one value per outlined block", "Colore: un valore per ogni blocco delimitato"),
            T("Result: the two together", "Risultato: le due cose insieme"))
    tops = [118, 290, 462]
    b = [text(left, top - 10, label) for top, label in zip(tops, rows)]
    for i, (name, (across, down)) in enumerate(SCHEMES.items()):
        x0 = left + i * (size + gap)
        share = 100 * values_per_pixel(across, down) / 3
        b.append(text(x0, 74, name, "ink"))
        b.append(text(x0 + size, 74, T(f"{share:.0f} % of data", f"{share:.0f} % dei dati"), anchor="end"))
        done = subsample(picture, across, down)
        for row, top in enumerate(tops):
            for y in range(N):
                for x in range(N):
                    luma, cb, cr = done[y][x]
                    rgb = ((round(luma),) * 3, to_rgb(110, cb, cr), to_rgb(luma, cb, cr))[row]
                    b.append(rect(x0 + x * cell, top + y * cell, cell + 0.3, cell + 0.3, fill="#%02x%02x%02x" % rgb))
        lines = "".join(f"M{x0 + x * cell} {tops[1]}v{size}" for x in range(0, N + 1, across))
        lines += "".join(f"M{x0} {tops[1] + y * cell}h{size}" for y in range(0, N + 1, down))
        b.append(f'<path class="pipeline-net" d="{lines}"/>')
    return chart(T("Color loses detail, brightness keeps it", "Il colore perde dettaglio, la luminosità no"),
                 T("Eight by eight pixels, calculated and greatly enlarged", "Otto pixel per otto, calcolati e molto ingranditi"),
                 616, b, ".hc-chart .pipeline-net{stroke:#ffffff;stroke-width:1;fill:none}")


# 3. Bit depth ------------------------------------------------------------------------------------

def code(signal, bits):
    """BT.709 code value of a signal from 0 to 1: 16 to 235 with 8 bits, 64 to 940 with 10."""
    return round((219 * signal + 16) * 2 ** (bits - 8))


def signal_of(value, bits):
    return (value / 2 ** (bits - 8) - 16) / 219


def bands(bits, low=DARK[0], high=DARK[1], samples=3840):
    """A smooth ramp stored with a number of bits: [first pixel, code] for each band."""
    out = []
    for px in range(samples):
        c = code(low + (high - low) * px / (samples - 1), bits)
        if not out or out[-1][1] != c:
            out.append([px, c])
    return out


def step_in_light(signal, bits, gamma=2.4):
    """How much brighter the next step is, in percent, on a screen with gamma 2.4."""
    return 100 * (((signal + 1 / (219 * 2 ** (bits - 8))) / signal) ** gamma - 1)


def depth_chart():
    left, w, strip = 18, 444, 92
    b = []
    for i, bits in enumerate((8, 10)):
        top = 88 + i * 146
        found = bands(bits)
        ends = [px for px, _ in found[1:]] + [3840]
        b.append(text(left, top - 9, T(f"{bits} bits: {len(found)} shades", f"{bits} bit: {len(found)} sfumature"), "ink"))
        for (px, c), end in zip(found, ends):
            s = min(max((signal_of(c, bits) - DARK[0]) / (DARK[1] - DARK[0]), 0), 1)
            gray = round(20 + 200 * s)
            b.append(rect(left + px / 3840 * w, top, (end - px) / 3840 * w + 0.3, strip, fill="#%02x%02x%02x" % ((gray,) * 3),
                          tip=T(f"Code value {c}, {end - px} pixels wide", f"Valore {c}, largo {end - px} pixel")))
        wide = round(3840 / (len(found) - 1), -1)
        b.append(text(left, top + strip + 18, T(f"On a 4K screen each band is about {wide:.0f} pixels wide",
                                               f"Su uno schermo 4K ogni banda è larga circa {wide:.0f} pixel")))
    b.append(text(left, 380, T("Contrast is exaggerated here: the real tones are almost black.",
                              "Il contrasto qui è esagerato: i toni reali sono quasi neri.")))
    return chart(T("Two more bits: four times as many shades", "Due bit in più: quattro volte le sfumature"),
                 T("Calculated: a dark sky, 5 to 10 % of the signal, as wide as the screen",
                   "Calcolato: cielo scuro, 5-10 % del segnale, largo quanto lo schermo"), 398, b)


# 4. Bitrates at home -----------------------------------------------------------------------------

def bitrate_chart():
    left, w, top, step = 136, 316, 74, 27
    px = lambda v: left + v / 100 * w
    rows = [(n, "stream", v) for n, v in STREAMS]
    rows += [(T("Blu-ray (HD)", "Blu-ray (HD)"), "disc", HD_DISCS), ("Sony Pure Stream", "range", PURE_STREAM),
             ("Kaleidescape", "claim", KALEIDESCAPE), (T("4K Blu-ray", "Blu-ray 4K"), "disc", UHD_DISCS)]
    bottom = top + len(rows) * step
    b = []
    for v in range(0, 101, 20):
        b += [path([(px(v), top - 6), (px(v), bottom)], "grid"), text(px(v), bottom + 17, str(v), anchor="middle")]
    for i, (name, kind, v) in enumerate(rows):
        y = top + i * step + 8
        b.append(text(left - 12, y + 4.5, name, "ink", "end"))
        if kind == "stream":
            b += [rect(left, y - 7, px(v) - left, 14, "f1", T(f"{name}: median {v} Mbps", f"{name}: mediana {v} Mbps")),
                  text(px(v) + 7, y + 4.5, str(v), "clear")]
        elif kind == "disc":
            b += [rect(px(d) - 1, y - 8, 2, 16, "f2", f"{d:.0f} Mbps") for d in v]
            label = T("median ", "mediana ") + f"{median(v):.0f}"
            b.append(text(px(max(v)) + 9, y + 4.5, label, "clear") if v is HD_DISCS else
                     text(px(min(v)) - 9, y + 4.5, label, "clear", "end"))
        elif kind == "range":
            b.append(f'<rect class="outline" x="{px(v[0]):.1f}" y="{y - 6}" width="{px(v[1]) - px(v[0]):.1f}" height="12" rx="6"/>')
        else:
            b.append(f'<circle class="outline" cx="{px(v):.1f}" cy="{y}" r="6"/>')
    y = bottom + 42
    b.append(text(left + w, y - 6, "Mbps", anchor="end"))
    for i, (mark, label) in enumerate((
            ('<rect class="f1" x="18" y="{}" width="20" height="12"/>',
             T("4K stream, median measured by 4KFilmDb", "Streaming 4K, mediana misurata da 4KFilmDb")),
            ('<rect class="f2" x="27" y="{}" width="2" height="14"/>',
             T("One disc, figure listed by DVDBeaver", "Un disco, dato riportato da DVDBeaver")),
            ('<rect class="outline" x="18" y="{}" width="20" height="11" rx="5.5"/>',
             T("What the company says", "Quello che dichiara l'azienda")))):
        yy = y + 18 + i * 21
        b += [mark.format(yy - 10), text(47, yy, label)]
    return chart(T("A typical 4K disc carries 3 to 6 times a stream's data", "Un tipico disco 4K ha da 3 a 6 volte i dati dello streaming"),
                 T("Picture data per second, average over the film", "Dati dell'immagine al secondo, media sul film"),
                 y + 76, b)


CHARTS = {"film-path": path_chart, "chroma": chroma_chart, "bit-depth": depth_chart, "bitrates": bitrate_chart}
