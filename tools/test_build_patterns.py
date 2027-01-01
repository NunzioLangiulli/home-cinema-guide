"""Checks for the test patterns: sizes, exact levels, text inside the screen, files up to date."""
import shutil
import struct
import subprocess
import unittest
import zipfile
from itertools import product

import build_patterns as p


def bar_middles(levels, width, gap):
    x = (p.W - len(levels) * width - (len(levels) - 1) * gap) // 2
    return {level: x + i * (width + gap) + width // 2 for i, level in enumerate(levels)}


class Levels(unittest.TestCase):
    def test_codes(self):
        self.assertEqual([p.full(v) for v in (0, 1, 2, 3, 4, 5, 50, 98, 100)], [0, 3, 5, 8, 10, 13, 128, 250, 255])
        self.assertEqual([p.limited(v) for v in (0, 1, 2, 3, 4, 5, 98, 99, 100)], [16, 18, 20, 23, 25, 27, 231, 233, 235])

    def test_video_bars_match_the_standard(self):
        # ITU-R BT.814-4, table 2: 12 below black, 16 black, 20 above black, 235 white
        self.assertEqual([p.limited(v) for v in (-2, 0, 2, 100)], [12, 16, 20, 235])

    def test_black_bars(self):
        for code, levels, width, gap in ((p.full, p.BLACK_BARS, 400, 160), (p.limited, p.BELOW_BLACK + p.BLACK_BARS, 320, 120)):
            row = p.black_level(code).rows[1000]
            for level, x in bar_middles(levels, width, gap).items():
                self.assertEqual(row[x], code(level), level)
                self.assertEqual(row[x + width // 2 + gap // 2], code(0))
            self.assertEqual(set(p.black_level(code, False).rows[1000]), {code(0)})
        self.assertEqual(p.black_level(p.full).rows[0][0], 0)

    def test_white_bars(self):
        for code in (p.full, p.limited):
            row = p.white_level(code).rows[900]
            for level, x in bar_middles(p.WHITE_BARS, 280, 120).items():
                self.assertEqual(row[x], code(level), level)
                self.assertEqual(row[x + 200], code(100))

    def test_sharpness(self):
        rows = p.sharpness(p.full).rows
        dark, light, white = p.full(p.DARK), p.full(p.LIGHT), 255
        self.assertEqual({rows[0][0], rows[0][-1], rows[-1][0], rows[-1][-1], rows[1000][0], rows[1000][-1]}, {white})
        self.assertEqual(rows[1000][1], p.full(50))  # the frame is one pixel wide
        for part in p.OVERSCAN:
            self.assertEqual(rows[300][round(p.W * part / 100)], p.full(80))
        for i, n in enumerate(p.LINES):
            x = 330 + 464 * i
            self.assertEqual(list(rows[600][x:x + 4 * n]), ([dark] * n + [light] * n) * 2)
            self.assertEqual([rows[904 + y][x] for y in range(4 * n)], ([dark] * n + [light] * n) * 2)

    def test_gray_steps(self):
        for code in (p.full, p.limited):
            rows = p.gray_steps(code).rows
            step = (p.W - 2 * p.EDGE) / 11
            self.assertEqual([rows[600][round(p.EDGE + step * (i + .5))] for i in range(11)], [code(10 * i) for i in range(11)])
            for y, top in ((1000, 100), (1400, 25)):
                ramp = list(rows[y][p.EDGE:p.W - p.EDGE])
                self.assertEqual(ramp, sorted(ramp))
                self.assertEqual(set(ramp), set(range(code(0), code(top) + 1)))  # no level is skipped

    def test_circle_is_round_and_centered(self):
        rows = p.aspect_ratio(p.full).rows
        across, down = rows[p.H // 2 + 200], bytes(r[p.W // 2 + 200] for r in rows)
        middle = lambda line: [i for i, v in enumerate(line) if v == p.full(80)]
        a, d = middle(across), middle(down)
        self.assertEqual(max(a) - min(a), max(d) - min(d))
        self.assertEqual(min(a) + max(a), p.W - 1)
        for name, (w, h) in p.FILM_SHAPES.items():
            a, b = (float(v) for v in name.split(":"))
            self.assertAlmostEqual(w / h, a / b, places=2)


class Text(unittest.TestCase):
    def test_everything_readable_stays_inside_five_percent(self):
        inner = (p.W * .05, p.W * .95)

        class Spy(p.Canvas):
            def text(self, x, y, string, size, percent, anchor="start"):
                if size >= 30:
                    left = x - {"start": 0, "middle": .5, "end": 1}[anchor] * p.text_width(string, size)
                    seen.append((string, left >= inner[0] and left + p.text_width(string, size) <= inner[1]
                                 and size + p.H * .05 <= y <= p.H * .95 or string == "1.85:1"))
        real, seen = p.Canvas, []
        p.Canvas = Spy
        try:
            for draw in p.PATTERNS.values():
                for code in (p.full, p.limited):
                    draw(code)
        finally:
            p.Canvas = real
        self.assertGreater(len(seen), 50)
        self.assertEqual([s for s, ok in seen if not ok], [])


class Files(unittest.TestCase):
    def test_pictures(self):
        for name in p.PATTERNS:
            data = (p.FOLDER / f"{name}.png").read_bytes()
            self.assertEqual(struct.unpack(">IIBB", data[16:26]), (3840, 2160, 8, 0))
            self.assertLess(len(data), 200_000)
        self.assertEqual(p.main(["--check"]), 0)

    def test_archive_holds_the_same_files(self):
        with zipfile.ZipFile(p.FOLDER / p.ARCHIVE) as z:
            self.assertEqual(set(z.namelist()), {"READ-ME.txt"} | {n + e for n in p.PATTERNS for e in (".png", ".mp4")})
            for name in z.namelist():
                if name != "READ-ME.txt":
                    self.assertEqual(z.read(name), (p.FOLDER / name).read_bytes(), name)

    def test_videos_are_small(self):
        for name in p.PATTERNS:
            for kind in p.ENCODERS:
                self.assertLess((p.FOLDER / kind / f"{name}.mp4").stat().st_size, 1_000_000 if kind else 2_200_000, name)

    @unittest.skipUnless(shutil.which("ffmpeg"), "needs ffmpeg")
    def test_videos_decode_to_the_right_codes(self):
        for kind, (name, draw), (second, show) in product(p.ENCODERS, p.PATTERNS.items(), ((1, True), (3.5, False))):
            with self.subTest(kind=kind, name=name, second=second):
                raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(second), "-i", str(p.FOLDER / kind / f"{name}.mp4"),
                                      "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"],
                                     capture_output=True, check=True).stdout
                self.assertEqual(len(raw), p.W * p.H * 3 // 2, name)
                self.assertEqual(set(raw[p.W * p.H:]), {128}, f"{name}: not neutral")
                want = b"".join(draw(p.limited, show or name not in p.BLINK).rows)
                errors = [abs(a - b) for a, b in zip(raw, want) if a != b]
                self.assertLess(sum(e > 2 for e in errors) / len(want), 0.0001, name)  # beside letters and thin lines
                self.assertLess(len(errors) / len(want), 0.05, name)
                if name in p.BLINK:  # the bars must be exact; the pixels at their edges may be one code off
                    y = 900 * p.W
                    got, right = raw[y:y + p.W], want[y:y + p.W]
                    for x in range(4, p.W - 4):
                        flat = len(set(right[x - 4:x + 5])) == 1
                        self.assertLessEqual(abs(got[x] - right[x]), 0 if flat else 1, f"{name}, pixel {x}")


if __name__ == "__main__":
    unittest.main()
