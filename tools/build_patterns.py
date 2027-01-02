"""Draw the test patterns of Home Cinema: 4K pictures and short 4K videos for a USB stick.

The pictures need only Python. The videos also need ffmpeg with libx265; without it they are left as they are.

  Pictures  8-bit grayscale PNG, full range: 0 % is 0, 100 % is 255.
  Videos    HEVC Main, 24 fps, BT.709, limited range: 0 % is 16, 100 % is 235, so they can hold
            bars below black. Percentages are rounded to the nearest code.
            The copies in h264/ are for the page tv/index.html: more browsers can play them.

The black bars of the video follow the PLUGE signal of ITU-R BT.814-4 (codes 12, 16 and 20 in table 2)
and add finer steps. The layout, the lettering and the texts are ours. License: CC BY-SA 4.0.

Run:    python tools/build_patterns.py            write the pictures and the ZIP
        python tools/build_patterns.py --video    write the videos too
        python tools/build_patterns.py --check    fail if a picture is not up to date
"""
import math
import shutil
import struct
import subprocess
import sys
import zipfile
import zlib
from functools import lru_cache
from pathlib import Path

import qr

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "assets/patterns"
ARCHIVE = "home-cinema-patterns.zip"
W, H = 3840, 2160
SECONDS, TIMES = 60, 3  # one minute is drawn and encoded; the videos for the media player hold it three times


def full(percent):
    """Picture code: 0 % is 0 and 100 % is 255. A picture holds nothing below black."""
    return min(max(math.floor(255 * percent / 100 + 0.5), 0), 255)


def limited(percent):
    """Video code: 0 % is 16 and 100 % is 235."""
    return min(max(math.floor(16 + 219 * percent / 100 + 0.5), 1), 254)


# Lettering ---------------------------------------------------------------------------------------
# Every letter is a set of strokes on a grid: baseline 0, small letters 7 high, capitals 10.
# "L x y x y ..." is a line through the points, "A cx cy rx ry from to" an arc in degrees.

