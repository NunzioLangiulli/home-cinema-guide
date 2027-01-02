"""Draw the pictures of the pages in wiki/tests/ from the finished test clips: assets/test-stills/<number>.webp.

    python tools/build_test_stills.py [numbers...]     needs ffmpeg and numpy; no numbers: all of them

Each picture shows the part of the screen that matters. Where a test has a right and a wrong result, the right one is above, with a tick,
and the wrong one below, with a cross. The wrong one is calculated from the same frame: read with the wrong curve, cut to 8 bits, scaled...
No words are added, so the pictures serve both languages. They are for a normal screen: HDR is made dimmer, faint things clearer.
"""
import math
import subprocess
import sys

import numpy as np

import build_test_pack as t

t.setup()
OUT = t.ROOT / "assets/test-stills"
WIDE = 840       # a picture is 840 pixels wide: the 3360 of a 4K screen between the margins, in blocks of 4
DOUBLE = 410, 292  # the corner of the enlarged part of 4.8, on a 1920 screen
GAP = 12         # transparent lines between two panels
X0, X1 = t.EDGE, t.W - t.EDGE
CLIP = {t.number(path): path for path in t.CLIPS}


# Frames ------------------------------------------------------------------------------------------

def frame(number, at=1.0, options=(), filters=None, count=1, path=None):
    """Planes of a picture `at` seconds, as code values (floats), at full size. Colors are repeated to the size of the light."""
    path = path or t.FOLDER / CLIP[number]
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,pix_fmt", "-of", "csv=p=0", path],
                          capture_output=True, text=True, check=True).stdout.strip().split(",")
    w, h, ten = int(info[0]), int(info[1]), "10" in info[2]
    raw = subprocess.run(["ffmpeg", "-v", "error", *options, "-ss", str(at), "-i", path, *(["-vf", filters] if filters else []), "-frames:v", str(count),
                          "-f", "rawvideo", "-pix_fmt", "yuv420p10le" if ten else "yuv420p", "-"], capture_output=True, check=True).stdout
    if filters and "scale" in filters:
        w, h = t.W, t.H
    data = np.frombuffer(raw, "<u2" if ten else "u1").astype(np.float32).reshape(count, -1)
    pictures = []
    for a in data:
        y, c = a[:w * h].reshape(h, w), a[w * h:].reshape(2, h // 2, w // 2)
        pictures.append(np.stack([y, *c.repeat(2, 1).repeat(2, 2)], -1))
    return pictures if count > 1 else pictures[0]


def cut(a, y0, y1, x0=X0, x1=X1):
    """A part of the picture, in the coordinates of a 4K screen."""
    k = t.W // a.shape[1]
    return a[y0 // k:y1 // k, x0 // k:x1 // k]


def signal(a, matrix="709", full_range=False):
    """Code values to red, green and blue signals, 0 to 1."""
    k = 4 if a.max() > 255 else 1
    low, high, mid, span = (0, 1023, 512, 1023) if full_range else (16 * k, 219 * k, 128 * k, 224 * k)
    y, cb, cr = (a[..., 0] - low) / high, (a[..., 1] - mid) / span, (a[..., 2] - mid) / span
    kr, kb = {"709": (.2126, .0722), "2020": (.2627, .0593)}[matrix]
    r, b = y + 2 * (1 - kr) * cr, y + 2 * (1 - kb) * cb
    return np.clip(np.stack([r, (y - kr * r - kb * b) / (1 - kr - kb), b], -1), 0, 1)


def sdr(a, gamma=2.3):
    return signal(a) ** gamma


def narrow(light):
    """BT.2020 to the colors of a normal screen."""
    return np.clip(light @ np.linalg.inv(t.TO_2020["709"]).T, 0, None)


def hdr(a, white=200., squeeze=False):
    """Light of an HDR10 picture, with `white` nits as the white of the page. `squeeze` keeps the highlights apart instead of cutting them."""
    light = narrow(t.unpq(signal(a, "2020").astype(float))) / white
    if squeeze:
        top = light.max(-1, keepdims=True) + 1e-9
        light *= np.log1p(8 * top) / np.log1p(8 * 4000 / white) / top
    return light


def gray(v):
    return np.repeat(np.asarray(v, np.float32)[..., None], 3, -1)


# Drawing -----------------------------------------------------------------------------------------

def shrink(light):
    """Average blocks of pixels in light, as the eye does from the sofa, down to the width of the page."""
    k = light.shape[1] // WIDE
    h = light.shape[0] // k
    return light[:h * k, :WIDE * k].reshape(h, k, WIDE, k, 3).mean((1, 3))


def shown(light):
    return np.clip(light, 0, 1) ** (1 / 2.2)


def mark(a, good):
    """A tick or a cross in a round badge, top right."""
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]] + .5
    x, y = (xx - (a.shape[1] - 34)) / 20, (yy - 34) / 20

    def line(x1, y1, x2, y2):
        dx, dy = x2 - x1, y2 - y1
        k = np.clip(((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy), 0, 1)
        return np.hypot(x - x1 - k * dx, y - y1 - k * dy)
    d = np.minimum(line(-.45, .05, -.12, .4), line(-.12, .4, .48, -.35)) if good else np.minimum(line(-.35, -.35, .35, .35), line(-.35, .35, .35, -.35))
    r = np.hypot(x, y)
    for where, value in ((1.12 - r, (1, 1, 1)), (1 - r, (.10, .48, .22) if good else (.74, .13, .13)), (.13 - d, (1, 1, 1))):
        k = np.clip(where * 20 + .5, 0, 1)[..., None]
        a = a * (1 - k) + np.array(value) * k
    return a


def save(number, *panels, marks=True):
    """Panels are signals of the page, 0 to 1."""
    parts = []
    for i, p in enumerate(panels):
        if len(panels) > 1 and marks:
            p = mark(p, i == 0)
        p = np.concatenate([p, np.ones(p.shape[:2] + (1,))], -1)
        parts += ([np.zeros((GAP, WIDE, 4))] if i else []) + [p]
    a = np.round(np.concatenate(parts) * 255).clip(0, 255).astype("u1")
    a = a[:a.shape[0] // 2 * 2]
    OUT.mkdir(exist_ok=True)
    new = OUT / f"{number}.new"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{a.shape[1]}x{a.shape[0]}", "-i", "-", "-frames:v", "1",
                    "-c:v", "libwebp", "-quality", "86", "-f", "webp", new], input=a.tobytes(), check=True)
    new.replace(OUT / f"{number.replace('.', '-')}.webp")  # replaced, not overwritten: a folder being synchronized can refuse that
    print(number, a.shape[1], "x", a.shape[0])


