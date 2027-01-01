"""Distance, height and light charts, computed from plain geometry.

  field of view    ITU-R BT.2246, section 2.5.2: tan(angle / 2) = width / (2 x distance)
  sharpness        pixels per degree at the center of a flat 16:9 screen
  60 per degree    one arc-minute per pixel, the usual rule (ITU-R BT.500, table 1-1)
  94 per degree    average measured by Ashraf, Chapiro and Mantiuk, Nature Communications, 2025
  15 and 30 deg    limits for the viewer in SMPTE ST 2080-3, section 5.3
  median seat      2.63 m, BBC R&D White Paper 287
"""
from html import escape
from math import atan, degrees, hypot, pi, radians, tan

from .kit import T, chart, dot, num, path, text

SIZES = (43, 48, 50, 55, 65, 75, 77, 83, 85, 98, 100)
USUAL_PPD, STUDY_PPD = 60, 94
MEDIAN_SEAT = 2.63
SEAT = 2.7         # meters, the 30 degree seat of a 65" TV, rounded
EYE = 1.15         # meters from the floor, between the 1.12 of SMPTE EG 18 and the 1.2 of Dolby
HIGH_CENTER = 1.9  # meters, center of a TV above a fireplace


def width(inches):
    """Width in meters of a 16:9 screen."""
    return inches * 0.0254 * 16 / hypot(16, 9)


def height(inches):
    return width(inches) * 9 / 16


def distance_for_angle(inches, angle):
    """Distance in meters from which the screen fills this horizontal angle."""
    return width(inches) / 2 / tan(radians(angle / 2))


def angle_at(inches, distance):
    return 2 * degrees(atan(width(inches) / 2 / distance))


def distance_for_ppd(inches, ppd, columns=1920):
    """Distance in meters at which the center of the screen shows this many pixels per degree."""
    return width(inches) / columns / tan(radians(1 / ppd))


def ppd_at(inches, distance, columns=3840):
    return 1 / degrees(atan(width(inches) / columns / distance))


def mirror_half_width(inches, seat, depth):
    """Half the width of the area that a centered viewer sees mirrored, at this depth from the screen."""
    return width(inches) / 2 * (1 + depth / seat)


def mirror_point(seat, lamp_x, lamp_depth):
    """Where on the screen a centered viewer sees the reflection of a lamp (law of reflection)."""
    return lamp_x * seat / (seat + lamp_depth)


def wall_lux(nits, reflectance):
    """Light needed on a matte wall to make it this bright."""
    return nits * pi / reflectance


def tip(content, body):
    return f"<g><title>{escape(content)}</title>{body}</g>"


def rect(x, y, w, h, cls, rx=0):
    return f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}"/>'


def scale_bar(x, y, px):
    return path([(x, y - 4), (x, y), (x + px, y), (x + px, y - 4)], "outline") + text(x + px + 8, y + 1, "1 m")


def meters(value, spec=".1f"):
    return f"{num(value, spec)} m"


def sofa(cx, eyes, w):
    """A sofa seen from above, 90 cm deep at 100 pixels per meter, with the eyes 50 cm behind its front edge."""
    front = eyes - 50
    return "".join((rect(cx - w / 2 + 14, front, w - 28, 62, "room-seat", 5), rect(cx - w / 2, front + 58, w, 32, "panel", 8),
                    rect(cx - w / 2, front + 4, 18, 80, "panel", 8), rect(cx + w / 2 - 18, front + 4, 18, 80, "panel", 8)))


SOFA_STYLE = ".hc-chart .room-seat{fill:var(--c-grid);opacity:.55}"