GLYPHS = {
    "a": "A 3 3.5 3 3.5 0 360|L 6 7 6 0", "b": "L 0 10.5 0 0|A 3 3.5 3 3.5 0 360",
    "c": "A 3.1 3.5 3.1 3.5 48 312", "d": "A 3 3.5 3 3.5 0 360|L 6 10.5 6 0",
    "e": "L 0 3.6 6 3.6|A 3 3.5 3 3.5 1 312", "f": "L 1.3 0 1.3 8.4|A 3.3 8.4 2 2.1 180 85|L 0 7 3.2 7",
    "g": "A 3 3.5 3 3.5 0 360|L 6 7 6 -.4|A 3 -.4 3 2.8 0 -145", "h": "L 0 10.5 0 0|A 2.7 4.3 2.7 2.7 180 0|L 5.4 4.3 5.4 0",
    "i": "L 0 7 0 0|L 0 9.7 0 9.8", "j": "L 1.5 7 1.5 -1.4|A 0 -1.4 1.5 1.7 0 -90|L 1.5 9.7 1.5 9.8",
    "k": "L 0 10.5 0 0|L 4.9 7 0 2.6|L 1.9 4.3 5.2 0", "l": "L 0 10.5 0 0",
    "m": "L 0 7 0 0|A 2.2 4.8 2.2 2.2 180 0|L 4.4 4.8 4.4 0|A 6.6 4.8 2.2 2.2 180 0|L 8.8 4.8 8.8 0",
    "n": "L 0 7 0 0|A 2.7 4.3 2.7 2.7 180 0|L 5.4 4.3 5.4 0", "o": "A 3.1 3.5 3.1 3.5 0 360",
    "p": "L 0 7 0 -3.2|A 3 3.5 3 3.5 0 360", "q": "A 3 3.5 3 3.5 0 360|L 6 7 6 -3.2",
    "r": "L 0 7 0 0|A 2.7 4.3 2.7 2.7 180 65", "s": "A 2.4 5.25 2.1 1.75 35 270|A 2.4 1.75 2.4 1.75 90 -145",
    "t": "L 1.3 9.4 1.3 1.9|A 3.1 1.9 1.8 1.9 180 285|L 0 7 3.4 7", "u": "L 0 7 0 2.7|A 2.7 2.7 2.7 2.7 180 360|L 5.4 7 5.4 0",
    "v": "L 0 7 2.8 0 5.6 7", "w": "L 0 7 2.2 0 4.4 7 6.6 0 8.8 7", "x": "L 0 7 5.2 0|L 5.2 7 0 0",
    "y": "L 0 7 2.8 0|L 5.6 7 1.7 -2.8", "z": "L 0 7 4.9 7 0 0 4.9 0",
    "A": "L 0 0 3.7 10 7.4 0|L 1.3 3.4 6.1 3.4", "B": "L 3 5.2 0 5.2 0 10 3 10|A 3 7.6 2.3 2.4 90 -90|L 0 5.2 0 0 3.2 0|A 3.2 2.6 2.7 2.6 90 -90",
    "C": "A 4.7 5 4.7 5 47 313", "D": "L 2.4 0 0 0 0 10 2.4 10|A 2.4 5 4.9 5 90 -90", "E": "L 5.4 0 0 0 0 10 5.4 10|L 0 5.2 4.8 5.2",
    "F": "L 0 0 0 10 5.2 10|L 0 5 4.6 5", "G": "A 4.7 5 4.7 5 47 345|L 5.2 4.6 9.3 4.6", "H": "L 0 0 0 10|L 6.8 0 6.8 10|L 0 5.2 6.8 5.2",
    "I": "L 0 0 0 10", "J": "L 4 10 4 2.6|A 2 2.6 2 2.6 0 -160", "K": "L 0 0 0 10|L 6 10 0 3.8|L 2.2 6 6.4 0", "L": "L 0 10 0 0 5 0",
    "M": "L 0 0 0 10 4.2 2.6 8.4 10 8.4 0", "N": "L 0 0 0 10 6.8 0 6.8 10", "O": "A 4.7 5 4.7 5 0 360",
    "P": "L 0 0 0 10 3 10|A 3 7.4 2.6 2.6 90 -90|L 3 4.8 0 4.8", "Q": "A 4.7 5 4.7 5 0 360|L 5.8 2.6 9 -.6",
    "R": "L 0 0 0 10 3 10|A 3 7.5 2.5 2.5 90 -90|L 3 5 0 5|L 2.6 5 6 0", "S": "A 2.9 7.55 2.6 2.45 35 270|A 2.9 2.55 2.9 2.55 90 -150",
    "T": "L 0 10 6.8 10|L 3.4 10 3.4 0", "U": "L 0 10 0 3.2|A 3.2 3.2 3.2 3.2 180 360|L 6.4 3.2 6.4 10", "V": "L 0 10 3.7 0 7.4 10",
    "W": "L 0 10 2.7 0 5.4 10 8.1 0 10.8 10", "X": "L 0 10 6.4 0|L 6.4 10 0 0", "Y": "L 0 10 3.4 4.8 6.8 10|L 3.4 4.8 3.4 0", "Z": "L 0 10 6 10 0 0 6 0",
    "0": "A 2.9 5 2.9 5 0 360", "1": "L 0 7.9 2.4 10 2.4 0", "2": "A 2.7 7.25 2.7 2.75 165 -38|L 4.83 5.56 0 0 5.6 0",
    "3": "A 2.6 7.6 2.4 2.4 150 -90|A 2.6 2.6 2.8 2.6 90 -150", "4": "L 4.3 0 4.3 10 0 2.9 6 2.9",
    "5": "L 5.1 10 .9 10 .5 5.4|A 2.7 3.3 2.8 3.3 140 -145", "6": "A 2.8 3.2 2.8 3.2 0 360|A 6 3.2 6 6.9 180 110",
    "7": "L 0 10 5.6 10 1.8 0", "8": "A 2.8 7.6 2.4 2.4 0 360|A 2.8 2.6 2.8 2.6 0 360", "9": "A 2.8 6.8 2.8 3.2 0 360|A -.4 6.8 6 6.9 0 -70",
    "%": "A 1.8 7.8 1.8 2.2 0 360|A 7 2.2 1.8 2.2 0 360|L 7.2 10 1.6 0", ".": "L 0 .1 0 0", ",": "L .5 .2 0 -1.8",
    ":": "L 0 .1 0 0|L 0 5.6 0 5.7", ";": "L .5 .2 0 -1.8|L .5 5.6 .5 5.7", "+": "L 0 4.6 5 4.6|L 2.5 7.1 2.5 2.1", "\u2212": "L 0 4.6 5 4.6",
    "-": "L 0 3.8 2.8 3.8", "(": "A 5.6 3.8 5.6 7.4 138 222", ")": "A -4.2 3.8 5.6 7.4 42 -42", "/": "L 0 -1 4 11", "'": "L 0 10.4 0 8.2",
    "=": "L 0 6 5 6|L 0 3.2 5 3.2", "\u00d7": "L 0 6.8 4.4 2.4|L 4.4 6.8 0 2.4", "\u00b7": "L 0 4 0 4.1",
}
for letter, base, middle in (("\u00e0", "a", 3), ("\u00e8", "e", 3), ("\u00ec", "\u0131", 0), ("\u00f2", "o", 3.1), ("\u00f9", "u", 2.7)):
    GLYPHS[letter] = (GLYPHS["i"].split("|")[0] if base == "\u0131" else GLYPHS[base]) + f"|L {middle - 1.4} 10.4 {middle + .5} 8.9"
