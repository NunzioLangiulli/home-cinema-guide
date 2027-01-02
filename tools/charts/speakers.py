"""Speaker layouts seen from above, from the side and in perspective.

  angles        Dolby's speaker setup guides (one PDF per layout: 5.1, 5.1.2, 7.1.4, 9.1.6) and the
                Dolby Atmos Home Theater Installation Guidelines, 2018; ITU-R BS.775-4 for the lower limit in 5.1
  the bounce    plain geometry: the ceiling works as a mirror
  the room      our example: 4.6 m wide, 5.2 m deep, ceiling 2.5 m, sofa 3 m from the screen
"""
import math

from .kit import SCENE_STYLE, T, chart, num, path, rect, sofa, text, tip, viewer

EAR = 1.2        # m, seated ear height in the Dolby guidelines
CEILING = 2.5    # m, a common ceiling, inside Dolby's 2.3 to 3.66 m
DISTANCE = 3.0   # m, from the sofa to the front speakers
ROOM = (4.6, 5.2)
TV_WIDTH = 1.44  # m, a 65" screen

FRONT = (22, 30)
WIDE = (50, 70)
SURROUND = (100, 120)   # without rear speakers; Dolby's guides say 110 to 120, the ITU 100 to 120
SIDE = (90, 110)        # with rear speakers
REAR = (135, 150)
TOP = {"front": (30, 45, 55), "middle": (65, 80, 100), "center": (70, 90, 110), "rear": (125, 135, 150)}

# name: ear-level speakers as (label, angle), pairs of height speakers as angles above the front horizon
LAYOUTS = {
    "2.1": ((("L", 27),), ()),
    "3.1": ((("C", 0), ("L", 27)), ()),
    "5.1": ((("C", 0), ("L", 27), ("Ls", 110)), ()),
    "7.1": ((("C", 0), ("L", 27), ("Ls", 100), ("Lb", 142)), ()),
    "5.1.2": ((("C", 0), ("L", 27), ("Ls", 110)), (80,)),
    "5.1.4": ((("C", 0), ("L", 27), ("Ls", 110)), (45, 135)),
    "7.1.4": ((("C", 0), ("L", 27), ("Ls", 100), ("Lb", 142)), (45, 135)),
    "9.1.6": ((("C", 0), ("L", 27), ("Lw", 60), ("Ls", 100), ("Lb", 142)), (45, 90, 135)),
}


def bounce(ceiling=CEILING, speaker=EAR, distance=DISTANCE, ear=EAR):
    """Sound sent to the ceiling and back: angle at the ear, path length, reflection point from the listener."""
    rise = 2 * ceiling - speaker - ear
    angle = math.atan2(rise, distance)
    return math.degrees(angle), math.hypot(rise, distance), (ceiling - ear) / math.tan(angle)


def reach(angle):
    """How far from the listener we draw a speaker at ear level, so that it stays in the example room."""
    return (DISTANCE - .1) / math.cos(math.radians(angle)) if angle < 45 else 1.85 if angle < 80 else 1.95 if angle < 130 else 2.1


def spots(name):
    """Every speaker of a layout: label, x (right of the center), y (behind the listener), height above the floor."""
    ear_level, tops = LAYOUTS[name]
    out = []
    for label, angle in ear_level:
        for side in ((-1, 1) if angle else (1,)):
            a, r = math.radians(angle), reach(angle)
            out.append((label.replace("L", "R") if side > 0 else label, side * r * math.sin(a), -r * math.cos(a), EAR if angle else .45))
    x = reach(27) * math.sin(math.radians(27))
    for angle in tops:
        along = -(CEILING - EAR) / math.tan(math.radians(angle)) if angle != 90 else 0
        out += [("", side * x, along, CEILING) for side in (-1, 1)]
    return out


def group(label):
    """Color of a speaker: front, around you, above you."""
    return 3 if not label else 1 if label in "LCR" else 2


def box(x, y, label):
    w, h = 24 if len(label) < 2 else 26, 18
    cls = group(label)
    return rect(x - w / 2, y - h / 2, w, h, f"f{cls}", 4) + text(x, y + 4.5, label, f"on{cls}", "middle")


PLAN = 44   # pixels per meter in the small plans


