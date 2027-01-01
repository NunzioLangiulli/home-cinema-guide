"""Checks for the test pack: every clip is there, in the right format, explained in both languages, and the ZIP holds them all."""
import hashlib
import itertools
import json
import re
import shutil
import struct
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

import build_test_pack as t
import dolby_vision_curves as curves

PAGE = "wiki/16-test-files.md"


class Clips(unittest.TestCase):
    def test_list_matches_the_folder(self):
        found = {p.relative_to(t.FOLDER).as_posix() for p in t.FOLDER.rglob("*") if p.is_file()} - {t.ARCHIVE}
        self.assertEqual(found, set(t.CLIPS))

    def test_sizes(self):
        sizes = [(t.FOLDER / c).stat().st_size for c in t.CLIPS]
        self.assertGreater(min(sizes), 50_000)
        self.assertLess(max(sizes), 50_000_000)  # GitHub warns above 50 MB
        self.assertLess(sum(sizes), 380_000_000)  # with the ZIP and the heavy clips the site stays below the 1 GB of GitHub Pages

    def test_containers(self):
        for clip in t.CLIPS:
            head = (t.FOLDER / clip).read_bytes()[:4096]
            kind = clip.rsplit(".", 1)[1]
            if kind == "mp4":
                self.assertEqual(head[4:8], b"ftyp", clip)
                self.assertTrue(b"moov" in head, clip)  # the index comes first, so players can start at once
            else:
                self.assertTrue(head.startswith({"mkv": b"\x1aE\xdf\xa3", "webm": b"\x1aE\xdf\xa3", "mpg": b"\x00\x00\x01\xba"}[kind]), clip)

    def test_codes_in_the_files(self):
        for clip, code in (("2-hdr/dolby-vision-5-colors.mp4", b"dvh1"), ("2-hdr/dolby-vision-8.1-a-b.mp4", b"hvc1"), ("0-start-here/02-hdr10-levels.mp4", b"hvc1"),
                           ("3-codecs/av1-10bit-4k24.mp4", b"av01"), ("3-codecs/vvc-4k24.mp4", b"vvc1"), ("3-codecs/h264-4k24.mp4", b"avc1"),
                           ("3-codecs/vp9-4k30.webm", b"V_VP9"), ("6-sound/dolby-digital-5.1.mp4", b"ac-3"), ("0-start-here/10a-dolby-digital-plus-5.1.mp4", b"ec-3"),
                           ("6-sound/dolby-truehd-5.1.mkv", b"A_TRUEHD"), ("6-sound/dts-5.1.mkv", b"A_DTS"), ("6-sound/dts-hd-ma-5.1.mkv", b"A_DTS"),
                           ("3-codecs/av1-film-grain-4k24.mp4", b"av01"), ("0-start-here/03-pixel-exact-2160p.mp4", b"avc1"), ("6-sound/flac-5.1.mkv", b"A_FLAC"),
                           ("6-sound/pcm-7.1.mkv", b"A_PCM/INT/LIT")):
            self.assertTrue(code in (t.FOLDER / clip).read_bytes()[:65536], clip)
        for clip in ("2-hdr/dolby-vision-5-colors.mp4", "2-hdr/dolby-vision-8.1-a-b.mp4", "2-hdr/dolby-vision-8.1-hidden-text.mp4"):
            self.assertRegex((t.FOLDER / clip).read_bytes()[:65536], b"dvcC|dvvC", clip)

    def test_hevc_level(self):
        for path in [t.FOLDER / c for c in t.CLIPS if c.endswith(".mp4")] + sorted(t.HEAVY.glob("*.mp4")):
            data = path.read_bytes()[:65536]
            if b"hvcC" in data:
                self.assertLessEqual(data[data.index(b"hvcC") + 16], 153, path.name)  # 5.1, what 4K TVs accept
        self.assertIn(b"\x64\x58\x20\x25", (t.FOLDER / "6-sound/dts-hd-ma-5.1.mkv").read_bytes())  # the lossless part of DTS-HD

    @unittest.skipUnless(shutil.which("ffprobe"), "ffprobe is not installed")
    def test_formats(self):
        for clip in t.CLIPS:
            out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", t.FOLDER / clip], capture_output=True, check=True)
            found = json.loads(out.stdout)
            streams = found["streams"]
            self.assertAlmostEqual(float(found["format"]["duration"]), t.seconds_of(clip), delta=.2, msg=clip)
            video = next(s for s in streams if s["codec_type"] == "video")
            name = t.plain(clip) + Path(clip).suffix
            if clip.startswith("2-") or name in ("hdr10-levels.mp4", "local-dimming-hdr.mp4"):
                self.assertEqual((video["codec_name"], video["width"], video["pix_fmt"]), ("hevc", 3840, "yuv420p10le"), clip)
                if "vision-5" not in name:
                    self.assertEqual(video["color_transfer"], "arib-std-b67" if name.startswith("hlg") else "smpte2084", clip)
            if name in t.CODECS:
                size = 1080 if "1080" in name else 2160
                self.assertEqual((video["height"], "10" in video["pix_fmt"]), (size, t.CODECS[name][3] == 10), clip)
                self.assertEqual(video["r_frame_rate"], f"{t.CODECS[name][2]}/1", clip)
            if clip.startswith("4-") or name in ("noise-reduction-24.mp4", "pan-24.mp4", "pan-25.mp4"):
                rate = re.search(r"-(23\.976|\d\d)(?=\.mp4|-)", name)[1]
                self.assertEqual(video["r_frame_rate"], "24000/1001" if rate == "23.976" else rate + "/1", clip)
            if clip.startswith("0-") and "hdr" not in name:
                self.assertEqual((video["codec_name"], video["pix_fmt"], video["color_transfer"]), ("h264", "yuv420p", "bt709"), clip)
            if name in t.SOUND:
                sound = next(s for s in streams if s["codec_type"] == "audio")
                self.assertEqual((sound["channels"], sound["sample_rate"]), ({"2.0": 2, "5.1": 6, "7.1": 8}[t.SOUND[name][1]], "48000"), clip)