GLYPHS["\u00e9"] = GLYPHS["e"] + "|L 4.4 10.4 2.5 8.9"
GLYPHS["\u00c8"] = GLYPHS["E"] + "|L 1.6 13.2 3.5 11.7"
GLYPHS["?"] = "A 2.6 7.6 2.5 2.4 165 -60|L 3.85 5.52 2.6 4.3 2.6 2.9|L 2.6 .1 2.6 0"
GAP, SPACE, STROKE = 2.0, 3.8, 1.05  # between letters, width of a space, thickness of the strokes


def strokes(char):
    """The letter as a list of straight pieces."""
    pieces = []
    for part in GLYPHS[char].split("|"):
        kind, *n = part.split()
        n = [float(v) for v in n]
        if kind == "L":
            points = list(zip(n[::2], n[1::2]))
        else:
            cx, cy, rx, ry, a, b = n
            steps = max(2, math.ceil(abs(b - a) / 7))
            points = [(cx + rx * math.cos(math.radians(a + (b - a) * i / steps)),
                       cy + ry * math.sin(math.radians(a + (b - a) * i / steps))) for i in range(steps + 1)]
        pieces += list(zip(points, points[1:]))
    return pieces


def extent(char):
    xs = [p[0] for piece in strokes(char) for p in piece]
    air = 0.6 if char in ".:" else 0  # a dot has no width: keep it clear of the figures beside it
    return min(xs) - air, max(xs) + air


