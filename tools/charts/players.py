"""Charts for settings/players.md: what a streaming box does to a film, and how much data HDMI carries."""
from html import escape

from .kit import T, chart, num, text

# Total picture size in pixels, hidden borders included, by frame rate (CTA-861 timings for 3840 x 2160).
TOTAL_SIZE = {24: (5500, 2250), 25: (5280, 2250), 30: (4400, 2250), 50: (5280, 2250), 60: (4400, 2250)}
CHANNELS = 3
BITS_ON_THE_WIRE = 10  # HDMI up to 2.0 sends 8 bits of picture as 10 bits, on each channel
CABLES = {"High Speed": 10.2, "Premium High Speed": 18.0, "Ultra High Speed": 48.0}  # Gbps, HDMI.org


def hdmi_gbps(hz, bits=8, chroma="4:2:2"):
    """Gbps on the cable for a 4K picture, without compression.

    4:2:2 takes the same room at 8, 10 and 12 bits; 4:4:4 grows with the bits; 4:2:0 is half of 4:4:4 and exists at 50 and 60 Hz only.
    """
    width, height = TOTAL_SIZE[hz]
    size = {"4:2:2": 1.0, "4:4:4": bits / 8, "4:2:0": bits / 16}[chroma]
    return width * height * hz * CHANNELS * BITS_ON_THE_WIRE * size / 1e9


BOX_W, BOX_H = 126, 62
BOX_X = (18, 177, 336)


def _row(y, heading, boxes, changed):
    """One route from film to TV: three boxes with arrows. Boxes in `changed` get the warning color."""
    out = [text(18, y, heading, "ink")]
    top = y + 12
    for i, (x, (name, first, second)) in enumerate(zip(BOX_X, boxes)):
        cls = "soft2" if i in changed else "soft1"
        out.append(f'<rect class="{cls}" x="{x}" y="{top}" width="{BOX_W}" height="{BOX_H}" rx="8"/>')
        middle = x + BOX_W / 2
        out.append(text(middle, top + 19, name, "ink", "middle"))
        out.append(text(middle, top + 37, first, "", "middle"))
        out.append(text(middle, top + 53, second, "", "middle"))
        if i:
            tip = x - 5
            out.append(f'<path class="outline" d="M{x - 28} {top + BOX_H / 2}H{tip}m-6 -5l6 5l-6 5"/>')
    return out


def signal_chain():
    film = (T("Film", "Film"), T("24 frames/s", "24 fotogrammi/s"), "SDR")
    body = _row(80, T("Matching on", "Adattamento attivo"), [
        film,
        (T("Box", "Lettore"), T("changes nothing", "non cambia nulla"), T("sends 24 Hz, SDR", "invia 24 Hz, SDR")),
        (T("TV", "TV"), T("even motion", "moto regolare"), T("SDR picture mode", "modalità SDR")),
    ], ())
    body += _row(192, T("Matching off, box fixed at 60 Hz and HDR", "Adattamento spento, lettore fisso a 60 Hz e HDR"), [
        film,
        (T("Box", "Lettore"), T("repeats frames", "ripete fotogrammi"), T("turns SDR into HDR", "da SDR a HDR")),
        (T("TV", "TV"), T("uneven motion", "moto irregolare"), T("HDR picture mode", "modalità HDR")),
    ], (1, 2))
    return chart(T("Let the box pass the film on unchanged", "Il lettore deve passare il film senza cambiarlo"),
                 T("The same film through the same box. Simplified", "Lo stesso film con lo stesso lettore. Semplificato"),
                 284, body)


BAR_X, BAR_MAX = 18, 48.0
BAR_SCALE = 444 / BAR_MAX  # pixels for one Gbps


def _bar(y, cls, label, value, decimals):
    unit = T("Gbps", "Gbit/s")
    shown = f"{num(value, decimals)} {unit}"
    width = value * BAR_SCALE
    out = [text(BAR_X, y, label),
           f'<g><title>{escape(f"{label}: {shown}")}</title>'
           f'<rect class="{cls}" x="{BAR_X}" y="{y + 7}" width="{width:.1f}" height="18" rx="3"/></g>']
    if width > 380:
        out.append(text(BAR_X + width - 8, y + 20.5, shown, "on1", "end"))
    else:
        out.append(text(BAR_X + width + 7, y + 20.5, shown, "ink"))
    return out


def hdmi_bandwidth():
    body = [text(18, 76, T("What the picture needs", "Quanto serve all'immagine"), "ink")]
    body += _bar(96, "f2", T("Film: 4K HDR at 24 Hz", "Film: 4K HDR a 24 Hz"), hdmi_gbps(24), ".1f")
    body += _bar(140, "f2", T("Menus, TV and sport: 4K HDR at 50 or 60 Hz", "Menu, TV e sport: 4K HDR a 50 o 60 Hz"),
                 hdmi_gbps(60), ".1f")
    body.append(text(18, 198, T("What the cable is made for", "Per quanto è fatto il cavo"), "ink"))
    for i, (name, gbps) in enumerate(CABLES.items()):
        body += _bar(218 + 44 * i, "f1", name, gbps, "g")
    return chart(T("A film needs a fifth of what the fastest cable carries", "A un film basta un quinto della banda del cavo più veloce"),
                 T("Data on the HDMI cable, to scale. Calculated for 4:2:2 color", "Dati sul cavo HDMI, in scala. Calcolo per colore 4:2:2"),
                 346, body)


CHARTS = {"signal-chain": signal_chain, "hdmi-bandwidth": hdmi_bandwidth}