class Motion(unittest.TestCase):
    """The rhythm of each fault, read from the finished file: how long each picture stays on a 60 Hz screen."""

    def test_rhythm_in_the_tables(self):
        def stays(moments):
            pictures = [moments(i) for i in range(720)]
            return [len(list(group)) for _, group in itertools.groupby(pictures)]
        limping, uneven, smooth, blended, lost = (stays(moments) for moments, _ in t.FAULTS)
        self.assertEqual(set(zip(limping[0:-1:2], limping[1::2])), {(3, 2)})
        self.assertEqual(uneven[:5], [3, 2, 3, 2, 2])
        self.assertEqual(set(smooth), {1})
        self.assertEqual(set(blended), {1})
        for i in range(720):  # the two pictures weigh as much as they are near
            self.assertAlmostEqual(sum(moment * share for moment, share in t.FAULTS[3][0](i)), i / 60)
        self.assertEqual([round(t.FAULTS[4][0](i)[0][0] * 30) for i in range(24, 36, 2)], [12, 13, 13, 14, 15, 17])
        self.assertEqual((sorted(set(lost)), lost.count(4)), ([2, 4], 12))

    @unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg is not installed")
    def test_rhythm_in_the_file(self):
        out = subprocess.run(["ffmpeg", "-v", "error", "-t", "60", "-i", t.FOLDER / "4-motion/faults-60.mp4", "-vf",
                              "crop=1920:32:0:600,extractplanes=y,scale=480:1:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
        rows = [out[i:i + 480] for i in range(0, len(out), 480)]
        self.assertEqual(len(rows), 3600)  # the first two faults, 30 seconds each
        moved = [sum(abs(a - b) for a, b in zip(x, y)) > 2000 for x, y in zip(rows, rows[1:])]
        for start, pattern in ((0, [1, 0, 1, 0, 0]), (1800, [1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0])):
            part = [int(m) for m in moved[start:start + 1799]]
            n = len(pattern)
            self.assertTrue(any(part == [pattern[(i + k) % n] for i in range(1799)] for k in range(n)), (start, part[:24]))


class Pan(unittest.TestCase):
    def test_blur_and_wrap(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("numpy is not installed")
        t.setup()
        kr, kb = t.YCC["709"]
        street = t.town()
        line = 16 + 219 * (street[300] @ np.array((kr, 1 - kr - kb, kb), np.float64))
        view = t.pan_maker()
        for start in (0, 1234, 5700):  # the last one runs over the seam
            expected = [line[(start + x + np.arange(6)) % len(line)].mean() for x in range(1920)]
            self.assertLess(np.abs(view(start, 6)[0][300] - expected).max(), .01, start)


class Heavy(unittest.TestCase):
    def test_repeat(self):
        for rate in t.HEAVY_RATES:
            one = (t.HEAVY / f"heavy-{rate}.mp4").read_bytes()
            self.assertAlmostEqual(len(one) * 8 / 1e6, rate, delta=rate * .1)
            long = t.repeat(one, 3)

            def find(data, *path):
                a, b = 0, len(data)
                for kind in path:
                    a, b = next((x, y) for k, x, y in t.boxes(data, a, b) if k == kind)
                return data[a:b]
            self.assertEqual(find(long, b"mdat"), find(one, b"mdat") * 3)
            table = (b"moov", b"trak", b"mdia", b"minf", b"stbl")
            places = struct.unpack(">3I", find(long, *table, b"stco")[8:])
            start = long.index(b"mdat") + 4
            self.assertEqual(places, tuple(start + n * len(find(one, b"mdat")) for n in range(3)))
            self.assertEqual(struct.unpack(">3I", find(long, *table, b"stss")[8:]), (1, 25, 49))
            self.assertEqual(struct.unpack(">2I", find(long, *table, b"stts")[4:12]), (1, 72))
            old, new = find(one, *table, b"stsz"), find(long, *table, b"stsz")
            self.assertEqual((new[8:12], new[12:]), (struct.pack(">I", 72), old[12:] * 3))
            for path, at in (((b"moov", b"mvhd"), 16), ((b"moov", b"trak", b"tkhd"), 20), ((b"moov", b"trak", b"mdia", b"mdhd"), 16),
                             ((b"moov", b"trak", b"edts", b"elst"), 8)):
                before, after = (struct.unpack_from(">I", find(d, *path), at)[0] for d in (one, long))
                self.assertEqual(after, before * 3, path)

    def test_page_links(self):
        for page in (PAGE, "it/" + PAGE):
            text = (t.ROOT / page).read_text(encoding="utf-8")
            for rate in t.HEAVY_RATES:
                self.assertTrue(f"assets/test-pack/heavy/hevc-4k24-{rate}mbps.mp4)" in text, (page, rate))


class Curves(unittest.TestCase):
    def test_same_curves_same_bytes(self):
        rpu = (t.RPU5).read_bytes().split(curves.START)[1]
        self.assertEqual(curves.reshape(rpu, curves.NEUTRAL), rpu)
        bent = curves.reshape(rpu, [t.LIGHT_CURVE, t.COLOR_CURVE, [(0, None)]])
        self.assertEqual(hashlib.sha256(bent).hexdigest()[:16], "dd54046d50c7ee7e")  # checked with dovi_tool and libplacebo on 2027-01-01

    def test_hidden_words_carry_the_curves(self):
        """The clips with words and the clips with scenes must not be swapped: only the first ones have a whole film stored without loss."""
        rates = {n: (t.FOLDER / f"2-hdr/{n}.mp4").stat().st_size for n in ("dolby-vision-8.1-hidden-text", "dolby-vision-8.1-a-b")}
        self.assertGreater(rates["dolby-vision-8.1-hidden-text"], rates["dolby-vision-8.1-a-b"] * 1.5)


class Comfort(unittest.TestCase):
    """Long enough to read and to act, and a repeat without a jump."""

    def test_time_to_read(self):
        self.assertEqual({t.plain(c) for c in t.CLIPS} & set(t.SECONDS), set(t.SECONDS))  # no length for a clip that is gone
        for clip in t.CLIPS:
            self.assertGreaterEqual(t.seconds_of(clip), 25, clip)

    def test_loops(self):
        for clip in t.CLIPS:
            name, seconds = t.plain(clip), t.seconds_of(clip)
            cycle = 20 if name.startswith("pan-") else 4 if name.startswith("motion-") else 4.25 if clip.startswith("3-") and "grain" not in name else 1
            self.assertEqual(seconds % cycle, 0, clip)
        self.assertEqual(t.SECONDS["sharp-motion-60"] * 60 % 640, 0)

    def test_ten_steps_in_order(self):
        steps = [c for c in t.CLIPS if c.startswith("0-")]
        self.assertEqual(steps, sorted(steps))
        for clip in steps:
            self.assertIn(f"Step {int(Path(clip).name[:2])} of 10", t.TEXTS[t.plain(clip)][0] if t.plain(clip) in t.TEXTS else "Step 10 of 10", clip)

    def test_short_lines(self):
        for name, (title, english, italian) in t.TEXTS.items():
            self.assertTrue(len(english) <= 2 and len(italian) <= 2, name)
            for line in english + italian:
                self.assertLessEqual(len(line), 100, (name, line))


class Words(unittest.TestCase):
    def test_both_languages(self):
        for clip in t.CLIPS:
            english, italian = t.see(clip)
            self.assertTrue(english and italian and english != italian, clip)

    def test_page_explains_every_clip(self):
        for page, up in ((PAGE, "../"), ("it/" + PAGE, "../../")):
            text = (t.ROOT / page).read_text(encoding="utf-8")
            linked = set(re.findall(r"\]\(" + re.escape(up) + r"assets/test-pack/([^)]+)\)", text))
            self.assertEqual(linked, set(t.CLIPS), page)
            self.assertIn("assets/test-pack/" + t.ARCHIVE, text, page)


class Archive(unittest.TestCase):
    def test_zip(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder, "new", t.ARCHIVE)
            t.archive(target)
            with zipfile.ZipFile(target) as z:
                self.assertIsNone(z.testzip())
                names = z.namelist()
                top = t.TOP + "/"
                self.assertEqual(set(names), {top + "READ-ME.txt"} | {top + c for c in t.CLIPS} | {f"{top}1-basics/{n}.mp4" for n in t.bp.PATTERNS})
                read_me = z.read(top + "READ-ME.txt").decode("utf-8-sig")
                for clip in t.CLIPS:
                    self.assertIn(clip, read_me)
                self.assertEqual(z.read(top + "2-hdr/hlg-levels.mp4"), (t.FOLDER / "2-hdr/hlg-levels.mp4").read_bytes())


if __name__ == "__main__":
    unittest.main()