def distance_chart():
    left, top, w, step = 58, 158, 396, 31
    lo, hi = 1, 6.5
    sizes = (43, 50, 55, 65, 75, 85, 98)
    x = lambda m: left + (m - lo) / (hi - lo) * w
    bottom = top + step * len(sizes) - 6
    b = [rect(18, 64, 22, 12, "f1", 3), text(48, 74.5, T("Cinema-like seat: the screen fills 40° to 30°", "Posto da cinema: lo schermo riempie da 40° a 30°"))]
    b += [f'<circle class="f2" cx="29" cy="92" r="5"/>', text(48, 96.5, T("Farther than this, 4K looks like HD: usual rule", "Più lontano, il 4K sembra HD: regola comune")),
          f'<circle class="f3" cx="29" cy="114" r="5"/>', text(48, 118.5, T("The same limit, as measured in a 2025 study", "Lo stesso limite, misurato in uno studio del 2025"))]
    for m in range(1, 7):
        b += [path([(x(m), top - 12), (x(m), bottom)], "grid"), text(x(m), bottom + 18, f"{m} m", anchor="middle")]
    b.append(path([(x(MEDIAN_SEAT), top - 12), (x(MEDIAN_SEAT), bottom + 28)], "outline dash"))
    b.append(text(x(MEDIAN_SEAT), bottom + 44, T(f"{MEDIAN_SEAT} m: typical UK sofa", f"{num(MEDIAN_SEAT)} m: divano tipico nel Regno Unito"), "ink", "middle"))
    for i, s in enumerate(sizes):
        y = top + i * step + 6
        near, far = distance_for_angle(s, 40), distance_for_angle(s, 30)
        usual, study = distance_for_ppd(s, USUAL_PPD), distance_for_ppd(s, STUDY_PPD)
        b.append(text(left - 12, y + 4.5, f'{s}"', "ink", "end"))
        b.append(path([(x(usual), y), (x(study), y)], "outline"))
        b.append(tip(T(f'{s}" TV, 40° to 30°: {near:.1f} to {far:.1f} m', f'TV da {s}", da 40° a 30°: da {num(near, ".1f")} a {num(far, ".1f")} m'),
                     rect(x(near), y - 7, x(far) - x(near), 14, "f1", 4)))
        b.append(dot(x(usual), y, "f2", T(f'{s}" TV, 60 pixels per degree: {usual:.1f} m', f'TV da {s}", 60 pixel per grado: {num(usual, ".1f")} m')))
        b.append(dot(x(study), y, "f3", T(f'{s}" TV, 94 pixels per degree: {study:.1f} m', f'TV da {s}", 94 pixel per grado: {num(study, ".1f")} m')))
    return chart(T("From a typical sofa, a cinema-like TV is 65 to 85 inches", "Dal divano tipico, l'effetto cinema va da 65 a 85 pollici"),
                 T("Distance from the screen by TV size, calculated", "Distanza dallo schermo per dimensione della TV, calcolata"), bottom + 60, b)


def plan_chart():
    px, cx, wall = 100, 240, 78
    screen = wall + 10
    half = width(65) / 2 * px
    near, far = distance_for_angle(65, 40), distance_for_angle(65, 30)
    y40, y30 = screen + near * px, screen + far * px
    side = far * tan(radians(30))
    b = [rect(20, wall - 8, 440, 8, "panel"), sofa(cx, y30, 210)]
    b.append(path([(cx - half, screen), (cx + half, screen), (cx, y30)], "soft1", close=True))
    for sign in (-1, 1):
        b.append(path([(cx, screen), (cx + sign * side * px, y30)], "outline dash"))
    b.append(path([(cx - half, screen), (cx, y30), (cx + half, screen)], "line s1"))
    b.append(path([(cx - half, screen), (cx, y40), (cx + half, screen)], "line s2"))
    b.append(rect(cx - half, screen - 6, 2 * half, 6, "ink-dot", 1))
    b.append(text(cx + half + 10, screen + 4, T('65" TV, 1.44 m wide', 'TV 65", larga 1,44 m'), "ink"))
    b.append(dot(cx, y40, "f2", T(f"40° seat: {near:.2f} m", f"Posto a 40°: {num(near, '.2f')} m")))
    b.append(dot(cx, y30, "f1", T(f"30° seat: {far:.2f} m", f"Posto a 30°: {num(far, '.2f')} m")))
    b.append(text(cx + 28, y40 + 5, f"40°: {meters(near)}", "ink"))
    b.append(text(cx, y30 + 29, f"30°: {meters(far)}", "ink", "middle"))
    b.append(text(cx - side * px - 8, y30 - 62, T("30° off", "30° di"), anchor="middle"))
    b.append(text(cx - side * px - 8, y30 - 46, T("center", "lato"), anchor="middle"))
    b.append(text(cx + side * px + 6, y30 - 62, T(f"{side:.1f} m to", f"{num(side, '.1f')} m"), anchor="middle"))
    b.append(text(cx + side * px + 6, y30 - 46, T("the side", "di lato"), anchor="middle"))
    b.append(path([(20, y30 + 34), (20, y30 + 38), (120, y30 + 38), (120, y30 + 34)], "outline") + text(70, y30 + 28, "1 m", anchor="middle"))
    return chart(T(f'For a 65" TV, sit {near:.1f} to {far:.1f} m away', f'Con una TV da 65", siediti a {num(near, ".1f")}–{num(far, ".1f")} m'),
                 T("Seen from above, to scale. Dashed: limit for side seats", "Vista dall'alto, in scala. Tratteggio: limite per i posti laterali"), round(y30 + 60), b, SOFA_STYLE)