def plain(number, y0, y1, at=1.0, draw=sdr, **how):
    save(number, shown(shrink(draw(cut(frame(number, at), y0, y1), **how))))


# One function for each picture with a right and a wrong result -------------------------------------

def hdr_on():
    part = signal(cut(frame("0.2"), 360, 1520), "2020")
    save("0.2", shown(shrink(t.unpq(part.astype(float)) / 130)), shown(shrink(part ** 2.4 * 3.2)))


def pixel_exact():
    part = signal(cut(frame("0.3"), 364, 1540))
    h, w = part.shape[0] // 2, part.shape[1] // 2
    scaled = part[:h * 2, :w * 2].reshape(h, 2, w, 2, 3).mean((1, 3))  # scaling averages signals
    save("0.3", shown(shrink(part ** 2.3)), shown(shrink(scaled ** 2.3)))


def black_words():
    code = cut(frame("0.4"), 364, 1480)[..., 0]
    save("0.4", *(shown(shrink(gray(np.clip((code - 16 + lift) * 6 / 255, 0, 1) ** 2.2))) for lift in (0, 9)))


def white_words():
    code = cut(frame("0.5"), 620, 1220)[..., 0]
    save("0.5", *(shown(shrink(gray((1 - (235 - np.minimum(code + push, 235)) / 60) ** 2.2))) for push in (0, 11)))


def noise_reduction():
    save("0.7", *(gray(np.clip(.43 + (cut(frame("0.7", 1, filters=f), 420, 1560)[::2, ::2, 0] - 110) * 6 / 255, 0, 1)) for f in (None, "nlmeans=s=3:p=5:r=9")))


