"""Shared parts of the charts: colors, text in two languages, and small drawing helpers."""
from html import escape

WIDTH = 480
LANG = "en"  # set by build_charts.py before each language is drawn

STYLE = """
.hc-chart{--c-bg:#ffffff;--c-ink:#17233a;--c-mute:#56627a;--c-grid:#dde3ec;--c-1:#2075d6;--c-2:#f47230;--c-3:#00b894;font-family:Inter,system-ui,"Segoe UI",Roboto,sans-serif}
@media screen and (prefers-color-scheme:dark){.hc-chart{--c-bg:#10131b;--c-ink:#eceef5;--c-mute:#a3abbd;--c-grid:#2a3040;--c-1:#2675d8;--c-2:#e76624;--c-3:#00a888}}
.hc-chart .bg{fill:var(--c-bg)}
.hc-chart text{fill:var(--c-mute);font-size:12.5px}
.hc-chart .title{fill:var(--c-ink);font-size:15px;font-weight:600}
.hc-chart .ink{fill:var(--c-ink);font-weight:600}
.hc-chart .clear{paint-order:stroke;stroke:var(--c-bg);stroke-width:4px;stroke-linejoin:round}
.hc-chart .on1{fill:#ffffff;font-weight:600}
.hc-chart .on2{fill:#1a1005;font-weight:600}
.hc-chart .grid{stroke:var(--c-grid);stroke-width:1;fill:none}
.hc-chart .line{stroke-width:2;fill:none;stroke-linejoin:round;stroke-linecap:round}
.hc-chart .hit{fill:transparent}
.hc-chart .s1{stroke:var(--c-1)}.hc-chart .s2{stroke:var(--c-2)}.hc-chart .s3{stroke:var(--c-3)}
.hc-chart .f1{fill:var(--c-1)}.hc-chart .f2{fill:var(--c-2)}.hc-chart .f3{fill:var(--c-3)}
.hc-chart .outline{stroke:var(--c-mute);stroke-width:1.5;fill:none}
.hc-chart .ink-dot{fill:var(--c-ink)}
.hc-chart .soft1{fill:var(--c-1);opacity:.18}.hc-chart .soft2{fill:var(--c-2);opacity:.18}.hc-chart .soft3{fill:var(--c-3);opacity:.18}
.hc-chart .panel{fill:var(--c-grid)}.hc-chart .black{fill:#000000}.hc-chart .white{fill:#ffffff}
.hc-chart .dash{stroke-dasharray:5 4}
.hc-chart .dot{stroke:var(--c-bg);stroke-width:2}
"""


def T(en, it):
    """The text in the language being drawn."""
    return it if LANG == "it" else en


def num(value, spec="g"):
    """A number as people write it: 1,000.5 in English, 1.000,5 in Italian."""
    s = format(value, spec)
    return s.translate(str.maketrans(",.", ".,")) if LANG == "it" else s


def text(x, y, content, cls="", anchor="start"):
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x:.1f}" y="{y:.1f}"{c} text-anchor="{anchor}">{escape(content)}</text>'


def path(points, cls, close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    return f'<path class="{cls}" d="{d}"/>'


def dot(x, y, cls, tip):
    """A marker with a larger invisible target, so the tip is easy to reach."""
    return (f'<g><title>{escape(tip)}</title><circle class="hit" cx="{x:.1f}" cy="{y:.1f}" r="14"/>'
            f'<circle class="dot {cls}" cx="{x:.1f}" cy="{y:.1f}" r="5"/></g>')


def legend(x, y, items, step=20):
    out = []
    for i, (cls, label) in enumerate(items):
        yy = y + i * step
        out.append(f'<path class="line {cls}" d="M{x} {yy}h20"/>' + text(x + 27, yy + 4.5, label, "clear"))
    return "".join(out)


def chart(title, subtitle, height, body, style=""):
    """A finished chart. Extra style rules apply to the whole web page: start them with .hc-chart and a name of your own."""
    label = escape(f"{title}. {subtitle}", quote=True)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="hc-chart" viewBox="0 0 {WIDTH} {height}" '
            f'width="{WIDTH}" height="{height}" role="img" aria-label="{label}">\n<style>{STYLE}{style}</style>\n'
            f'<rect class="bg" width="{WIDTH}" height="{height}" rx="12"/>\n'
            + text(18, 28, title, "title") + text(18, 47, subtitle) + "\n"
            + "\n".join(body) + "\n</svg>\n")


# ---- Room scenes: the same sofa, viewer and speakers in every figure ----

SCENE_STYLE = (".hc-chart .scene-seat{fill:var(--c-grid);opacity:.55}"
               ".hc-chart .scene-body{fill:none;stroke:var(--c-mute);stroke-linecap:round;stroke-linejoin:round}"
               ".hc-chart .scene-head{fill:var(--c-mute)}")


def rect(x, y, w, h, cls, rx=0):
    return f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:g}"/>'


def tip(content, body):
    return f"<g><title>{escape(content)}</title>{body}</g>"


def sofa(cx, eyes, w, px=100):
    """A sofa seen from above, 90 cm deep, with the eyes 50 cm behind its front edge. `px` is one meter; `w` is in pixels."""
    k = px / 100
    front = eyes - 50 * k
    return "".join((rect(cx - w / 2 + 14 * k, front, w - 28 * k, 62 * k, "scene-seat", 5 * k),
                    rect(cx - w / 2, front + 58 * k, w, 32 * k, "panel", 8 * k),
                    rect(cx - w / 2, front + 4 * k, 18 * k, 80 * k, "panel", 8 * k),
                    rect(cx + w / 2 - 18 * k, front + 4 * k, 18 * k, 80 * k, "panel", 8 * k)))


def viewer(eye_x, floor, eye, px=100):
    """A person on a sofa seen from the side, looking left. `eye` is the height of the eyes in meters."""
    k = px / 100
    y = lambda m: floor - m * px
    return "".join((rect(eye_x - 34 * k, y(0.42), 92 * k, 42 * k, "panel", 6 * k), rect(eye_x + 32 * k, y(0.88), 26 * k, 88 * k, "panel", 8 * k),
                    path([(eye_x + 16 * k, y(eye - 0.17)), (eye_x + 22 * k, y(0.5)), (eye_x - 28 * k, y(0.5)), (eye_x - 30 * k, y(0.03))], "scene-body")
                    .replace("/>", f' stroke-width="{13 * k:.1f}"/>'),
                    f'<circle class="scene-head" cx="{eye_x + 11 * k:.1f}" cy="{y(eye):.1f}" r="{12 * k:.1f}"/>'))