def height_chart():
    px, wall, floor = 100, 66, 326
    eye_x, y = wall + 8 + SEAT * px, lambda m: floor - m * px
    limit = SEAT * tan(radians(15))
    h = height(65)
    up = degrees(atan((HIGH_CENTER - EYE) / SEAT))
    b = [rect(wall - 8, y(2.5), 8, 250, "panel"), rect(wall - 8, floor, 414, 6, "panel")]
    b.append(path([(eye_x, y(EYE)), (wall + 8, y(EYE + limit)), (wall + 8, y(EYE - limit))], "soft3", close=True))
    b.append(path([(eye_x, y(EYE)), (wall + 8, y(EYE))], "line s3"))
    b.append(path([(eye_x, y(EYE)), (wall + 8, y(HIGH_CENTER))], "line s2 dash"))
    b.append(tip(T(f"Center {HIGH_CENTER} m from the floor: {up:.0f}° above the eyes", f"Centro a {num(HIGH_CENTER)} m da terra: {up:.0f}° sopra gli occhi"),
                 f'<rect class="hvh-high" x="{wall}" y="{y(HIGH_CENTER + h / 2):.1f}" width="7" height="{h * px:.1f}" rx="1.5"/>'))
    b.append(tip(T(f'65" TV with its center at eye height, {EYE} m', f'TV da 65" con il centro all\'altezza degli occhi, {num(EYE)} m'),
                 rect(wall + 9, y(EYE + h / 2), 7, h * px, "f3", 1.5)))
    b += [rect(wall, y(0.5), 38, 50, "panel", 3)]
    # sofa and viewer
    b += [rect(eye_x - 34, y(0.42), 92, 42, "panel", 6), rect(eye_x + 32, y(0.88), 26, 88, "panel", 8)]
    b.append(path([(eye_x + 16, y(0.98)), (eye_x + 22, y(0.5)), (eye_x - 28, y(0.5)), (eye_x - 30, y(0.03))], "hvh-body"))
    b.append(f'<circle class="hvh-head" cx="{eye_x + 11:.1f}" cy="{y(EYE):.1f}" r="12"/>')
    b.append(dot(eye_x, y(EYE), "f3", T(f"Eyes {EYE} m from the floor", f"Occhi a {num(EYE)} m da terra")))
    b.append(text(wall + 24, y(2.16), T(f"Above a fireplace: {up:.0f}° up", f"Sopra un camino: {up:.0f}° in su"), "ink"))
    b.append(text(wall + 26, y(EYE) - 9, T("Center at eye height", "Centro all'altezza degli occhi"), "ink"))
    b.append(text(wall + 26, y(0.9), T("Within 15° up or down", "Entro 15° in su o in giù"), "ink"))
    b.append(text(eye_x + 28, y(EYE) - 4, T("Eyes at ", "Occhi a ") + meters(EYE, ".2f"), "ink"))
    b.append(scale_bar(wall + 80, floor + 24, px))
    style = (".hc-chart .hvh-high{fill:var(--c-2)}"
             ".hc-chart .hvh-body{fill:none;stroke:var(--c-mute);stroke-width:13;stroke-linecap:round;stroke-linejoin:round}"
             ".hc-chart .hvh-head{fill:var(--c-mute)}")
    return chart(T("Put the center of the screen at eye height", "Il centro dello schermo va all'altezza degli occhi"),
                 T(f'65" TV seen from the side, seat at {SEAT} m, to scale', f'TV da 65" vista di lato, posto a {num(SEAT)} m, in scala'), 364, b, style)