def constant_center():
    save("0.8", *(shown(shrink(sdr(cut(frame("0.8", at), 300, 1500)))) for at in (6, 2)), marks=False)


def local_dimming():
    light = hdr(cut(frame("0.9", 6.5), 380, 1440), 25)
    square = light.max(-1) > 5
    stars = np.where(square[..., None], 0, light)
    ys, xs = np.nonzero(square)
    yy, xx = np.mgrid[0:light.shape[0], 0:light.shape[1]]
    far = np.hypot(np.maximum(abs(xx - xs.mean()) - 100, 0), np.maximum(abs(yy - ys.mean()) - 100, 0))
    save("0.9", shown(shrink(light)), shown(shrink(stars * .04 + gray(.16 * np.exp(-(far / 420) ** 2)) + gray(square))))


def ten_bits():
    a = frame("2.2")[..., 0]
    panels = []
    for lost in (1, 4):
        v = a // lost * lost
        strips = np.concatenate([cut(v, y, y + 230, 1080, 2760) for y in (510, 760)])
        words = cut(v, 1214, 1526)
        panels.append(np.concatenate([shown(shrink(gray(np.clip((strips - 436) / 60, 0, 1) ** 2.2))), np.zeros((8, WIDE, 3)),
                                      shown(shrink(gray(np.clip(.35 + (words - 447) * .045, 0, 1) ** 2.2)))]))
    save("2.2", *panels)


def hdr10plus():
    words = cut(frame("2.5"), 520, 1180)[..., 0] > 68
    save("2.5", shown(shrink(gray(words * .5))), shown(shrink(gray(words * .0003))), marks=False)  # no HDR10+ is no fault


def dolby_vision():
    y = cut(frame("2.7"), 420, 1480)[..., 0]
    green = np.array([.08, .62, .16])
    save("2.7", shown(shrink(gray(np.full(y.shape, .02)) + (y == t.APPEAR)[..., None] * green)), shown(shrink(gray(.02 + (y == t.VANISH) * .7))), marks=False)


def dolby_vision_5():
    a = cut(frame("2.9"), 400, 1570)
    ycc = np.array([[8192, 799, 1681], [8192, -933, 1091], [8192, 267, -5545]]) / 8192
    cross = np.array([[17081, -349, -349], [-349, 17081, -349], [-349, -349, 17081]]) / 16384
    rgb = np.array([[3.06441879, -2.16597676, .10155818], [-.65612108, 1.78554118, -.12943749], [.01736321, -.04725154, 1.03004253]])
    parts = np.stack([a[..., 0] / 1023, (a[..., 1] - 512) / 1023, (a[..., 2] - 512) / 1023], -1)
    light = t.unpq(np.clip(parts @ ycc.T, 0, 1)) @ (rgb @ cross).T  # the chain of the decoder
    right = narrow(light) / 200
    right[a[..., 0] == t.APPEAR] = .08, .62, .16
    save("2.9", shown(shrink(right)), shown(shrink(sdr(a))))  # a player that takes it for normal video


