"""Privacy charts: how content recognition works, how much it sends, and three ways to connect a TV.

  acr-flow     data sent with a fingerprint: LG's statement of 12 September 2026, and the unencrypted messages of one
               Hisense VIDAA TV read by G. Werneck (November 2026)
  acr-traffic  Anselmi et al., ACM IMC 2024 (arXiv 2409.06203), tables 2 and 4: kilobytes to and from the ACR
               servers in one hour, logged in and opted in
  tv-network   simplified drawing, no measured data
"""
from .kit import T, chart, num, path, text

# Kilobytes in one hour, one row per server. None = no traffic seen.
# Order of the columns: idle, antenna, free channels, Netflix/YouTube, HDMI, screen casting.
SCENARIOS = ("idle", "antenna", "free", "apps", "hdmi", "cast")
TRAFFIC = {
    ("LG", "UK"): [(264.7, 4759.7, 262.8, 264.3, 4296.5, 266.2)],
    ("Samsung", "UK"): [(None, 440.9, 8.5, 8.6, 204.8, 30.3), (None, None, 11.1, 11.3, 11.0, 11.7),
                        (9.5, 10.8, 9.2, 8.9, 9.3, 10.0), (176.9, 298.4, 125.4, 161.6, 162.3, None)],
    ("LG", "US"): [(215.3, 4583.2, 4948.3, 214.9, 4125.0, 240.4)],
    ("Samsung", "US"): [(None, 184.4, 176.6, None, 148.5, None), (10.5, 10.5, None, 9.7, 19.7, 10.1),
                        (143.5, 253.2, 237.4, 156.1, 224.8, 172.1)],
}


def total(brand, country, scenario):
    """All the ACR servers of one TV together, in kilobytes for one hour."""
    i = SCENARIOS.index(scenario)
    return sum(row[i] or 0 for row in TRAFFIC[brand, country])


def box(x, y, w, h, cls="panel", rx=8):
    return f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}"/>'


def arrow(x1, y1, x2, y2, cls="outline"):
    """A straight arrow, across or down."""
    head = [(x2 - 6, y2 - 6), (x2, y2), (x2 + 6, y2 - 6)] if x1 == x2 else [(x2 - 6, y2 - 6), (x2, y2), (x2 - 6, y2 + 6)]
    return path([(x1, y1), (x2, y2)], cls) + path(head, cls)


# 1. How it works ---------------------------------------------------------------------------------

def flow_chart():
    left, w = 18, 444
    b = [box(left, 64, w, 164, "outline", 12), text(34, 87, T("IN YOUR HOME", "IN CASA TUA")),
         box(34, 100, 176, 62), text(122, 126, T("Picture or sound", "Immagine o suono"), "ink", "middle"),
         text(122, 146, T("antenna, HDMI, some apps", "antenna, HDMI, alcune app"), "", "middle"),
         arrow(214, 131, 264, 131),
         box(270, 100, 176, 62, "f1"), text(358, 126, T("Fingerprint", "Impronta"), "on1", "middle"),
         text(358, 146, T("made inside the TV", "calcolata nella TV"), "on1", "middle"),
         text(34, 191, T("Stays here:", "Resta qui:"), "ink"),
         text(34, 210, T("the picture and the sound", "l'immagine e il suono")),
         arrow(358, 166, 358, 350, "line s1"),
         box(left, 249, 322, 48, "soft1"),
         text(30, 269, T("Goes out: fingerprint, ID of the TV, time,", "Esce: impronta, codice della TV, ora,"), "ink"),
         text(30, 288, T("input in use, your internet address", "ingresso in uso, indirizzo internet"), "ink"),
         box(left, 318, w, 150, "outline", 12), text(34, 341, T("ON THE COMPANY'S SERVERS", "SUI SERVER DELL'AZIENDA")),
         box(270, 354, 176, 62), text(358, 380, T("Match", "Confronto"), "ink", "middle"),
         text(358, 400, T("with a library of titles", "con un archivio di titoli"), "", "middle"),
         path([(266, 385), (216, 385)], "outline") + path([(222, 379), (216, 385), (222, 391)], "outline"),
         box(34, 354, 176, 62), text(122, 380, T("Viewing history", "Cronologia di visione"), "ink", "middle"),
         text(122, 400, T("title, channel, ad, time", "titolo, canale, spot, ora"), "", "middle"),
         text(34, 445, T("Used for: ads aimed at your household, audience figures",
                         "Serve per: pubblicità mirata alla tua casa, dati di ascolto"))]
    return chart(T("The TV sends a fingerprint, not the picture", "La TV manda un'impronta, non l'immagine"),
                 T("How content recognition (ACR) works, simplified", "Come funziona il riconoscimento (ACR), semplificato"),
                 484, b)


# 2. How much it sends ----------------------------------------------------------------------------

BAR = 112                     # width in the drawing of the longest bar
PANELS = (("UK", 134), ("US", 306))


def longest():
    return max(total(brand, country, s) for brand, country in TRAFFIC for s in SCENARIOS)


def whole_kb(kb):
    """Rounded with halves going up, as people do: 4,296.5 becomes 4,297."""
    return num(int(kb + 0.5), ",")