def small_plan(cx, top, name, px=PLAN):
    """One layout from above, in a room drawn to scale."""
    w, d = ROOM[0] * px, ROOM[1] * px
    eyes = top + (DISTANCE + .25) * px
    wall = 5
    b = [rect(cx - w / 2 - wall, top - wall, w + 2 * wall, wall, "panel"), rect(cx - w / 2 - wall, top + d, w + 2 * wall, wall, "panel"),
         rect(cx - w / 2 - wall, top, wall, d, "panel"), rect(cx + w / 2, top, wall, d, "panel"),
         rect(cx - TV_WIDTH / 2 * px, top + 3, TV_WIDTH * px, 4, "ink-dot", 1), sofa(cx, eyes, 1.9 * px, px)]
    b.append(tip(T("Subwoofer", "Subwoofer"), rect(cx - w / 2 + 2, top + 6, 15, 15, "scene-head", 3)))
    for label, x, y, z in spots(name):
        b.append(box(cx + x * px, eyes + y * px + (3 if label == "C" else 0), label) if label else f'<circle class="f3" cx="{cx + x * px:.1f}" cy="{eyes + y * px:.1f}" r="5"/>')
    b += [f'<circle class="ink-dot" cx="{cx}" cy="{eyes:.1f}" r="5"/>', text(cx, top - 12, name, "ink", "middle")]
    return b


