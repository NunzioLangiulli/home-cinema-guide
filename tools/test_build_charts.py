"""Checks for the charts: the formulas against published values, and the files themselves."""
import re
import unittest
import xml.etree.ElementTree as ET

import build_charts as c
from charts import aspect, audio, calibration, formats, panels, pipeline, players, privacy, room, speakers
from charts import picture as p


class Formulas(unittest.TestCase):
    def test_pq_reference_levels(self):
        # BT.2408 table 1: 203 nits is 58 % PQ, an 18 % gray card at 26 nits is 38 %
        self.assertEqual(round(100 * p.pq_signal(203)), 58)
        self.assertEqual(round(100 * p.pq_signal(26)), 38)
        self.assertAlmostEqual(p.pq_signal(10000), 1)

    def test_pq_round_trip(self):
        for nits in (0.1, 1, 100, 1000, 4000):
            self.assertAlmostEqual(p.pq_nits(p.pq_signal(nits)) / nits, 1, places=6)

    def test_roll_off(self):
        self.assertAlmostEqual(p.roll_off(100, 4000, 800), 100, places=6)   # below the knee: exact
        self.assertAlmostEqual(p.roll_off(4000, 4000, 800), 800, places=6)  # film peak: TV peak
        values = [p.roll_off(n, 4000, 800) for n in range(10, 4001, 10)]
        self.assertEqual(values, sorted(values))                            # never folds back

    def test_numbers_quoted_in_the_pages(self):
        self.assertEqual([round(p.gamut_share(g)) for g in ("Rec.709", "P3", "Rec.2020")], [34, 45, 63])
        self.assertEqual([round(100 * p.pq_signal(n)) for n in (100, 1000, 4000)], [51, 75, 90])
        self.assertEqual(round(p.roll_off(800, 4000, 800), -1), 630)
        for signal, low, high in ((0.1, 0.40, 0.63), (0.2, 2.1, 2.9)):
            self.assertAlmostEqual(p.gamma_nits(signal, 2.4), low, places=1)
            self.assertAlmostEqual(p.gamma_nits(signal, 2.2), high, places=1)

    def test_cadences_last_a_quarter_of_a_second(self):
        for name, repeats, refresh in p.CADENCES[:3]:
            self.assertAlmostEqual(sum(repeats) * refresh, 250, places=6, msg=name[0])