@lru_cache(maxsize=None)
def glyph(char, size):
    """(left, top, rows) of the letter; each value is how much of the pixel the ink covers, 0 to 1."""
    unit, half = size / 10, STROKE * size / 20
    pieces = [(x0 * unit, -y0 * unit, x1 * unit, -y1 * unit) for (x0, y0), (x1, y1) in strokes(char)]
    left = math.floor(min(min(p[0], p[2]) for p in pieces) - half) - 1
    right = math.ceil(max(max(p[0], p[2]) for p in pieces) + half) + 1
    top = math.floor(min(min(p[1], p[3]) for p in pieces) - half) - 1
    bottom = math.ceil(max(max(p[1], p[3]) for p in pieces) + half) + 1
    rows = [[0.0] * (right - left) for _ in range(bottom - top)]
    for x0, y0, x1, y1 in pieces:
        dx, dy = x1 - x0, y1 - y0
        length = dx * dx + dy * dy
        for y in range(math.floor(min(y0, y1) - half) - 1, math.ceil(max(y0, y1) + half) + 1):
            for x in range(math.floor(min(x0, x1) - half) - 1, math.ceil(max(x0, x1) + half) + 1):
                px, py = x + 0.5 - x0, y + 0.5 - y0
                t = min(max((px * dx + py * dy) / length, 0), 1) if length else 0
                ink = min(max(half + 0.5 - math.hypot(px - t * dx, py - t * dy), 0), 1)
                if ink > rows[y - top][x - left]:
                    rows[y - top][x - left] = ink
    return left, top, rows


def text_width(string, size):
    total = 0
    for char in string:
        if char == " ":
            total += SPACE
        else:
            low, high = extent(char)
            total += high - low + GAP
    return (total - GAP) * size / 10


# Drawing -----------------------------------------------------------------------------------------

class Canvas:
    """A 3840 x 2160 gray picture. Levels are given in percent and stored as codes."""

    def __init__(self, code, background=0):
        self.code = code
        self.rows = [bytearray([code(background)]) * W for _ in range(H)]

    def rect(self, x, y, w, h, percent):
        line = bytes([self.code(percent)]) * w
        for row in self.rows[y:y + h]:
            row[x:x + w] = line

    def frame(self, x, y, w, h, percent, thick=1):
        for args in ((x, y, w, thick), (x, y + h - thick, w, thick), (x, y, thick, h), (x + w - thick, y, thick, h)):
            self.rect(*args, percent)

    def blend(self, x, y, ink, percent):
        old = self.rows[y][x]
        self.rows[y][x] = round(old + (self.code(percent) - old) * ink)

    def text(self, x, y, string, size, percent, anchor="start"):
        """Letters `size` pixels tall (capitals), standing on y."""
        x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * text_width(string, size)
        for char in string:
            if char == " ":
                x += SPACE * size / 10
                continue
            low, high = extent(char)
            left, top, rows = glyph(char, size)
            ox = round(x - low * size / 10) + left
            for dy, row in enumerate(rows):
                for dx, ink in enumerate(row):
                    if ink:
                        self.blend(ox + dx, y + top + dy, ink, percent)
            x += (high - low + GAP) * size / 10

    def ring(self, cx, cy, radius, thick, percent):
        """A circle outline, centered on the corner between pixels (cx, cy)."""
        outer = radius + thick / 2 + 1
        inner = max(radius - thick / 2 - 1, 0)
        for y in range(math.floor(cy - outer), math.ceil(cy + outer)):
            dy = y + 0.5 - cy
            if abs(dy) >= outer:
                continue
            far = math.ceil(math.sqrt(outer**2 - dy**2)) + 1
            near = math.floor(math.sqrt(inner**2 - dy**2)) - 1 if abs(dy) < inner else 0
            for d in range(max(near, 0), far):
                ink = min(max(thick / 2 + 0.5 - abs(math.hypot(d + 0.5, dy) - radius), 0), 1)
                if ink:
                    self.blend(cx + d, y, ink, percent)
                    self.blend(cx - 1 - d, y, ink, percent)

    def png(self):
        def chunk(kind, data):
            return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
        raw = b"".join(b"\0" + row for row in self.rows)
        return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 0, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


# The patterns ------------------------------------------------------------------------------------

EDGE = 240  # everything that must be read stays inside the 5 % overscan lines
BLACK_BARS = (1, 2, 3, 4, 5)
BELOW_BLACK = (-2, -1)
WHITE_BARS = (95, 96, 97, 98, 99)
OVERSCAN = (1, 2.5, 5)
LINES = (1, 2, 3)  # widths in pixels
DARK, LIGHT = 25, 75  # not black and white: a halo needs room to show on both sides
FILM_SHAPES = {"1.85:1": (W, 2076), "2.39:1": (W, 1606), "4:3": (2880, H)}