def layouts_chart(names, title, subtitle, rows):
    b, height = [], ROOM[1] * PLAN
    for i, name in enumerate(names):
        b += small_plan(128 if i % 2 == 0 else 352, 88 + (i // 2) * (height + 44), name)
    y = 88 + 2 * (height + 44) - 6
    for cls, label in rows:
        b += [rect(18, y - 11, 14, 14, cls, 3), text(40, y, label)]
        y += 21
    return chart(title, subtitle, round(y - 2), b, SCENE_STYLE)


def floor_chart():
    return layouts_chart(("2.1", "3.1", "5.1", "7.1"), T("From two speakers to seven around you", "Da due diffusori a sette intorno a te"),
                         T("Seen from above, example room of 4.6 × 5.2 m", "Vista dall'alto, stanza di esempio di 4,6 × 5,2 m"),
                         (("f1", T("Front. L, C, R: left, center, right", "Davanti. L, C, R: sinistro, centrale, destro")),
                          ("f2", T("Around you. Ls, Rs: surround. Lb, Rb: back", "Intorno a te. Ls, Rs: surround. Lb, Rb: posteriori")),
                          ("scene-head", T("Subwoofer, the “.1”", "Subwoofer, il “.1”"))))


def top_chart():
    return layouts_chart(("5.1.2", "5.1.4", "7.1.4", "9.1.6"), T("The third number counts the speakers above you", "Il terzo numero conta i diffusori sopra di te"),
                         T("Seen from above, example room of 4.6 × 5.2 m", "Vista dall'alto, stanza di esempio di 4,6 × 5,2 m"),
                         (("f1", T("Front", "Davanti")), ("f2", T("Around you. Lw, Rw: wide, in 9.1.6", "Intorno a te. Lw, Rw: wide, nel 9.1.6")),
                          ("f3", T("Above you, in line with L and R", "Sopra di te, in linea con L e R")), ("scene-head", T("Subwoofer, the “.1”", "Subwoofer, il “.1”"))))


def angles_chart():
    cx, eyes, r = 240, 262, 158
    at = lambda a, d=1.0: (cx + d * r * math.sin(math.radians(a)), eyes - d * r * math.cos(math.radians(a)))
    b = [f'<circle class="grid" cx="{cx}" cy="{eyes}" r="{r}"/>', rect(cx - 46, eyes - r - 24, 92, 6, "ink-dot", 1), sofa(cx, eyes, 118, 62)]
    zones = ((FRONT, 1, "L", "R", T("Front left and right", "Frontali sinistro e destro")), (WIDE, 2, "Lw", "Rw", T("Wide speakers, only in 9.1", "Diffusori wide, solo nel 9.1")),
             (SIDE, 2, "Ls", "Rs", T("Surrounds: 90–110° with rear speakers, 110–120° in 5.1", "Surround: 90–110° con i posteriori, 110–120° nel 5.1")),
             (REAR, 2, "Lb", "Rb", T("Back surrounds", "Surround posteriori")))
    for (lo, hi), cls, left, right, info in zones:
        for side, label in ((-1, left), (1, right)):
            arc = [at(side * (lo + (hi - lo) * i / 12)) for i in range(13)]
            b.append(path([(cx, eyes)] + arc, f"soft{cls}", close=True))
            b.append(tip(f"{info}: {lo}–{hi}°", box(*at(side * (lo + hi) / 2), label)))
        x, y = at((lo + hi) / 2)
        b.append(text(x + 18, y + (-8 if lo < 30 else 5), f"{lo}–{hi}°", "ink"))
    for side in (-1, 1):    # 5.1: the surrounds a little farther back
        b.append(path([(cx, eyes), at(side * 120)], "outline dash"))
    b.append(text(*[v + d for v, d in zip(at(120, 1.02), (2, 8))], "5.1: 110–120°"))
    b.append(tip(T("Center: almost all the dialogue", "Centrale: quasi tutti i dialoghi"), box(*at(0), "C")))
    b += [text(cx + 54, eyes - r - 17, "TV"), f'<circle class="ink-dot" cx="{cx}" cy="{eyes}" r="7"/>', text(cx, eyes + 21, T("You", "Tu"), "ink", "middle")]
    return chart(T("Speakers stand at set angles around your seat", "I diffusori vanno ad angoli precisi intorno a te"),
                 T("Seen from above. Tinted: Dolby's angles, with back speakers", "Vista dall'alto. Zone colorate: angoli di Dolby, con i diffusori posteriori"), 448, b, SCENE_STYLE)


def height_chart():
    scale, left, width, listener = 62, 18, 5.0, 3.3
    px = lambda x, y, top: (left + x * scale, top + (CEILING - y) * scale)
    b = []

    def room(top, name):
        floor = top + CEILING * scale
        b.append(rect(left, top - 6, width * scale, 6, "panel"))
        b.append(rect(left, floor, width * scale, 5, "panel"))
        b.append(rect(left, top, 5, CEILING * scale, "panel"))
        b.append(text(left, top - 15, name, "ink"))
        b.append(rect(left + 7, top + (CEILING - 1.55) * scale, 4, .81 * scale, "ink-dot", 1))   # a 65" TV
        b.append(viewer(left + listener * scale, floor, EAR, scale))

    rise, top = CEILING - EAR, 92
    ear = px(listener, EAR, top)
    for side, key in ((-1, "front"), (1, "rear")):
        lo, best, hi = TOP["front"]
        wedge = [px(listener + side * rise / math.tan(math.radians(hi - (hi - lo) * i / 10)), CEILING, top) for i in range(11)]
        limit = left + width * scale
        wedge = [(min(x, limit), y if x <= limit else ear[1] + (y - ear[1]) * (limit - ear[0]) / (x - ear[0])) for x, y in wedge]
        b.append(path([ear] + wedge, "soft3", close=True))
        x, y = px(listener + side * rise / math.tan(math.radians(best)), CEILING, top)
        b.append(path([(x, y + 6), ear], "line s3"))
        b.append(tip(T("Ceiling speaker, 45° above the ears", "Diffusore a soffitto, 45° sopra le orecchie"), rect(x - 13, y - 3, 26, 10, "f3", 3)))
    room(top, T("Speakers in the ceiling", "Diffusori nel soffitto"))
    notes = 344
    for i, line in enumerate((T("45° is ideal", "45° è l'ideale"), T("30–55° is fine", "30–55° va bene"), T("Direct sound", "Suono diretto"))):
        b.append(text(notes, top + 24 + i * 20, line, "ink" if not i else ""))

    top = 306
    angle, length, back = bounce()
    room(top, T("Upfiring speakers or soundbar", "Diffusori o soundbar rivolti in alto"))
    ear, spk = px(listener, EAR, top), px(listener - DISTANCE, EAR, top)
    spk = (spk[0] + 10, spk[1])
    hit = px(listener - back, CEILING, top)
    b.append(path([spk, ear], "line s2 dash"))
    b.append(path([spk, hit, ear], "line s3"))
    b.append(tip(T(f"Reflection: {length:.1f} m of travel, arriving from {angle:.0f}° above", f"Riflessione: {num(length, '.1f')} m di percorso, arriva da {angle:.0f}° sopra"),
                 f'<circle class="dot f3" cx="{hit[0]:.1f}" cy="{hit[1] + 1:.1f}" r="5"/>'))
    b.append(tip(T("Speaker with a driver aimed at the ceiling", "Diffusore con un altoparlante rivolto al soffitto"),
                 rect(spk[0] - 9, spk[1] - 4, 18, (EAR + .06) * scale, "scene-head", 3) + rect(spk[0] - 9, spk[1] - 8, 18, 9, "f3", 3)))
    b.append(text((spk[0] + ear[0]) / 2 + 8, ear[1] + 19, T("some sound arrives directly", "una parte arriva diretta"), anchor="middle"))
    for i, line in enumerate((T(f"Arrives from {angle:.0f}°", f"Arriva da {angle:.0f}°"), T(f"Path {length:.1f} m, not {DISTANCE:.0f}", f"Percorso {num(length, '.1f')} m, non {DISTANCE:.0f}"),
                              T("Needs a flat,", "Serve un soffitto"), T("hard ceiling", "piatto e rigido"))):
        b.append(text(notes, top + 24 + i * 20, line, "ink" if not i else ""))
    return chart(T("Upfiring speakers use the ceiling as a mirror", "I diffusori rivolti in alto usano il soffitto come specchio"),
                 T("Side view to scale: ceiling 2.5 m, ears 1.2 m, sofa at 3 m", "Vista di lato, in scala: soffitto 2,5 m, orecchie 1,2 m, divano a 3 m"), 480, b, SCENE_STYLE)


# ---- Perspective. x: right, y: into the room from the TV wall, z: up. Meters. ----

class Camera:
    def __init__(self, eye, target, center, focal):
        self.eye, self.center, self.focal = eye, center, focal
        f = [t - e for t, e in zip(target, eye)]
        n = math.hypot(*f)
        self.f = [v / n for v in f]
        side = (self.f[1], -self.f[0], 0)
        n = math.hypot(*side)
        self.r = [v / n for v in side]
        self.u = [self.r[1] * self.f[2] - self.r[2] * self.f[1], self.r[2] * self.f[0] - self.r[0] * self.f[2], self.r[0] * self.f[1] - self.r[1] * self.f[0]]

    def depth(self, p):
        return sum((a - b) * c for a, b, c in zip(p, self.eye, self.f))

    def __call__(self, p):
        d = [a - b for a, b in zip(p, self.eye)]
        k = self.focal / sum(a * b for a, b in zip(d, self.f))
        return self.center[0] + k * sum(a * b for a, b in zip(d, self.r)), self.center[1] - k * sum(a * b for a, b in zip(d, self.u))


def solid(cam, lo, hi, cls):
    """A box between two corners: only the faces turned toward the camera, each a little darker than the one before."""
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    faces = (((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), 2, z1, 1, 0), ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), 2, z0, -1, 3),
             ((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1), 1, y1, 1, 1), ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), 1, y0, -1, 1),
             ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1), 0, x1, 1, 2), ((x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1), 0, x0, -1, 2))
    out = []
    for *corners, axis, level, sign, shade in faces:
        if (cam.eye[axis] - level) * sign > 0:
            points = [cam(c) for c in corners]
            out.append(path(points, cls, close=True) + (path(points, f"shade{shade}", close=True) if shade else ""))
    return "".join(out)