LAMP = (0.95, 3.35)  # meters from the center of the screen: to the side, into the room


def light_chart():
    px, cx, wall, depth = 100, 240, 78, 4.0
    screen = wall + 14
    half = width(65) / 2
    at = lambda x, d: (cx + x * px, screen + d * px)
    back = mirror_half_width(65, SEAT, depth)
    hit = mirror_point(SEAT, *LAMP)
    b = [path([at(-half, 0), at(half, 0), at(back, depth), at(-back, depth)], "soft2", close=True)]
    b += [rect(20, wall - 8, 440, 8, "panel"), rect(12, wall - 8, 8, depth * px + 30, "panel"),
          rect(460, wall - 8, 8, depth * px + 30, "panel"), rect(12, at(0, depth)[1], 456, 8, "panel")]
    b.append(rect(cx - half * px - 20, wall, (2 * half * px) + 40, 9, "soft3", 4))
    b.append(tip(T("Light behind the TV, shining on the wall", "Luce dietro la TV, rivolta alla parete"), rect(cx - half * px + 12, wall + 3, 2 * half * px - 24, 4, "f3", 2)))
    b.append(rect(cx - half * px, screen - 5, 2 * half * px, 6, "ink-dot", 1))
    # sofa
    sx, sy = at(0, SEAT)
    b.append(sofa(sx, sy, 176))
    # window behind the sofa, window at the side
    wx, wy = at(-1.35, depth)
    b.append(tip(T("Window behind the sofa: mirrored in the screen", "Finestra dietro il divano: si specchia nello schermo"), rect(wx, wy, 110, 8, "f2")))
    b.append(tip(T("Side window: no mirror image, but its light still grays the blacks", "Finestra di lato: non si specchia, ma la sua luce schiarisce i neri"), rect(460, at(0, 0.9)[1], 8, 110, "hrl-window")))
    # the ray from the lamp to the eye
    b.append(path([at(*LAMP), at(hit, 0), at(0, SEAT)], "line s2"))
    b.append(path([at(hit, 0), at(hit, 0.75)], "outline dash"))
    b.append(dot(*at(*LAMP), "f2", T("Lamp behind the sofa: you see it in the screen", "Lampada dietro il divano: la vedi nello schermo")))
    b.append(dot(*at(-1.75, 0.35), "f3", T("Shaded lamp beside the TV: the screen cannot mirror it", "Lampada schermata accanto alla TV: lo schermo non può specchiarla")))
    b.append(dot(*at(0, SEAT), "ink-dot", T("Your eyes", "I tuoi occhi")))
    b.append(text(cx - half * px - 27, wall + 14, T("Light behind the TV", "Luce dietro la TV"), "ink", "end"))
    b.append(text(30, at(0, 0.35)[1] + 26, T("Lamp beside", "Lampada accanto"), "ink"))
    b.append(text(30, at(0, 0.35)[1] + 42, T("the TV: fine", "alla TV: va bene"), "ink"))
    b.append(text(452, at(0, 1.3)[1], T("Side window:", "Finestra di lato:"), "ink", "end"))
    b.append(text(452, at(0, 1.3)[1] + 16, T("use a curtain", "metti una tenda"), "ink", "end"))
    b.append(text(cx, at(0, SEAT)[1] + 29, T("You", "Tu"), "ink", "middle"))
    b.append(text(at(*LAMP)[0] - 14, at(*LAMP)[1] + 5, T("Lamp: move it", "Lampada: spostala"), "ink", "end"))
    b.append(text(wx, wy - 9, T("Window: mirrored", "Finestra: si specchia"), "ink"))
    b.append(text(18, wy + 28, T("Orange area: everything in it can appear in the screen.", "Zona arancione: ciò che contiene può apparire nello schermo.")))
    style = SOFA_STYLE + ".hc-chart .hrl-window{fill:var(--c-mute)}"
    return chart(T("Lights behind you end up in the picture", "Le luci alle tue spalle finiscono nell'immagine"),
                 T('Seen from above, to scale: 65" TV, seat at 2.7 m', 'Vista dall\'alto, in scala: TV da 65", posto a 2,7 m'), wy + 44, b, style)


CHARTS = {"tv-distance": distance_chart, "sofa-plan": plan_chart, "tv-height": height_chart, "room-light": light_chart}