def signed(percent):
    return f"\u2212{-percent} %" if percent < 0 else f"{percent} %"


TITLES = {"1-black-level": "Black level", "2-white-level": "White level", "3-sharpness": "Sharpness and edges", "4-gray-steps": "Gray steps", "5-shape": "Shape"}
ROWS_TOP, ROW, ROWS_LEFT = 1668, 118, 550          # rows of text at the bottom: first baseline, distance, start after the label
MODULE, QR_SIDE, QR_TOP = 12, 12 * (qr.SIDE + 8), 1592  # the QR code in the bottom right corner, with its light border of four modules


def address(name):
    return f"https://nunziolangiulli.github.io/home-cinema-guide/t/#1-{name[0]}"


def words(c, name, rows, level):
    """Number and name of the pattern at the top; at the bottom up to four rows, each with a label, and the QR code of its explanation."""
    title(c, name, level)
    for i, (label, row) in enumerate(rows):
        assert text_width(row, 62) <= W - EDGE - QR_SIDE - 60 - ROWS_LEFT, ("too long for the screen", row)
        c.text(EDGE, ROWS_TOP + i * ROW, label, 48, level)
        c.text(ROWS_LEFT, ROWS_TOP + i * ROW, row, 62, level)
    code_at(c, address(name), W - EDGE - QR_SIDE, QR_TOP, MODULE, level)


def title(c, name, level):
    c.text(EDGE, 240, f"1.{name[0]}", 76, level)
    c.text(EDGE + text_width(f"1.{name[0]}", 76) + 60, 240, TITLES[name], 56, level)
    c.text(W - EDGE, 240, "Home Cinema", 42, level, "end")


def code_at(c, text, x, y, module, level, dark=0):
    c.rect(x, y, module * (qr.SIDE + 8), module * (qr.SIDE + 8), level)
    for r, row in enumerate(qr.code(text)):
        for k, on in enumerate(row):
            if on:
                c.rect(x + (4 + k) * module, y + (4 + r) * module, module, module, dark)