class NumbersInTheFigures(unittest.TestCase):
    def test_motion_methods(self):
        self.assertEqual([round(d * 60 / 1000) for _, d, _ in p.held(24, 60)], [3, 2, 3, 2, 2])
        self.assertEqual([round(d * 60 / 1000) for _, d, _ in p.held(25, 60)], [3, 2, 3, 2, 2])
        self.assertEqual({round(d, 1) for _, d, _ in p.held(24, 120)[:-1]}, {41.7})
        self.assertEqual([round(d * 50 / 1000) for _, d, _ in p.held(24, 50, 1000)].count(3), 2)
        for name, pieces in p.motion_rows():
            self.assertAlmostEqual(sum(piece[1] for piece in pieces), 200, 6, name)
            self.assertAlmostEqual(pieces[-1][0] + pieces[-1][1], 200, 6, name)

    def test_pipeline(self):
        f = pipeline
        self.assertEqual((round(f.MASTER), round(f.MASTER / f.DCP)), (7644, 31))
        self.assertEqual([round(f.MASTER / v) for v in (12, 26)], [637, 294])
        self.assertEqual([f.code(s, b) for b in (8, 10) for s in (0, 1)], [16, 235, 64, 940])
        self.assertEqual((len(f.bands(8)), len(f.bands(10))), (12, 45))
        self.assertEqual([round(100 * f.values_per_pixel(*s) / 3) for s in f.SCHEMES.values()], [100, 67, 50])
        self.assertEqual((round(f.median(f.UHD_DISCS)), round(f.median(f.HD_DISCS))), (78, 35))
        self.assertEqual([round(f.step_in_light(.05, b)) for b in (8, 10)], [23, 6])

    def test_formats(self):
        self.assertEqual([round(100 * v) for _, v in formats.SAVINGS], [100, 41, 34, 24])  # quoted in wiki/13
        for _, _, items in formats.LANES:
            years = [y for y, _ in items]
            self.assertEqual(years, sorted(years))
            self.assertTrue(formats.FIRST < years[0] and years[-1] < formats.LAST)

    def test_aspect(self):
        f = aspect
        self.assertEqual([round(100 * f.share_used(r)) for r in f.SHAPES], [75, 96, 89, 81, 74, 64])
        self.assertEqual(round(100 * f.lost_by_zoom(2.39)), 26)
        self.assertEqual([round(f.area_vs_academy(n), 1) for n in ("scope", "vistavision", "65", "imax")],
                         [1.2, 2.7, 3.4, 10.3])
        self.assertEqual(round(f.SQUEEZE * f.SCOPE_PRINT[0] / f.SCOPE_PRINT[1], 2), 2.39)
        self.assertEqual([round(100 * f.extra_picture(r)) for r in (1.90, f.TV, 1.43)], [26, 34, 67])

    def test_audio(self):
        f = audio
        self.assertAlmostEqual(f.pcm_mbps(8, 24, 192000), 36.864)
        self.assertAlmostEqual(f.pcm_mbps(8, 24, 48000), 9.216)
        self.assertEqual(f.level_film(-23, f.FILM_OVERALL), (-23, -35))
        self.assertEqual(f.level_film(-27, f.FILM_DIALOGUE), (-15, -27))

    def test_speakers(self):
        f = speakers
        self.assertEqual((round(f.bounce()[0]), round(f.bounce()[1], 1)), (41, 4.0))
        for name in f.LAYOUTS:    # the name counts the speakers, and every speaker stands inside the example room
            spots, parts = f.spots(name), [int(n) for n in name.split(".")]
            self.assertEqual(sum(1 for s in spots if s[0]), parts[0], name)
            self.assertEqual(sum(1 for s in spots if not s[0]), parts[2] if len(parts) > 2 else 0, name)
            for label, x, y, z in spots:
                self.assertLess(abs(x), f.ROOM[0] / 2, name)
                self.assertTrue(0 < y + f.DISTANCE + .25 < f.ROOM[1], (name, label))

    def test_privacy(self):
        f = privacy
        for scene, kb in ((("LG", "UK", "antenna"), 4759.7), (("Samsung", "UK", "antenna"), 750.1),
                          (("Samsung", "UK", "hdmi"), 387.4), (("Samsung", "US", "free"), 414.0)):
            self.assertAlmostEqual(f.total(*scene), kb, places=1)
        self.assertAlmostEqual(f.longest(), 4948.3)
        self.assertEqual(f.whole_kb(f.total("LG", "UK", "hdmi")), "4,297")

    def test_calibration(self):
        f = calibration
        self.assertEqual([f.visible(s) for s in (-3, 0, 3)], [[4, 5], [1, 2, 3, 4, 5], list(f.BARS)])
        row = f.sharpened(f.EDGE, 1.0)
        self.assertEqual((round(min(row)), round(max(row))), (8, 92))
        self.assertEqual([round(f.light_change(s, offset=f.OFFSET), 1) for s in (.10, 1)], [25.7, 2.4])
        self.assertEqual([round(f.light_change(s, gain=f.GAIN), 1) for s in (.10, 1)], [4.9, 4.9])

    def test_panels(self):
        f = panels
        self.assertEqual([round(f.contrast(k, lux)) for k, lux in (("WOLED", 100), ("QD-OLED", 1000), ("LCD", 100))],
                         [5715, 83, 2637])
        for zones in f.ZONE_COLUMNS:
            self.assertAlmostEqual(f.halo(0, zones), 0.2)
        self.assertAlmostEqual(f.halo(20, 1530), 0.076, places=3)
        self.assertLess(f.halo(20, 20736), 1e-6)

    def test_room(self):
        f = room
        self.assertEqual([round(f.distance_for_angle(65, a), 2) for a in (40, 30)], [1.98, 2.69])
        self.assertEqual([round(f.distance_for_ppd(s, 60), 1) for s in (55, 65, 75)], [2.2, 2.6, 3.0])
        self.assertEqual([round(f.distance_for_ppd(s, 94), 1) for s in (55, 65, 75)], [3.4, 4.0, 4.7])
        self.assertEqual([round(f.distance_for_ppd(65, 60, c) / f.height(65), 1) for c in (1920, 3840)], [3.2, 1.6])
        self.assertEqual(round(f.wall_lux(5, 0.8)), 20)
        cinema = [s for s in (43, 50, 55, 65, 75, 85, 98)
                  if f.distance_for_angle(s, 40) <= f.MEDIAN_SEAT <= f.distance_for_angle(s, 30)]
        self.assertEqual(cinema, [65, 75, 85])  # the title of tv-distance

    def test_players(self):
        f = players
        self.assertEqual([round(f.hdmi_gbps(hz), 2) for hz in (24, 30, 50, 60)], [8.91, 8.91, 17.82, 17.82])
        self.assertEqual(round(f.hdmi_gbps(24, 10, "4:4:4"), 2), 11.14)
        self.assertGreater(f.hdmi_gbps(60, 10, "4:4:4"), f.CABLES["Premium High Speed"])


class Files(unittest.TestCase):
    def test_white_text_is_readable_on_blue(self):
        # WCAG 2: at least 4.5 to 1, in light and in dark mode; the site's stylesheet must use the same blue
        def luminance(color):
            parts = [int(color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
            r, g, b = (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in parts)
            return .2126 * r + .7152 * g + .0722 * b
        blues = re.findall(r"--c-1: ?#(\w{6})", c.kit.STYLE)
        self.assertEqual(len(blues), 2)
        for blue in blues:
            self.assertGreaterEqual(1.05 / (luminance(blue) + .05), 4.5, blue)
        self.assertEqual(re.findall(r"--c-1: ?#(\w{6})", (c.ROOT / "assets/stylesheets/extra.css").read_text(encoding="utf-8")), blues)

    def test_valid_svg_without_missing_classes(self):
        for path, svg in c.outputs().items():
            root = ET.fromstring(svg)
            self.assertTrue(root.get("aria-label"), path)
            used = {k for e in root.iter() for k in (e.get("class") or "").split()} - {"hc-chart"}
            for name in used:
                self.assertRegex(svg, rf"\.{name}\b", f"{path}: class {name} has no style")

    def test_committed_files_are_up_to_date(self):
        self.assertEqual(c.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