ROOM_STYLE = (SCENE_STYLE + ".hc-chart .shade1{fill:#000;opacity:.10}.hc-chart .shade2{fill:#000;opacity:.22}.hc-chart .shade3{fill:#000;opacity:.34}"
              ".hc-chart .room-floor{fill:var(--c-grid);opacity:.45}.hc-chart .room-wall{fill:var(--c-grid);opacity:.22}"
              ".hc-chart .room-edge{stroke:var(--c-mute);stroke-width:1;fill:none;opacity:.5}.hc-chart .room-sofa{fill:var(--c-grid)}.hc-chart .room-screen{fill:#0d1a33;stroke:var(--c-mute);stroke-width:1.2}")


def fitted(width, center):
    """A camera behind the sofa and above it, with the whole room fitted in `width` around `center`."""
    w, d = ROOM[0] / 2, ROOM[1]
    eye, target = (2.6, 10.4, 5.6), (0, 2.4, .9)
    points = [Camera(eye, target, (0, 0), 1)((x, y, z)) for x in (-w, w) for y in (0, d) for z in (0, CEILING)]
    (x0, x1), (y0, y1) = ((min(v), max(v)) for v in zip(*points))
    focal = width / (x1 - x0)
    return Camera(eye, target, (center[0] - focal * (x0 + x1) / 2, center[1] - focal * (y0 + y1) / 2), focal)