def bars(c, levels, y, h, width, gap, show, label_level, label=str):
    """Equal bars in a row, centered, each with its level written underneath.

    In the videos the edges sit on multiples of 32 pixels, the blocks of HEVC, so that the bars come out exact.
    """
    x = (W - len(levels) * width - (len(levels) - 1) * gap) // 2
    places = {}
    for level in levels:
        places[level] = (x, y, width, h)
        if show:
            c.rect(x, y, width, h, level)
        c.text(x + width // 2, y + h + 90, label(level), 44, label_level, "middle")
        x += width + gap
    return places


def black_level(code, show=True):
    c = Canvas(code)
    if code is limited:
        bars(c, BELOW_BLACK + BLACK_BARS, 576, 864, 320, 128, show, 32, signed)
        rows = (("LOOK", "In a dark room, at the bars. They go out every four seconds."),
                ("GOOD", "You see 2 % and every bar to its right. \u22122 and \u22121 never show."),
                ("IF NOT", "\u22122 or \u22121 show: lower Brightness (or Black level)."),
                ("", "2 % is missing: raise it. 1 % may stay invisible."))
    else:
        bars(c, BLACK_BARS, 576, 864, 384, 160, show, 32, signed)
        rows = (("LOOK", "In a dark room, at the bars."),
                ("GOOD", "You can just see 2 %, and every bar to its right."),
                ("IF NOT", "Lower Brightness (or Black level) until 2 % goes out,"),
                ("", "then raise it until it just shows. 1 % may stay invisible."))
    words(c, "1-black-level", rows, 32)
    return c


def white_level(code, show=True):
    c = Canvas(code)
    c.rect(768, 416, 2304, 1088, 100)
    bars(c, WHITE_BARS, 576, 704, 320, 96, show, 40, signed)
    words(c, "2-white-level", (("LOOK", "At the bars in the white box."),
                               ("GOOD", "You see every bar up to 98 %."),
                               ("IF NOT", "One melts into the white: lower Contrast."),
                               ("NORMAL", "99 % is hard to see, even on a good TV.")), 45)
    return c


def sharpness(code, show=True):
    c = Canvas(code, 50)
    for part in OVERSCAN:
        dx, dy = round(W * part / 100), round(H * part / 100)
        c.frame(dx, dy, W - 2 * dx, H - 2 * dy, 80, 2)
        c.text(dx + 12, 1091, f"{part:g} %", 22, 85)
        c.text(W - dx - 12, 1091, f"{part:g} %", 22, 85, "end")
    c.frame(0, 0, W, H, 100)
    size, step, x0, y0 = 384, 464, 330, 440
    for i, n in enumerate(LINES):  # columns of lines n pixels wide, upright above and level below
        x = x0 + i * step
        line = bytes(c.code(DARK if (p // n) % 2 == 0 else LIGHT) for p in range(size))
        for y in range(size):
            c.rows[y0 + y][x:x + size] = line
            c.rows[y0 + step + y][x:x + size] = bytes([line[y]]) * size
        c.text(x + size // 2, y0 + step + size + 70, f"{n} px", 36, 95, "middle")
    x1 = x0 + 3 * step + 230
    c.rect(x1, y0, size, size, DARK)
    c.rect(x1 + step, y0, size, size, LIGHT)
    c.ring(x1 + 2 * step + size // 2, y0 + size // 2, size // 2 - 6, 6, DARK)
    c.ring(x1 + 2 * step + size // 2, y0 + size // 2, size // 2 - 70, 6, LIGHT)
    for k, level in enumerate((DARK, LIGHT)):
        x = x1 + k * step + 24
        for n in (1, 2, 4, 8, 16):
            c.rect(x, y0 + step, n, size, level)
            x += n + 76
    for k, level in enumerate((DARK, LIGHT)):
        y = y0 + step + 12 + k * 200
        for n in (2, 4, 8):
            c.rect(x1 + 2 * step, y, size, n, level)
            y += n + 52
    c.text(x0, y0 - 40, "Detail", 36, 95)
    c.text(x1, y0 - 40, "Halos", 36, 95)
    words(c, "3-sharpness", (("LOOK", "Go close. At the edges of the shapes, then of the screen."),
                             ("GOOD", "No halos. The 1 px lines are separate lines."),
                             ("IF NOT", "Halos: lower Sharpness. Stop before the 1 px lines turn gray."),
                             ("", "A white line is missing on a side: picture size on Just Scan.")), 95)
    return c


def gray_steps(code, show=True):
    c = Canvas(code)
    width = W - 2 * EDGE
    edges = [EDGE + round(width * i / 11) for i in range(12)]
    for i in range(11):
        c.rect(edges[i], 380, edges[i + 1] - edges[i], 400, 10 * i)
        c.text((edges[i] + edges[i + 1]) // 2, 836, f"{10 * i}", 32, 45, "middle")
    for y, top in ((920, 100), (1240, 25)):
        line = bytes(c.code(top * x / (width - 1)) for x in range(width))
        for row in c.rows[y:y + 210]:
            row[EDGE:EDGE + width] = line
        for i in range(6):
            x = EDGE + round((width - 1) * i / 5)
            c.rect(min(x, EDGE + width - 3), y + 218, 3, 14, 45)
            c.text(x, y + 276, f"{top * i // 5} %", 32, 45, {0: "start", 5: "end"}.get(i, "middle"))
    words(c, "4-gray-steps", (("LOOK", "At the eleven steps, then at the two ramps."),
                              ("GOOD", "No two steps are alike, and all are gray, without any color."),
                              ("IF NOT", "A tint: set the color temperature to Warm."),
                              ("", "Jumps in the ramps: turn off the picture enhancers.")), 45)
    return c


def aspect_ratio(code, show=True):
    c = Canvas(code, 12)
    for i in range(1, 16):
        c.rect(240 * i - 1, 0, 2, H, 28)
    for i in range(1, 9):
        c.rect(0, 240 * i - 1, W, 2, 28)
    c.frame(0, 0, W, H, 100, 2)
    for name, (w, h) in FILM_SHAPES.items():
        x, y = (W - w) // 2, (H - h) // 2
        for args in (((0, y, W, 4), (0, y + h - 4, W, 4)) if w == W else ((x, 0, 4, H), (x + w - 4, 0, 4, H))):
            c.rect(*args, 65)
    for y in range(-718, 718):  # no grid inside the circle, where the text goes
        half = int(math.sqrt(718**2 - (y + 0.5)**2))
        c.rect(W // 2 - half, H // 2 + y, 2 * half, 1, 12)
    c.ring(W // 2, H // 2, 720, 8, 80)
    c.rect(W // 2 - 60, H // 2 - 2, 120, 4, 80)
    c.rect(W // 2 - 2, H // 2 - 60, 4, 120, 80)
    c.text(520, 281 + 56, "2.39:1", 36, 80)  # each name under its line, clear of the grid
    c.text(520, 30 + 72, "1.85:1", 36, 80)
    c.text(W - 520, 281 + 56, "4:3", 36, 80, "end")
    c.text(W // 2, 560, "1.5   Shape", 60, 80, "middle")
    for i, line in enumerate(("The circle must be round:", "as tall as it is wide.", "If not, change the picture size", "(Just Scan, Original or 16:9).")):
        c.text(W // 2, 690 + 84 * i, line, 54, 80, "middle")
    code_at(c, address("5-shape"), W // 2 - 5 * (qr.SIDE + 8), 1290, 10, 80, 12)
    return c


PATTERNS = {"1-black-level": black_level, "2-white-level": white_level, "3-sharpness": sharpness,
            "4-gray-steps": gray_steps, "5-shape": aspect_ratio}
BLINK = {"1-black-level", "2-white-level"}  # in the videos their bars show for three seconds and hide for one

READ_ME = """HOME CINEMA - TEST PATTERNS
https://nunziolangiulli.github.io/home-cinema-guide/

ENGLISH
Copy the files to a USB stick (FAT32 or exFAT), plug it into the TV and open its media player.
Use the .mp4 videos first. Use the .png pictures only if the TV does not play the videos.
Set the picture mode first (Filmmaker Mode or Cinema) and adjust while a pattern is on the screen.
Order: 1 black level, 2 white level, 3 sharpness, then 4 and 5 to check.
How to read them: scan the QR code on the screen, or open the page Test files of the site.

ITALIANO
Copia i file su una chiavetta USB (FAT32 o exFAT), inseriscila nella TV e apri il lettore multimediale.
Usa prima i video .mp4. Usa le immagini .png solo se la TV non riproduce i video.
Scegli prima la modalita' immagine (Filmmaker Mode o Cinema) e regola con il pattern sullo schermo.
Ordine: 1 livello del nero, 2 livello del bianco, 3 nitidezza, poi 4 e 5 per controllare.
Come leggerli: inquadra il codice QR sullo schermo, o apri la pagina File di prova del sito.

License / Licenza: CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/
"""


# Files -------------------------------------------------------------------------------------------

def decode(data):
    """The rows of one of our own PNG files (8-bit gray, no filter)."""
    pos, body, size = 8, b"", None
    while pos < len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        if kind == b"IHDR":
            size = struct.unpack(">IIBBBBB", data[pos + 8:pos + 21])
        elif kind == b"IDAT":
            body += data[pos + 8:pos + 8 + length]
        pos += 12 + length
    raw, step = zlib.decompress(body), size[0] + 1
    if size[2:] != (8, 0, 0, 0, 0) or any(raw[::step]):
        raise ValueError("not a file made by this script")
    return [raw[i + 1:i + step] for i in range(0, len(raw), step)]


ENCODERS = {
    "": ["-c:v", "libx265", "-preset", "fast", "-tag:v", "hvc1",
         "-x265-params", "log-level=error:info=0:qp=8:ipratio=1:pbratio=1:bframes=0:keyint=720:min-keyint=24:scenecut=0:sao=0"
         ":deblock=-6,-6:aq-mode=0:cutree=0:psy-rd=0:psy-rdoq=0"
         ":range=limited:colorprim=bt709:transfer=bt709:colormatrix=bt709"],
    "h264": ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "5.1",
             "-x264-params", "qp=6:ipratio=1:bframes=0:keyint=720:min-keyint=24:scenecut=0:no-deblock=1:aq-mode=0:mbtree=0:no-psy=1"],
}


def video(name, draw, kind=""):
    """One minute of the pattern, as HEVC for the media player (three times, without encoding again) or H.264 for the browser. The luma codes go in as they are: no conversion."""
    chroma = bytes([128]) * (W * H // 2)
    on = b"".join(draw(limited).rows) + chroma
    off = b"".join(draw(limited, False).rows) + chroma if name in BLINK else on
    target = FOLDER / kind / f"{name}.mp4"
    target.parent.mkdir(exist_ok=True)
    command = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}",
               "-framerate", "1", "-i", "-",
               # without these tags ffmpeg converts the picture, and the bars below black are lost
               "-vf", "setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
               "-r", "24", *ENCODERS[kind],
               "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               "-fflags", "+bitexact", "-map_metadata", "-1", "-movflags", "+faststart", str(target)]
    process = subprocess.Popen(command, stdin=subprocess.PIPE)
    for second in range(SECONDS):
        process.stdin.write(off if second % 4 == 3 else on)
    process.stdin.close()
    if process.wait():
        raise RuntimeError(f"ffmpeg failed on {name}")
    if not kind:
        lengthen(target)
    print("wrote", target.name, target.stat().st_size // 1024, "KB")


def lengthen(target):
    minute = target.with_name("minute.mp4")
    target.replace(minute)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", str(TIMES - 1), "-i", str(minute), "-c", "copy",
                    "-fflags", "+bitexact", "-map_metadata", "-1", "-movflags", "+faststart", str(target)], check=True)
    minute.unlink()


def archive():
    """Everything in one download. Fixed dates, so the same files give the same ZIP."""
    with zipfile.ZipFile(FOLDER / ARCHIVE, "w", zipfile.ZIP_DEFLATED) as z:
        items = [("READ-ME.txt", READ_ME.replace("\n", "\r\n").encode("utf-8"))]
        items += [(p.name, p.read_bytes()) for p in sorted(FOLDER.glob("*.mp4")) + sorted(FOLDER.glob("*.png"))]
        for name, data in items:
            z.writestr(zipfile.ZipInfo(name, (2026, 12, 30, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)


def main(argv):
    stale = []
    FOLDER.mkdir(parents=True, exist_ok=True)
    for name, draw in PATTERNS.items():
        target, canvas = FOLDER / f"{name}.png", draw(full)
        if target.exists() and decode(target.read_bytes()) == [bytes(r) for r in canvas.rows]:
            continue  # compare pixels: the compressed bytes depend on the zlib version
        stale.append(name)
        if "--check" not in argv:
            target.write_bytes(canvas.png())
            print("wrote", target.name, target.stat().st_size // 1024, "KB")
    if "--check" in argv:
        if stale:
            print("not up to date, run tools/build_patterns.py --video:", ", ".join(stale))
        return 1 if stale else 0
    if "--video" in argv:
        if not shutil.which("ffmpeg"):
            print("ffmpeg not found: the videos were not written")
            return 1
        for name, draw in PATTERNS.items():
            video(name, draw)
            video(name, draw, "h264")
    archive()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