def bar_width(kb):
    return kb / longest() * BAR


def traffic_chart():
    names = {
        "antenna": T("Antenna", "Antenna"), "hdmi": T("HDMI", "HDMI"),
        "free": T("Free channels", "Canali gratuiti"), "apps": T("Netflix, YouTube", "Netflix, YouTube"),
        "cast": T("Screen casting", "Schermo condiviso"), "idle": T("Home screen", "Schermata Home"),
    }
    b = [box(18, 63, 12, 12, "f1", 3), text(36, 73.5, "LG"), box(74, 63, 12, 12, "f2", 3), text(92, 73.5, "Samsung")]
    for country, x in PANELS:
        b.append(text(x, 100, T(f"TV in the {country}", {"UK": "TV nel Regno Unito", "US": "TV negli Stati Uniti"}[country]), "ink"))
    for i, scenario in enumerate(("antenna", "hdmi", "free", "apps", "cast", "idle")):
        y = 114 + i * 42
        b.append(text(18, y + 19, names[scenario]))
        for country, x in PANELS:
            for j, (brand, cls) in enumerate((("LG", "f1"), ("Samsung", "f2"))):
                kb = total(brand, country, scenario)
                w, yy = bar_width(kb), y + j * 15
                tip = f"{brand}, {names[scenario]}: {whole_kb(kb)} KB"
                b += [f'<rect class="{cls}" x="{x}" y="{yy}" width="{w:.1f}" height="12"><title>{tip}</title></rect>',
                      text(x + w + 5, yy + 10.5, whole_kb(kb))]
    b += [text(18, 388, T("After opting out, the same TVs sent nothing to these servers.",
                          "Dopo il rifiuto, le stesse TV non hanno mandato nulla a questi server.")),
          text(18, 407, T("A 2026 test found that some brands still do.", "Un test del 2026 ha trovato marche che lo fanno ancora."))]
    return chart(T("With antenna and HDMI, tracking traffic jumps", "Con antenna e HDMI cresce il traffico di tracciamento"),
                 T("KB in one hour to and from ACR servers. Measured, ACM IMC 2024",
                   "KB in un'ora da e verso i server ACR. Misure, ACM IMC 2024"), 424, b)


# 3. Three ways to connect ------------------------------------------------------------------------

def network_chart():
    w, gap = 140, 12
    columns = (
        (T("Main network", "Rete principale"), True, True,
         (T("The TV can see", "La TV può vedere"), T("your other devices", "gli altri dispositivi"))),
        (T("Guest network", "Rete ospiti"), True, False,
         (T("Tracking goes on,", "Il tracciamento resta,"), T("your devices hidden", "dispositivi nascosti"))),
        (T("Offline + box", "Offline + box"), False, False,
         (T("The TV sends nothing.", "La TV non manda nulla."), T("The box can", "Il box può farlo"))),
    )
    b = []
    for i, (name, online, sees, notes) in enumerate(columns):
        x = 18 + i * (w + gap)
        mid = x + w / 2
        b += [text(mid, 80, name, "ink", "middle"),
              box(x, 94, w, 36), text(mid, 117, "Internet", "", "middle"),
              box(x, 282, w, 44), text(mid, 301, T("Phones, computers,", "Telefoni, computer,"), "", "middle"),
              text(mid, 318, T("network drives", "dischi di rete"), "", "middle")]
        links = [(mid, 134, 182, online), (mid, 230, 278, sees)]
        if online:
            b += [box(x, 186, w, 40, "f1"), text(mid, 211, "TV", "on1", "middle")]
        else:  # the box next to the TV takes its place on the network
            tv, player = x + 31, x + w - 31
            b += [box(x, 186, 62, 40, "f1"), text(tv, 211, "TV", "on1", "middle"),
                  box(x + w - 62, 186, 62, 40), text(player, 211, "Box", "ink", "middle"), path([(x + 62, 206), (x + w - 62, 206)], "outline")]
            links = [(tv, 134, 182, False), (tv, 230, 278, False), (player, 134, 182, True), (player, 230, 278, True)]
        for mid, y1, y2, open_ in links:
            if open_:
                b.append(path([(mid, y1), (mid, y2)], "line s1") + path([(mid - 6, y1 + 6), (mid, y1), (mid + 6, y1 + 6)], "line s1")
                         + path([(mid - 6, y2 - 6), (mid, y2), (mid + 6, y2 - 6)], "line s1"))
            else:
                c = (y1 + y2) / 2
                b.append(path([(mid, y1), (mid, y2)], "outline dash") + path([(mid - 8, c - 8), (mid + 8, c + 8)], "line s2")
                         + path([(mid - 8, c + 8), (mid + 8, c - 8)], "line s2"))
        b += [text(x + w / 2, 350 + 18 * n, note, "", "middle") for n, note in enumerate(notes)]
    return chart(T("Only an offline TV sends nothing", "Solo una TV offline non manda nulla"),
                 T("What the TV can reach in each setup, simplified", "Che cosa raggiunge la TV in ogni caso, semplificato"),
                 386, b)


CHARTS = {"acr-flow": flow_chart, "acr-traffic": traffic_chart, "tv-network": network_chart}