def scene(name, center, width=212, upfiring=False):
    """One layout in perspective, seen from behind the sofa and above it."""
    w, d = ROOM[0] / 2, ROOM[1]
    seat = DISTANCE + .25
    cam = fitted(width, center)
    focal = cam.focal
    quad = lambda *p: [cam(q) for q in p]
    b = [path(quad((-w, 0, 0), (w, 0, 0), (w, d, 0), (-w, d, 0)), "room-floor", close=True),
         path(quad((-w, 0, 0), (w, 0, 0), (w, 0, CEILING), (-w, 0, CEILING)), "room-wall", close=True),
         path(quad((-w, 0, 0), (-w, d, 0), (-w, d, CEILING), (-w, 0, CEILING)), "room-wall", close=True),
         path(quad((-w, d, CEILING), (-w, 0, CEILING), (w, 0, CEILING), (w, d, CEILING), (-w, d, CEILING), (-w, d, 0)), "room-edge"),
         path(quad((-w, 0, 0), (-w, 0, CEILING)), "room-edge"), path(quad((w, 0, 0), (w, 0, CEILING)), "room-edge")]
    half, ear = TV_WIDTH / 2, cam((0, seat, EAR))
    b.append(path(quad((-half, .02, EAR - .4), (half, .02, EAR - .4), (half, .02, EAR + .41), (-half, .02, EAR + .41)), "room-screen", close=True))
    things = [((-.8, .05, 0), (.8, .42, .38), "panel"), ((1.0, .1, 0), (1.35, .48, .4), "room-sofa"),
              ((-.95, seat - .35, 0), (.95, seat + .35, .42), "panel"), ((-.95, seat + .3, 0), (.95, seat + .52, .85), "room-sofa"),
              ((-1.12, seat - .35, 0), (-.95, seat + .52, .6), "room-sofa"), ((.95, seat - .35, 0), (1.12, seat + .52, .6), "room-sofa"),
              ((-.19, seat - .02, .42), (.19, seat + .2, 1.0), "ink-dot")]
    tops = []
    for label, x, y, z in spots(name):
        y += seat
        cls = f"f{group(label)}"
        if label == "C":
            things.append(((-.28, .1, .4), (.28, .36, .58), cls))
        elif label:
            s = .13
            things.append(((x - .02, y - .02, 0), (x + .02, y + .02, EAR - .2), "room-sofa"))
            things.append(((x - s, y - s, EAR - .22), (x + s, y + s, EAR + .16), cls))
            if upfiring and label in "LR":
                things.append(((x - s, y - s, EAR + .16), (x + s, y + s, EAR + .28), "f3"))
        elif not upfiring:
            tops.append((x, y))
    for lo, hi, cls in sorted(things, key=lambda t: -cam.depth([(a + c) / 2 for a, c in zip(t[0], t[1])])):
        b.append(solid(cam, lo, hi, cls))
        if cls == "ink-dot":
            b.append(f'<circle class="ink-dot" cx="{ear[0]:.1f}" cy="{ear[1]:.1f}" r="{focal * .13 / cam.depth((0, seat, EAR)):.1f}"/>')
    for x, y in tops:
        b.append(path([cam((x, y, CEILING)), ear], "line s3 thin"))
        b.append(solid(cam, (x - .2, y - .2, CEILING - .07), (x + .2, y + .2, CEILING), "f3"))
    if upfiring:
        for side in (-1, 1):
            x, y = side * reach(27) * math.sin(math.radians(27)), seat - DISTANCE + .1
            b.append(path([cam((x, y, EAR + .28)), cam((x / 2, (y + seat) / 2, CEILING)), ear], "line s3 thin"))
    return b


def rooms_chart():
    b = []
    for i, (name, label, up) in enumerate((("5.1", "5.1", False), ("5.1.2", T("5.1.2, upfiring", "5.1.2, rivolti in alto"), True),
                                           ("5.1.4", T("5.1.4, in the ceiling", "5.1.4, nel soffitto"), False), ("9.1.6", "9.1.6", False))):
        x, y = 126 + 228 * (i % 2), 180 + 206 * (i // 2)
        b += [text(x, y - 98, label, "ink", "middle")] + scene(name, (x, y), 212, up)
    for i, (cls, label) in enumerate((("f1", T("Front", "Davanti")), ("f2", T("Around you", "Intorno a te")), ("f3", T("Above you", "Sopra di te")))):
        b += [rect(18 + i * 140, 496, 14, 14, cls, 3), text(40 + i * 140, 507, label)]
    return chart(T("The same room with four speaker layouts", "La stessa stanza con quattro disposizioni"),
                 T("Seen from behind the sofa. Green lines: sound from above", "Vista da dietro il divano. Linee verdi: suono dall'alto"), 528, b, ROOM_STYLE + ".hc-chart .thin{stroke-width:1.4}")


CHARTS = {"speaker-angles": angles_chart, "height-speakers": height_chart, "speaker-layouts": floor_chart,
          "speaker-layouts-height": top_chart, "speaker-rooms": rooms_chart}