def codec_scene():
    a = frame("3.5", 2)
    page = shown(shrink(sdr(cut(a, 300, 1560))))
    for i in range(6):  # the lines at double size: smaller, they would melt into gray, which is what the test warns about
        x, y = X0 + i * 570, 1000
        page[(y - 300) // 4:(y - 300) // 4 + 60, (x - X0) // 4:(x - X0) // 4 + 120] = shown(sdr(a[y:y + 30, x:x + 60])).repeat(2, 0).repeat(2, 1)
    save("3.5", page)


def lost_frames():
    pair = [sdr(cut(p, 444, 776, 1040, 2800)[:, 40:-40]) for p in frame("3.6", 1, count=2)]
    save("3.6", shown(shrink((pair[0] + pair[1]) / 2)), shown(shrink(pair[0])))


def film_grain():
    panels = []
    for grain in ("1", "0"):
        a = cut(frame("3.11", 1, ["-c:v", "libdav1d", "-filmgrain", grain]), 700, 1340)[::4, ::4, 0]
        panels.append(gray(np.clip(.44 + (a - 468) * 2.2 / 1023, 0, 1)))
    save("3.11", *panels)


def fence():
    right = cut(frame("4.2", 1.3), 888, 1448, 1080, 2760)
    wrong, rng = right.copy(), np.random.default_rng(2)
    posts = np.flatnonzero((right[..., 0] == 200).mean(0) > .95)
    for x in posts[np.diff(posts, prepend=-9) > 1]:
        for y in range(0, right.shape[0], 20):  # blocks next to a post that took the movement of the post, or a wrong guess
            for side in (x - 40, x - 20, x + 24, x + 44):
                shift = int(rng.integers(-34, 35))
                if 40 < side < WIDE - 60:
                    wrong[y:y + 20, side:side + 20] = (right[y:y + 20, side + shift:side + shift + 20] + right[y:y + 20, side:side + 20]) / 2
            if rng.random() < .5 and x + 30 < WIDE:
                wrong[y:y + 20, x:x + 24] = (wrong[y:y + 20, x:x + 24] + right[y:y + 20, max(x - 26, 0):max(x - 26, 0) + 24]) / 2
    save("4.2", shown(shrink(sdr(right))), shown(shrink(sdr(wrong))))


def two_pictures():
    """A lamp post of fault 4, four times larger: one frame that shows a single picture of the film, and one that mixes two."""
    parts = []
    for i in (4, 0):  # ffmpeg stops at the next frame: 5 is a whole picture, 1 a mix of 60 and 40 %
        a = frame("4.8", 92 + i / 60 + .001)
        parts.append(shown(sdr(a[DOUBLE[1]:DOUBLE[1] + 110, DOUBLE[0]:DOUBLE[0] + WIDE // 4])).repeat(4, 0).repeat(4, 1))
    save("4.8", *parts)


def detail():
    panels = []
    for number, filters in (("5.4", None), ("5.1", "scale=3840:2160:flags=bicubic")):
        light = sdr(frame(number, 1, filters=filters))
        spots = (X0 + 500, 1040), (X0 + 1540, 700), (X0 + 2352, 716)
        part = np.concatenate([light[y:y + 320, x:x + 276] for x, y in spots], 1)
        part = np.insert(part, [276] * 6 + [552] * 6, .5, axis=1)
        panels.append(shown(part))
    save("5.1", *panels, marks=False)


STILLS = {
    "0.1": lambda: plain("0.1", 300, 1420), "0.2": hdr_on, "0.3": pixel_exact, "0.4": black_words, "0.5": white_words,
    "0.6a": lambda: plain("0.6a", 300, 1560, 3), "0.6b": lambda: plain("0.6b", 300, 1560, 3), "0.7": noise_reduction, "0.8": constant_center,
    "0.9": local_dimming, "0.10a": lambda: plain("0.10a", 320, 1560, 4), "0.10b": lambda: plain("0.10b", 320, 1560, 20),
    "2.1": lambda: plain("2.1", 320, 1540, draw=hdr, squeeze=True), "2.2": ten_bits, "2.3": lambda: plain("2.3", 400, 1400, draw=hdr, white=700),
    "2.5": hdr10plus, "2.6": lambda: plain("2.6", 120, 1400, draw=hdr, white=700), "2.7": dolby_vision, "2.9": dolby_vision_5,
    "2.10": lambda: plain("2.10", 360, 1470, draw=lambda a: narrow(signal(a, "2020") ** 2.2)),
    "3.5": codec_scene, "3.6": lost_frames, "3.11": film_grain,
    "3.13": lambda: save("3.13", shown(shrink(sdr(cut(frame("", 0, path=sorted(t.HEAVY.glob("*40*"))[0]), 300, 1560))))),
    "4.2": fence, "4.7": lambda: plain("4.7", 300, 1560, 2), "4.8": two_pictures, "4.9": lambda: plain("4.9", 300, 1560, 1),
    "5.1": detail, "6.3": lambda: plain("6.3", 320, 1560, 1), "6.10": lambda: plain("6.10", 320, 1560, 1), "6.11": lambda: plain("6.11", 320, 1560, 2),
}

if __name__ == "__main__":
    for number in sys.argv[1:] or STILLS:
        STILLS[number]()
