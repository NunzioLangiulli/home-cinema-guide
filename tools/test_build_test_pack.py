"""Checks for the test pack: every clip is there, in the right format, explained on the site in both languages, and the ZIP holds them all."""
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
import qr
import test_pack_texts as texts

PAGES = ("0-start-here", "1-basics", "2-hdr", "3-codecs", "4-motion", "5-processing", "6-sound")
BY_NAME = {t.plain(c) + Path(c).suffix: c for c in t.CLIPS}  # hlg-levels.mp4: 2-hdr/10-hlg-levels.mp4


def page(folder, language=""):
    return (t.ROOT / language / "wiki/tests" / f"{folder}.md").read_text(encoding="utf-8")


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
        for clip, code in ((BY_NAME["dolby-vision-5-colors.mp4"], b"dvh1"), (BY_NAME["dolby-vision-8.1-a-b.mp4"], b"hvc1"), (BY_NAME["hdr10-levels.mp4"], b"hvc1"),
                           (BY_NAME["av1-10bit-4k24.mp4"], b"av01"), (BY_NAME["vvc-4k24.mp4"], b"vvc1"), (BY_NAME["h264-4k24.mp4"], b"avc1"),
                           (BY_NAME["vp9-4k30.webm"], b"V_VP9"), (BY_NAME["dolby-digital-5.1.mp4"], b"ac-3"), (BY_NAME["dolby-digital-plus-5.1.mp4"], b"ec-3"),
                           (BY_NAME["dolby-truehd-5.1.mkv"], b"A_TRUEHD"), (BY_NAME["dts-5.1.mkv"], b"A_DTS"), (BY_NAME["dts-hd-ma-5.1.mkv"], b"A_DTS"),
                           (BY_NAME["av1-film-grain-4k24.mp4"], b"av01"), (BY_NAME["pixel-exact-2160p.mp4"], b"avc1"), (BY_NAME["flac-5.1.mkv"], b"A_FLAC"),
                           (BY_NAME["pcm-7.1.mkv"], b"A_PCM/INT/LIT")):
            self.assertTrue(code in (t.FOLDER / clip).read_bytes()[:65536], clip)
        for clip in (BY_NAME["dolby-vision-5-colors.mp4"], BY_NAME["dolby-vision-8.1-a-b.mp4"], BY_NAME["dolby-vision-8.1-hidden-text.mp4"]):
            self.assertRegex((t.FOLDER / clip).read_bytes()[:65536], b"dvcC|dvvC", clip)

    def test_hevc_level(self):
        for path in [t.FOLDER / c for c in t.CLIPS if c.endswith(".mp4")] + sorted(t.HEAVY.glob("*.mp4")):
            data = path.read_bytes()[:65536]
            if b"hvcC" in data:
                self.assertLessEqual(data[data.index(b"hvcC") + 16], 153, path.name)  # 5.1, what 4K TVs accept
        self.assertIn(b"\x64\x58\x20\x25", (t.FOLDER / BY_NAME["dts-hd-ma-5.1.mkv"]).read_bytes())  # the lossless part of DTS-HD

    @unittest.skipUnless(shutil.which("ffprobe"), "ffprobe is not installed")
    def test_formats(self):
        for clip in t.CLIPS:
            out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", t.FOLDER / clip], capture_output=True, check=True)
            found = json.loads(out.stdout)
            streams = found["streams"]
            self.assertAlmostEqual(float(found["format"]["duration"]), t.seconds_of(clip), delta=.2, msg=clip)
            video = next(s for s in streams if s["codec_type"] == "video")
            name = t.plain(clip) + Path(clip).suffix
            if clip.startswith("2-") or name in ("hdr-on.mp4", "local-dimming-hdr.mp4"):
                self.assertEqual((video["codec_name"], video["width"], video["pix_fmt"]), ("hevc", 3840, "yuv420p10le"), clip)
                if "vision-5" not in name:
                    self.assertEqual(video["color_transfer"], "arib-std-b67" if name.startswith("hlg") else "smpte2084", clip)
            if name in t.CODECS:
                size = 1080 if "1080" in name else 2160
                self.assertEqual((video["height"], "10" in video["pix_fmt"]), (size, t.CODECS[name][2] == 10), clip)
                self.assertEqual(video["r_frame_rate"], f"{t.CODECS[name][1]}/1", clip)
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
        out = subprocess.run(["ffmpeg", "-v", "error", "-t", "60", "-i", t.FOLDER / BY_NAME["faults-60.mp4"], "-vf",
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
        for language in ("", "it"):
            for name in t.HEAVY_CLIPS:
                self.assertIn(f"assets/test-pack/heavy/{Path(name).name})", page("3-codecs", language))


class Curves(unittest.TestCase):
    def test_same_curves_same_bytes(self):
        rpu = (t.RPU5).read_bytes().split(curves.START)[1]
        self.assertEqual(curves.reshape(rpu, curves.NEUTRAL), rpu)
        bent = curves.reshape(rpu, [t.LIGHT_CURVE, t.COLOR_CURVE, [(0, None)]])
        self.assertEqual(hashlib.sha256(bent).hexdigest()[:16], "dd54046d50c7ee7e")  # checked with dovi_tool and libplacebo on 2027-01-01

    def test_hidden_words_carry_the_curves(self):
        """The clips with words and the clips with scenes must not be swapped: only the first ones have a whole film stored without loss."""
        rates = {n: (t.FOLDER / BY_NAME[n + ".mp4"]).stat().st_size for n in ("dolby-vision-8.1-hidden-text", "dolby-vision-8.1-a-b")}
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

    def test_folders_play_in_order(self):
        """Players sort by name: the numbers must give the order of the pages, without gaps."""
        for folder, clips in itertools.groupby(t.CLIPS, lambda c: c.split("/")[0]):
            clips = list(clips)
            self.assertEqual(clips, sorted(clips))
            steps = [int(Path(c).name[:2]) for c in clips]
            self.assertEqual(sorted(set(steps)), list(range(1, max(steps) + 1)), folder)


class Words(unittest.TestCase):
    """What the screen says, and where its code leads."""

    def test_rows(self):
        labels = {"LOOK", "LISTEN", "GOOD", "IF NOT", "NORMAL", "MEANS", "SEE", "SAME?", "TRY", ""}
        for name, rows in texts.TEXTS.items():
            self.assertTrue(1 <= len(rows) <= 4, name)
            self.assertTrue(rows[0][0], name)  # the first row says what it is for
            for label, row in rows:
                self.assertIn(label, labels, name)
                self.assertLessEqual(len(row), 66, (name, row))  # longer rows would be too small for a 43-inch TV

    def test_every_clip_has_an_entry_in_both_languages(self):
        for language in ("", "it"):
            for clip in [*t.CLIPS, *t.HEAVY_CLIPS, *(f"1-basics/{n}.mp4" for n in t.bp.PATTERNS)]:
                number, text = t.number(clip), page(clip.split("/")[0], language)
                place = text.find(f'<a id="t{number.replace(".", "-")}"></a>\n\n## {number} \u00b7 ')
                self.assertGreater(place, 0, (language, number))
                entry = text[place:].split("\n<a id=")[0]
                self.assertIn(f"/{Path(clip).name})", entry, (language, number))
            self.assertIn("assets/test-pack/" + t.ARCHIVE, (t.ROOT / language / "wiki/16-test-files.md").read_text(encoding="utf-8"))

    def test_lengths_on_the_pages(self):
        """'1 minute 30 seconds' next to the file is how long the clip lasts."""
        for clip in t.CLIPS:
            line = next(x for x in page(clip.split("/")[0]).splitlines() if x.startswith("**File:**") and f"/{Path(clip).name})" in x)
            found = re.search(r"(?:(\d+) minutes?)?(?: ?(\d+) seconds)?(?=[,\u00b7 ]|$)", line[line.index(") \u00b7 ") + 4:])
            self.assertAlmostEqual(int(found[1] or 0) * 60 + int(found[2] or 0), t.seconds_of(clip), delta=.5, msg=line)

    def test_codes(self):
        """Each code fits, and the page where it arrives knows every folder."""
        door = (t.ROOT / "t/index.html").read_text(encoding="utf-8")
        self.assertEqual(tuple(json.loads(re.search(r"PAGES = (\[.*?\])", door)[1])), PAGES)
        for clip in [*t.CLIPS, *t.HEAVY_CLIPS]:
            address = t.place_of(clip)
            self.assertRegex(address, r"/t/#\d-\d+[ab]?$")
            self.assertEqual(len(qr.code(address)), qr.SIDE)
        # this matrix was read back correctly by two independent readers (zxing and OpenCV) on 2027-01-02
        drawn = "\n".join("".join("#" if m else "." for m in row) for row in qr.code(t.SITE + "t/#2-1"))
        self.assertEqual(hashlib.sha256(drawn.encode()).hexdigest()[:16], "0b743db9aa3f6aa8")

    @unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg is not installed")
    def test_codes_on_the_screen(self):
        """The code in a finished file, module by module: light plate, dark modules."""
        for name in ("black-words.mp4", "hdr-on.mp4", "pan-24.mp4", "hlg-levels.mp4", "lip-sync-pcm.mkv"):
            clip = BY_NAME[name]
            side, module = t.bp.QR_SIDE, t.bp.MODULE
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", t.FOLDER / clip, "-frames:v", "1", "-vf",
                                  f"extractplanes=y,scale=3840:2160:flags=neighbor,crop={side}:{side}:{t.W - t.EDGE - side}:{t.bp.QR_TOP},format=gray",
                                  "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
            middle = (max(raw) + min(raw)) / 2
            got = [[raw[((4 + r) * module + module // 2) * side + (4 + c) * module + module // 2] < middle for c in range(qr.SIDE)] for r in range(qr.SIDE)]
            self.assertEqual(got, [[bool(m) for m in row] for row in qr.code(t.place_of(clip))], clip)


class Stills(unittest.TestCase):
    def test_pictures_of_the_pages(self):
        used = {name for folder in PAGES for name in re.findall(r"assets/test-stills/([\w-]+\.webp)", page(folder))}
        self.assertEqual(used, {p.name for p in (t.ROOT / "assets/test-stills").glob("*")})


class Archive(unittest.TestCase):
    def test_zip(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder, "new", t.ARCHIVE)
            t.archive(target)
            with zipfile.ZipFile(target) as z:
                self.assertIsNone(z.testzip())
                names = z.namelist()
                top = t.TOP + "/"
                self.assertEqual(set(names), {top + "READ-ME.txt"} | {top + c for c in t.CLIPS} | {f"{top}1-basics/0{n}.mp4" for n in t.bp.PATTERNS})
                read_me = z.read(top + "READ-ME.txt").decode("utf-8-sig")
                for clip in t.CLIPS:
                    self.assertIn(clip, read_me)
                self.assertEqual(z.read(top + BY_NAME["hlg-levels.mp4"]), (t.FOLDER / BY_NAME["hlg-levels.mp4"]).read_bytes())


if __name__ == "__main__":
    unittest.main()
