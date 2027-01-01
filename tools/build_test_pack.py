"""Make the test pack: short clips that show what a TV, a box or a soundbar really does with each format.

Every picture and sound is computed here from the published formulas; nothing is copied from other test clips.

Run:    python tools/build_test_pack.py --zip [OUT.zip]     pack the finished clips (Python only; the site build does this)
        python tools/build_test_pack.py --heavy FOLDER      write the heavy clips, too large for the repository (Python only)
        python tools/build_test_pack.py --atmos FOLDER      download Dolby's own Atmos clips, for your tests only (80 MB)
        python tools/build_test_pack.py --make [NAME ...]   make the clips again, all or only those whose path contains NAME

Making the clips needs numpy, ffmpeg (libx264, libx265, SVT-AV1, libaom, libvpx, vvenc) and two free programs:
- dovi_tool (https://github.com/quietvoid/dovi_tool) for Dolby Vision, in the PATH or in the DOVI_TOOL variable;
- dcaxll (https://github.com/tinof/NuvioTV-Fork, ffmpeg-decoder-downmix/src/main/jni/dcaxll, LGPL-2.1-or-later) for DTS-HD MA:
  dcaxll_enc.c compiled as a shared library, its path in the DCAXLL variable.

Hidden words: several clips hold words that can be read only when a format is really decoded, or only when something is wrong.
How each one works is explained where it is drawn, and on the page wiki/16-test-files.md.

Sources of the numbers: PQ and HLG curves, BT.2020 matrix: ITU-R BT.2100. Dolby Vision profile 5 matrices: read from
the metadata of a test file by the Jellyfin project (CC BY-SA 4.0), kept in test_pack/dolby-vision-5-rpu.bin.
License of the clips: CC BY-SA 4.0.
"""
import ctypes
import functools
import json
import math
import os
import struct
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_patterns as bp  # noqa: E402  (lettering and the five basic patterns)
import dolby_vision_curves  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "assets/test-pack"
ARCHIVE = "home-cinema-test-pack.zip"
TOP = "home-cinema-test-pack"
RPU5 = Path(__file__).resolve().parent / "test_pack/dolby-vision-5-rpu.bin"
HEAVY = Path(__file__).resolve().parent / "test_pack"  # one second of each heavy clip: heavy-40.mp4, heavy-80.mp4
HEAVY_RATES, HEAVY_SECONDS = (40, 80), 10
W, H = 3840, 2160
EDGE = 240

# What the pack holds -----------------------------------------------------------------------------
# path: (title, what you must see or hear in English, the same in Italian)

LOST = ("It plays, and LOST FRAMES cannot be read in the gray box. If you read it, the device drops pictures.",
        "Parte, e nel riquadro grigio non si legge LOST FRAMES. Se la leggi, l'apparecchio perde immagini.")
CLIPS = {
    "2-hdr/hdr10-levels.mp4": (
        "HDR10 levels", "HDR badge. Every shadow bar from 0.1 nits up is visible. Bright bars that vanish into the strip are details your TV clips.",
        "Logo HDR. Si vedono tutte le barre scure da 0,1 nit in su. Le barre chiare che spariscono nella striscia sono dettagli che la TV taglia."),
    "2-hdr/hdr10-says-1000-nits.mp4": (
        "HDR10, label of 1,000 nits", "Compare with the next file: same picture, different label.",
        "Confrontalo con il file seguente: stessa immagine, etichetta diversa."),
    "2-hdr/hdr10-says-10000-nits.mp4": (
        "HDR10, label of 10,000 nits", "If it looks darker than the previous file, the TV uses the HDR10 label.",
        "Se \u00e8 pi\u00f9 scuro del file precedente, la TV usa l'etichetta HDR10."),
    "2-hdr/hdr10-hidden-text.mp4": (
        "HDR10, hidden words", "From your seat, no clear NOT HDR in the top box. The words 10 and BIT must be equally faint: if one is clear and the other missing, only 8 bits are left.",
        "Dal divano, nel riquadro in alto non si legge bene NOT HDR. Le parole 10 e BIT devono essere ugualmente deboli: se una \u00e8 netta e l'altra manca, restano solo 8 bit."),
    "2-hdr/hdr10plus-hidden-text.mp4": (
        "HDR10+, hidden words", "HDR10+ OK lights up every 3 seconds: HDR10+ is really used. Always almost invisible: it plays as HDR10.",
        "HDR10+ OK si accende ogni 3 secondi: l'HDR10+ viene usato davvero. Sempre quasi invisibile: viene letto come HDR10."),
    "2-hdr/dolby-vision-8.1-hidden-text.mp4": (
        "Dolby Vision 8.1, hidden words", "Green words DOLBY VISION OK: it is really decoded. White words HDR10 ONLY: it is not.",
        "Scritta verde DOLBY VISION OK: viene decodificato davvero. Scritta bianca HDR10 ONLY: no."),
    "2-hdr/hdr10plus-a-b.mp4": (
        "HDR10+, scenes A and B", "HDR10+ badge. If the brightness jumps when the letter changes, HDR10+ is really used.",
        "Logo HDR10+. Se la luminosit\u00e0 salta quando cambia la lettera, l'HDR10+ viene usato davvero."),
    "2-hdr/dolby-vision-8.1-a-b.mp4": (
        "Dolby Vision 8.1, scenes A and B", "Dolby Vision badge. If the brightness jumps with the letter, Dolby Vision is really used.",
        "Logo Dolby Vision. Se la luminosit\u00e0 salta con la lettera, il Dolby Vision viene usato davvero."),
    "2-hdr/dolby-vision-5-colors.mp4": (
        "Dolby Vision 5, colors", "Green words DOLBY VISION OK, and patches in this order: skin, blue, green, red, yellow, gray. No words, purple and green patches: not decoded.",
        "Scritta verde DOLBY VISION OK, e riquadri in quest'ordine: pelle, blu, verde, rosso, giallo, grigio. Nessuna scritta, riquadri viola e verdi: non decodificato."),
    "2-hdr/hlg-levels.mp4": (
        "HLG levels", "HDR or HLG badge. The steps climb without jumps; grays are gray.",
        "Logo HDR o HLG. I gradini salgono senza salti; i grigi sono grigi."),
    "3-codecs/mpeg2-1080p25.mpg": ("MPEG-2", "", ""),
    "3-codecs/h264-1080p24.mp4": ("H.264", "", ""),
    "3-codecs/h264-4k24.mp4": ("H.264 in 4K", "", ""),
    "3-codecs/hevc-8bit-4k24.mp4": ("HEVC, 8 bits", "", ""),
    "3-codecs/hevc-10bit-4k24.mp4": ("HEVC, 10 bits", "", ""),
    "3-codecs/hevc-10bit-4k60.mp4": ("HEVC, 10 bits, 60 fps",) + LOST,
    "3-codecs/vp9-4k30.webm": ("VP9", "", ""),
    "3-codecs/av1-10bit-4k24.mp4": ("AV1, 10 bits", "", ""),
    "3-codecs/av1-10bit-4k60.mp4": ("AV1, 10 bits, 60 fps",) + LOST,
    "3-codecs/av1-hdr10-4k24.mp4": ("AV1 with HDR10", "", ""),
    "3-codecs/av1-film-grain-4k24.mp4": (
        "AV1 film grain", "FILM GRAIN appears in letters made of moving sand: the grain is drawn. An even gray: the player skips it.",
        "Compare FILM GRAIN in lettere fatte di sabbia in movimento: la grana viene disegnata. Grigio uniforme: il lettore la salta."),
    "3-codecs/vvc-4k24.mp4": ("VVC (H.266)", "", ""),
    "4-motion/motion-23.976.mp4": ("23.976 fps", "", ""),
    "4-motion/motion-24.mp4": ("24 fps", "", ""),
    "4-motion/motion-25.mp4": ("25 fps", "", ""),
    "4-motion/motion-30.mp4": ("30 fps", "", ""),
    "4-motion/motion-50.mp4": ("50 fps", "", ""),
    "4-motion/motion-60.mp4": ("60 fps", "", ""),
    "4-motion/pan-24.mp4": (
        "Slow pan, 24 fps", "The film test. The steps must all be equal. If they are uneven, turn on the frame-rate match of the box, and Real Cinema or Film mode on the TV.",
        "La prova dei film. I passi devono essere tutti uguali. Se zoppicano, attiva l'adattamento della frequenza sul box, e Cinema reale o Film mode sulla TV."),
    "4-motion/pan-25.mp4": (
        "Slow pan, 25 fps", "The same for European series and TV channels. Equal steps: the TV gets 50 Hz.",
        "Lo stesso per serie europee e canali TV. Passi uguali: alla TV arrivano 50 Hz."),
    "4-motion/pan-23.976-long.mp4": (
        "Slow pan, 23.976 fps, 90 seconds", "The speed of many streaming films. One single hitch every 40 seconds or so is a rounding of the box: harmless.",
        "La velocit\u00e0 di molti film in streaming. Un solo scatto ogni 40 secondi circa \u00e8 un arrotondamento del box: innocuo."),
    "4-motion/faults-60.mp4": (
        "Five motion faults, with the remedy", "Examples to learn from. Watch pan-24, then this: the fault that looks the same is yours, and the screen says what to change.",
        "Esempi per imparare. Guarda pan-24, poi questo: il difetto che gli somiglia \u00e8 il tuo, e lo schermo dice che cosa cambiare."),
    "4-motion/sharp-motion-60.mp4": (
        "Sharpness in motion", "Read the moving words, with LED Motion Clear, Clear Motion or black frame insertion off and then on.",
        "Leggi le parole in movimento, con LED Motion Clear, Clear Motion o inserimento di fotogrammi neri spento e poi acceso."),
    "5-processing/detail-540p.mp4": ("Detail, 540p", "", ""),
    "5-processing/detail-720p.mp4": ("Detail, 720p", "", ""),
    "5-processing/detail-1080p.mp4": ("Detail, 1080p", "", ""),
    "5-processing/detail-2160p.mp4": ("Detail, 2160p (4K)", "", ""),
    "5-processing/pixel-exact-2160p.mp4": (
        "Pixel by pixel", "From your seat you see an even gray. If you read NOT 4K, something on the way scales or sharpens the picture.",
        "Dal divano vedi un grigio uniforme. Se leggi NOT 4K, qualcosa lungo la strada ridimensiona l'immagine o ne aumenta la nitidezza."),
    "5-processing/constant-center.mp4": (
        "Constant center", "Only the surroundings change. If the center changes too, a picture enhancer is at work.",
        "Cambia solo il contorno. Se cambia anche il centro, \u00e8 attivo un miglioramento immagine."),
    "6-sound/pcm-2.0.mkv": ("PCM stereo", "", ""),
    "6-sound/pcm-5.1.mkv": ("PCM 5.1", "", ""),
    "6-sound/pcm-7.1.mkv": ("PCM 7.1", "", ""),
    "6-sound/aac-5.1.mp4": ("AAC 5.1", "", ""),
    "6-sound/flac-5.1.mkv": ("FLAC 5.1", "", ""),
    "6-sound/dolby-digital-5.1.mp4": ("Dolby Digital 5.1", "", ""),
    "6-sound/dolby-digital-plus-5.1.mp4": ("Dolby Digital Plus 5.1", "", ""),
    "6-sound/dolby-truehd-5.1.mkv": ("Dolby TrueHD 5.1", "", ""),
    "6-sound/dts-5.1.mkv": ("DTS 5.1", "", ""),
    "6-sound/dts-hd-ma-5.1.mkv": ("DTS-HD Master Audio 5.1", "", ""),
    "6-sound/quiet-and-loud.mp4": (
        "Quiet and loud", "Eight steps, each clearly louder than the one before. If the last ones are alike, turn off night mode and automatic volume.",
        "Otto gradini, ognuno chiaramente pi\u00f9 forte del precedente. Se gli ultimi sono uguali, spegni la modalit\u00e0 notte e il volume automatico."),
    "6-sound/bass-steps.mp4": (
        "Bass, 200 to 25 Hz", "Ten steps, lower and lower. One that vanishes between two that you hear: move the subwoofer or change the crossover.",
        "Dieci gradini, sempre pi\u00f9 bassi. Se uno sparisce fra due che senti: sposta il subwoofer o cambia la frequenza di taglio."),
    "6-sound/lip-sync-pcm.mkv": (
        "Lip sync, PCM", "Flash and click must come together.", "Lampo e clic devono arrivare insieme."),
    "6-sound/lip-sync-dolby-digital.mp4": (
        "Lip sync, Dolby Digital", "Flash and click must come together.", "Lampo e clic devono arrivare insieme."),
    "7-settings/black-words.mp4": (
        "Words in the black", "In the dark you read 4 %, and if possible 2 %. Missing: raise Brightness, the black level. All missing, or BLACK TOO HIGH: first the HDMI black level on Auto.",
        "Al buio leggi 4 %, e se possibile 2 %. Mancano: alza la Luminosit\u00e0, cio\u00e8 il livello del nero. Mancano tutte, o leggi BLACK TOO HIGH: prima il nero HDMI su Auto."),
    "7-settings/white-words.mp4": (
        "Words in the white", "You read all three words. One is missing: lower Contrast until it comes back.",
        "Leggi tutte e tre le scritte. Ne manca una: abbassa il Contrasto finch\u00e9 torna."),
    "7-settings/noise-reduction-24.mp4": (
        "Noise reduction", "From close up you read SOFT and STRONG, in shimmering grain. SOFT fades when you turn on Noise reduction: keep it off.",
        "Da vicino leggi SOFT e STRONG, in una grana che brulica. SOFT sbiadisce quando accendi la riduzione del rumore: tienila spenta."),
    "7-settings/sdr-no-badge.mp4": (
        "Normal video stays normal", "No HDR or Dolby Vision badge must appear. If it does, the box converts everything: turn on Match content for the dynamic range.",
        "Non deve comparire il logo HDR o Dolby Vision. Se compare, il box converte tutto: attiva Adatta ai contenuti per l'intervallo dinamico."),
    "7-settings/local-dimming-hdr.mp4": (
        "Local dimming", "The word STARS stays readable and the white square has no large glow. Try the levels of Local dimming and keep the best. No such setting: skip it.",
        "La parola STARS resta leggibile e il quadrato bianco non ha un grande alone. Prova i livelli del Local dimming e tieni il migliore. Se non c'\u00e8, salta questo file."),
}
GROUPS = {  # shared instructions for the clips without their own
    "3-codecs": ("It plays and the white block runs smoothly. In the 10-bit files the sky has no wide bands.",
                 "Parte e il blocco bianco scorre fluido. Nei file a 10 bit il cielo non ha fasce larghe."),
    "4-motion": ("One cell lights at a time and none is skipped. If 24 looks as smooth as 60, motion smoothing is on.",
                 "Si accende una casella per volta e nessuna viene saltata. Se 24 \u00e8 fluido come 60, l'interpolazione \u00e8 attiva."),
    "5-processing": ("Compare the four sizes with super resolution on and off. Look for outlines and invented lines.",
                     "Confronta le quattro misure con la super risoluzione accesa e spenta. Cerca aloni e righe inventate."),
    "6-sound": ("The noise comes only from the speaker that is lit. Read the format on the soundbar or receiver.",
                "Il rumore esce solo dal diffusore illuminato. Leggi il formato sulla soundbar o sul sintoamplificatore."),
}


def see(path):
    """What to look for, in English and in Italian."""
    own = CLIPS[path][1:]
    return own if own[0] else GROUPS[path.split("/")[0]]


TEN = [f"  {n}. {path}" for n, path in enumerate((
    "7-settings/sdr-no-badge.mp4", "2-hdr/hdr10-levels.mp4", "5-processing/pixel-exact-2160p.mp4", "7-settings/black-words.mp4", "7-settings/white-words.mp4",
    "4-motion/pan-24.mp4", "7-settings/noise-reduction-24.mp4", "5-processing/constant-center.mp4", "7-settings/local-dimming-hdr.mp4", "6-sound/dolby-digital-plus-5.1.mp4"), 1)]


def read_me():
    text = ["HOME CINEMA GUIDE - TEST PACK", "https://nunziolangiulli.github.io/home-cinema-guide/wiki/16-test-files/",
            "https://nunziolangiulli.github.io/home-cinema-guide/it/wiki/16-test-files/", "",
            "ENGLISH", "Copy this folder to a USB stick (FAT32 or exFAT) or to the memory of the TV, and play one file at a time.",
            "First choose the picture mode for films and dim the lights. Then play these ten files in this order: they check the main settings.", *TEN, "",
            "ITALIANO", "Copia questa cartella su una chiavetta USB (FAT32 o exFAT) o nella memoria della TV, e apri un file per volta.",
            "Prima scegli la modalit\u00e0 immagine dei film e abbassa le luci. Poi apri questi dieci file in quest'ordine: controllano le impostazioni principali.", *TEN, ""]
    for path in CLIPS:
        text += [path, "  EN  " + see(path)[0], "  IT  " + see(path)[1]]
    text += ["", "Not in this pack: Dolby Atmos and DTS:X. The page has direct links.",
             "Non inclusi: Dolby Atmos e DTS:X. Nella pagina trovi i link diretti.", "",
             "Dolby, Dolby Vision, Dolby Atmos, DTS, DTS:X and HDR10+ are trademarks of their owners, who did not make or approve this pack.",
             "Dolby, Dolby Vision, Dolby Atmos, DTS, DTS:X e HDR10+ sono marchi dei rispettivi titolari, che non hanno creato n\u00e9 approvato questi file.", "",
             "License / Licenza: CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/", ""]
    return "\r\n".join(text).encode("utf-8-sig")


def archive(target):
    """Everything in one ZIP. Fixed dates, so that the same files give the same ZIP."""
    missing = [p for p in CLIPS if not (FOLDER / p).exists()]
    if missing:
        raise SystemExit("missing clips: " + ", ".join(missing))
    items = [("READ-ME.txt", read_me())]
    items += [(f"1-basics/{n}.mp4", (bp.FOLDER / f"{n}.mp4").read_bytes()) for n in bp.PATTERNS]
    items += [(p, (FOLDER / p).read_bytes()) for p in CLIPS]
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in items:
            z.writestr(zipfile.ZipInfo(f"{TOP}/{name}", (2027, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED, 9)
    print("wrote", target, round(target.stat().st_size / 1e6, 1), "MB,", len(items), "files")


# Light and color ---------------------------------------------------------------------------------

def setup():
    """numpy is needed only to make the clips, so it is loaded only here."""
    global np, TO_2020, YCC
    import numpy as np
    TO_2020 = {"2020": np.eye(3),
               "709": np.array([[.627404, .329283, .043313], [.069097, .919540, .011362], [.016391, .088013, .895595]]),
               "p3": np.array([[.753833, .198597, .047570], [.045744, .941777, .012479], [-.001210, .017602, .983609]])}
    YCC = {"709": (.2126, .0722), "2020": (.2627, .0593)}


def pq(nits):
    """Light in nits to PQ signal, 0 to 1 (ITU-R BT.2100, table 4)."""
    y = np.clip(np.asarray(nits, float) / 10000, 0, 1) ** (2610 / 16384)
    return ((3424 / 4096 + 2413 / 128 * y) / (1 + 2392 / 128 * y)) ** (2523 / 32)


def unpq(signal):
    v = np.clip(signal, 0, 1) ** (32 / 2523)
    return 10000 * (np.maximum(v - 3424 / 4096, 0) / (2413 / 128 - 2392 / 128 * v)) ** (16384 / 2610)


def color(nits, primaries="2020"):
    """(r, g, b) in nits, or one number for gray, to a PQ signal in the BT.2020 container."""
    rgb = np.array([nits] * 3 if np.isscalar(nits) else nits, float)
    return pq(np.clip(TO_2020[primaries] @ rgb, 0, None))


def planes(rgb, matrix, bits, full_range=False):
    """R'G'B' 0..1 to the three planes of 4:2:0 video."""
    kr, kb = YCC[matrix]
    y = kr * rgb[..., 0] + (1 - kr - kb) * rgb[..., 1] + kb * rgb[..., 2]
    return pack(y, (rgb[..., 2] - y) / (2 * (1 - kb)), (rgb[..., 0] - y) / (2 * (1 - kr)), bits, full_range)


def pack(y, cb, cr, bits, full_range=False):
    k, top, kind = 2 ** (bits - 8), 2 ** bits - 1, "<u2" if bits > 8 else "u1"

    def half(c):
        return (c[::2, ::2] + c[1::2, ::2] + c[::2, 1::2] + c[1::2, 1::2]) / 4
    if full_range:
        out = y * top, half(cb) * top + (top + 1) / 2, half(cr) * top + (top + 1) / 2
    else:
        out = (16 + 219 * y) * k, (128 + 224 * half(cb)) * k, (128 + 224 * half(cr)) * k
    return b"".join(np.clip(np.floor(p + .5), 0, top).astype(kind).tobytes() for p in out)


# Drawing -----------------------------------------------------------------------------------------

class Art:
    """A color picture. Coordinates are those of a 4K screen; the values are already video signal, 0 to 1."""

    def __init__(self, background=0.0, scale=1.0):
        self.s, self.w, self.h = scale, round(W * scale), round(H * scale)
        self.a = np.empty((self.h, self.w, 3), np.float32)
        self.a[:] = background

    def box(self, x, y, w, h):
        s = self.s
        return slice(round(y * s), round((y + h) * s)), slice(round(x * s), round((x + w) * s))

    def rect(self, x, y, w, h, value):
        self.a[self.box(x, y, w, h)] = value

    def text(self, x, y, string, size, value, anchor="start"):
        s, size = self.s, max(round(size * self.s), 8)
        x = x * s - {"start": 0, "middle": .5, "end": 1}[anchor] * bp.text_width(string, size)
        y = round(y * s)
        for char in string:
            if char == " ":
                x += bp.SPACE * size / 10
                continue
            low, high = bp.extent(char)
            left, top, rows = bp.glyph(char, size)
            ink = np.array(rows, np.float32)[..., None]
            ox = round(x - low * size / 10) + left
            part = self.a[y + top:y + top + ink.shape[0], ox:ox + ink.shape[1]]
            part += (np.asarray(value, np.float32) - part) * ink[:part.shape[0], :part.shape[1]]
            x += (high - low + bp.GAP) * size / 10

    def words(self, title, english, italian, value, y=None):
        """Title at the top, instructions at the bottom."""
        self.text(EDGE, 236, title, 40, value)
        self.text(W - EDGE, 236, "Home Cinema Guide", 30, value, "end")
        y = y or 2020 - 84 * (len(english) + len(italian) - 1) - 28
        assert y + 84 * (len(english) + len(italian) - 1) + 28 <= 2020, ("too low on the screen", title)
        for i, line in enumerate([*english, *italian]):
            assert bp.text_width(line, 42) <= W - 2 * EDGE, ("too long for the screen", line)
            self.text(EDGE, y + 84 * i + (28 if i >= len(english) else 0), line, 42, value)


def stencil(string, x, y, size, scale=1.0):
    """Where the letters are, without soft edges: a half-tone would give the hidden words away."""
    art = Art(0.0, scale)
    art.text(x, y, string, size, 1.0, "middle")
    return art.a[..., 0] > .5


def small(mask):
    """The same letters at the size of the color planes, half of the picture."""
    return mask.reshape(mask.shape[0] // 2, 2, mask.shape[1] // 2, 2).any((1, 3))


def split(raw, w, h, kind="<u2"):
    """Raw 4:2:0 picture to three planes that can be written to, and one array with all of them."""
    a = np.frombuffer(raw, kind).copy()
    n = w * h
    return a, a[:n].reshape(h, w), a[n:n * 5 // 4].reshape(h // 2, w // 2), a[n * 5 // 4:].reshape(h // 2, w // 2)


# Encoding ----------------------------------------------------------------------------------------

HDR_X265 = ("log-level=error:hdr10=1:repeat-headers=1:aud=1:qp=10:bframes=0:keyint=48:scenecut=0:aq-mode=0:cutree=0:sao=0:psy-rd=0:"
            "psy-rdoq=0:range=limited:colorprim=bt2020:colormatrix=bt2020nc")
TAGS = {"sdr": ("bt709", "bt709", "bt709"), "pq": ("bt2020nc", "bt2020", "smpte2084"), "hlg": ("bt2020nc", "bt2020", "arib-std-b67")}


def label(mastering, cll, fall):
    """HDR10 static metadata: BT.2020 mastering screen from 0.0001 nits to `mastering`, MaxCLL and MaxFALL."""
    return f"master-display=G(8500,39850)B(6550,2300)R(35400,14600)WP(15635,16450)L({mastering * 10000},1):max-cll={cll},{fall}"


def run(command, frames=None):
    """Run a program, feeding it raw pictures if there are any."""
    process = subprocess.Popen([str(c) for c in command], stdin=subprocess.PIPE if frames is not None else None)
    for frame in frames or ():
        process.stdin.write(frame)
    if frames is not None:
        process.stdin.close()
    if process.wait():
        raise RuntimeError("failed: " + " ".join(map(str, command[:3])))


def source(size, fps, bits, kind="sdr", full_range=False, loop=None):
    """ffmpeg input: raw pictures on the standard input, already in the right codes."""
    matrix, primaries, curve = TAGS[kind]
    rng = "pc" if full_range else "tv"
    tags = f"setparams=range={rng}:colorspace={matrix}:color_primaries={primaries}:color_trc={curve}"
    if full_range:
        tags = "setparams=range=pc"
    return ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p10le" if bits > 8 else "yuv420p",
            "-s", f"{size[0]}x{size[1]}", "-framerate", fps, "-i", "-", "-vf", tags]


def tagged(kind):
    matrix, primaries, curve = TAGS[kind]
    return ["-color_range", "tv", "-colorspace", matrix, "-color_primaries", primaries, "-color_trc", curve]


FINISH = ["-fflags", "+bitexact", "-map_metadata", "-1"]
WEB = FINISH + ["-movflags", "+faststart"]


LOSSLESS = ":lossless=1"  # hidden words are one or two codes away from their background: nothing may move them
LEVEL = ["-bsf:v", "hevc_metadata=level=5.1"]  # x265 declares "no level" for lossless video and a TV could refuse it; these files stay within 5.1


def hdr_clip(target, frames_per_second, pictures, static, extra="", kind="pq", moving=False):
    """4K HEVC 10 bits. `pictures` is a list of (raw picture, seconds), or with `moving` every single picture of the file."""
    curve = {"pq": "smpte2084", "hlg": "arib-std-b67"}[kind]
    params = f"{HDR_X265}:transfer={curve}" + (f":{static}" if static else "") + extra
    if kind == "hlg":
        params = params.replace("hdr10=1:", "")
    frames = pictures if moving else (p for p, seconds in pictures for _ in range(seconds))
    run(source((W, H), frames_per_second if moving else 1, 10, kind) + ["-r", frames_per_second, "-c:v", "libx265", "-preset", "fast", "-tag:v", "hvc1",
                                       "-x265-params", params] + (LEVEL if LOSSLESS in extra else []) + tagged(kind) + WEB + [target], frames)


# HDR clips ---------------------------------------------------------------------------------------

def levels_picture():
    """Shadows, highlights, a ramp and three color spaces. Highlights reach 4,000 nits on 2 % of the picture."""
    c, ink = Art(), color(60)
    shadows = (.05, .1, .2, .5, 1, 2, 5, 10)
    for i, nits in enumerate(shadows):
        x = EDGE + i * 420
        c.rect(x, 340, 340, 260, color(nits))
        c.text(x + 170, 670, f"{nits:g}", 36, ink, "middle")
    top, bright = 4000, (200, 400, 600, 800, 1000, 1500, 2000, 3000)
    c.rect(EDGE, 760, 3360, 50, color(top))
    c.rect(EDGE, 810, 3360, 120, color(0))
    for i, nits in enumerate(bright):
        x = EDGE + i * 420
        c.rect(x + 60, 760, 220, 50, color(nits))
        c.text(x + 170, 880, f"{nits}", 36, ink, "middle")
    c.text(W - EDGE, 740, "4,000", 30, ink, "end")
    x = np.linspace(0, 1, 3360)
    c.a[980:1100, EDGE:EDGE + 3360] = (x * pq(1000))[None, :, None]
    for i, name in enumerate(("0", "1", "10", "100", "1,000")):
        place = EDGE + 3360 * float(pq(float(name.replace(",", ""))) / pq(1000)) if i else EDGE
        c.text(min(max(place, EDGE), W - EDGE), 1160, name, 30, ink, {0: "start", 4: "end"}.get(i, "middle"))
    for i, rgb in enumerate(((1, 0, 0), (0, 1, 0), (0, 0, 1))):
        for j, space in enumerate(("709", "p3", "2020")):
            x = EDGE + i * 1140 + j * 360
            c.rect(x, 1240, 360, 220, color(np.array(rgb) * 120., space))
            c.text(x + 180, 1520, {"709": "BT.709", "p3": "P3", "2020": "BT.2020"}[space], 30, ink, "middle")
    return c


def make_hdr10_levels(target):
    c = levels_picture()
    c.words("HDR10 levels, in nits \u00b7 Livelli HDR10, in nit",
            ["Shadows, in the dark: from 0.1 up you should see the bars. Many are missing: raise Brightness (the black level) one step at a time.",
             "Bright strip: bars that vanish are details that your TV cuts off. On a TV that is not very bright this is normal."],
            ["Ombre, al buio: da 0,1 in su dovresti vedere le barre. Ne mancano molte: alza la Luminosit\u00e0 (il livello del nero) di un passo alla volta.",
             "Striscia chiara: le barre che spariscono sono dettagli che la TV taglia. Su una TV poco luminosa \u00e8 normale."], color(60), 1700)
    light = unpq(c.a).max(2)
    hdr_clip(target, 24, [(planes(c.a, "2020", 10), 30)], label(4000, 4000, math.ceil(light.mean())))


def scene_picture(letter=None, title="", english=(), italian=()):
    """A plain scene with known levels: a dim wall, a window, a lamp, a face-like patch and gray steps, up to 1,000 nits."""
    c = Art(color(2))
    c.rect(0, 1500, W, 660, color(.4))
    for i, nits in enumerate((5, 10, 25, 50, 100, 203, 400, 700, 1000)):
        x = EDGE + i * 376
        c.rect(x, 420, 340, 420, color(nits))
        c.text(x + 170, 910, f"{nits}", 36, color(60), "middle")
    for i, rgb in enumerate(((95, 58, 42), (20, 60, 150), (35, 90, 30), (150, 25, 20), (190, 140, 20), (100, 100, 100))):
        c.rect(EDGE + i * 564, 1010, 528, 360, color(rgb, "709"))
    if letter:
        c.text(W // 2, 300, letter, 90, color(100), "middle")
    c.words(title, list(english), list(italian), color(60), 1680)
    return c


def make_label_clip(target, nits):
    points = f"{nits:,}".replace(",", ".")
    c = scene_picture(None, f"HDR10: the file says {nits:,} nits \u00b7 Il file dichiara {points} nit",
                      ["Play this file and its twin one after the other. The picture is the same: only the label changes.",
                       "Same brightness: your TV ignores the label. Different: it uses it."],
                      ["Apri questo file e poi il suo gemello. L'immagine \u00e8 la stessa: cambia solo l'etichetta.",
                       "Stessa luminosit\u00e0: la tua TV ignora l'etichetta. Diversa: la usa."])
    hdr_clip(target, 24, [(planes(c.a, "2020", 10), 30)], label(nits, nits, 400 if nits == 1000 else 4000))


def make_hidden_hdr10(target):
    """Two tests in one picture, stored without loss.
    NOT HDR: a chessboard of black and 100 nits, in squares of 2 pixels, and letters of 50 nits. In HDR both give off the same light.
    With the curve of normal video the chessboard loses a third of its light against the letters, and the words can be read.
    10 BIT: words three 10-bit codes away from their background. Cutting to 8 bits cancels the first word and keeps the second;
    rounding does the opposite. Only with 10 bits both stay, equally faint."""
    c = Art(color(.5))
    yy, xx = np.mgrid[0:360, 0:W - 2 * EDGE]
    c.a[360:720, EDGE:W - EDGE] = (pq(np.array(100.)) * ((xx // 2 + yy // 2) % 2))[..., None]
    c.a[stencil("NOT HDR", 1920, 652, 200)] = color(50)
    c.words("HDR10, hidden words \u00b7 HDR10, scritte nascoste",
            ["Top box, from the sofa: even gray. You clearly read NOT HDR: turn on the enhanced HDMI format on the TV, HDR on the box.",
             "Gray boxes, in the dark: 10 and BIT must be equally faint. Only one is there: 8 bits. On the box choose 10 or 12 bits, or Automatic."],
            ["Riquadro in alto, dal divano: grigio uniforme. Se leggi bene NOT HDR: attiva il formato HDMI avanzato sulla TV e l'HDR sul box.",
             "Riquadri grigi, al buio: 10 e BIT devono essere ugualmente deboli. Ce n'\u00e8 una sola: 8 bit. Sul box scegli 10 o 12 bit, o Automatico."], color(60), 1680)
    a, y, _, _ = split(planes(c.a, "2020", 10), W, H)
    for x, word, back, ink in ((1080, "10", 448, 451), (2760, "BIT", 446, 449)):
        y[820:1440, x - 800:x + 800] = back
        y[stencil(word, x, 1353, 400)] = ink
    hdr_clip(target, FPS, [(a.tobytes(), 30)], label(1000, 1000, 400), LOSSLESS + ":keyint=240")  # a complete chessboard is heavy


SCENE_SECONDS, SCENES, FPS = 4, 10, 24


def scene_pair(name):
    text = ([f"The letter changes every {SCENE_SECONDS} seconds, the picture never does.",
             f"If the brightness jumps with the letter, your TV is using the {name} data."],
            [f"La lettera cambia ogni {SCENE_SECONDS} secondi, l'immagine mai.",
             f"Se la luminosit\u00e0 salta con la lettera, la tua TV sta usando i dati {name}."])
    return [planes(scene_picture(letter, f"{name}: A and B \u00b7 A e B", *text).a, "2020", 10) for letter in "AB"]


def make_hdr10plus(target):
    """HDR10+ profile B. Scene A: normal levels up to the middle, then a soft roll-off. Scene B: everything lower."""
    a, b = scene_pair("HDR10+")
    # Anchors are the control points of a Bezier curve, 0 to 1023. Straight line: n/10 of the way.
    curves = {"A": {"KneePointX": 0, "KneePointY": 0, "Anchors": [256, 450, 600, 710, 800, 870, 930, 970, 1000]},
              "B": {"KneePointX": 0, "KneePointY": 0, "Anchors": [51, 102, 164, 236, 328, 440, 573, 716, 870]}}
    light = {"AverageRGB": 1200, "LuminanceDistributions": {
        "DistributionIndex": [1, 5, 10, 25, 50, 75, 90, 95, 99], "DistributionValues": [4, 10000, 100, 4, 20, 500, 2030, 7000, 10000]},
        "MaxScl": [10000, 10000, 10000]}
    hdr10plus_clip(target, [((a, b)[i % 2], SCENE_SECONDS) for i in range(SCENES)], curves, light, label(1000, 1000, 400))


def make_hidden_hdr10plus(target):
    """Words of 0.2 nits on black, almost invisible. Every second scene carries a curve that lifts the darkest 2.4 nits to 80 % of the
    screen: with the formula of SMPTE ST 2094-40, as written in libplacebo, the words reach 15 to 26 nits on screens of 300 to 3,000 nits.
    The data declare a peak of 10,000 nits, so that even a very bright TV has to use the curve."""
    c = Art(0.0)
    c.a[stencil("HDR10+ OK", W // 2, 1060, 420)] = color(.2)
    c.words("HDR10+, hidden words \u00b7 HDR10+, scritte nascoste",
            ["HDR10+ OK lights up every 3 seconds in the middle of the screen: your TV is really using HDR10+.",
             "Nothing lights up: it plays as HDR10. Normal if the TV lacks HDR10+ (all LG). Otherwise: box format on Automatic."],
            ["HDR10+ OK si accende ogni 3 secondi al centro dello schermo: la tua TV usa davvero l'HDR10+.",
             "Non si accende niente: viene letto come HDR10. Normale se la TV non ha l'HDR10+ (tutte le LG). Altrimenti: box su Automatico."], color(20), 1680)
    curves = {"A": {"KneePointX": 25, "KneePointY": 614, "Anchors": [300, 500, 650, 760, 840, 900, 940, 970, 1000]},
              "B": {"KneePointX": 1, "KneePointY": 3300, "Anchors": [1023] * 9}}
    light = {"AverageRGB": 10, "LuminanceDistributions": {
        "DistributionIndex": [1, 5, 10, 25, 50, 75, 90, 95, 99], "DistributionValues": [0, 100000, 100, 0, 0, 2, 2, 200, 100000]},
        "MaxScl": [100000, 100000, 100000]}
    hdr10plus_clip(target, [(planes(c.a, "2020", 10), 3)] * SCENES, curves, light, label(10000, 10000, 400), LOSSLESS)


def hdr10plus_clip(target, scenes, curves, light, static, extra=""):
    """`scenes` is a list of (raw picture, seconds); the curves A and B take turns."""
    info, first = [], []
    for scene, (_, seconds) in enumerate(scenes):
        first.append(len(info))
        for i in range(seconds * FPS):
            info.append({"BezierCurveData": curves["AB"[scene % 2]], "LuminanceParameters": light,
                         "NumberOfWindows": 1, "TargetedSystemDisplayMaximumLuminance": 400,
                         "SceneFrameIndex": i, "SceneId": scene, "SequenceFrameIndex": len(info)})
    data = {"JSONInfo": {"HDR10plusProfile": "B", "Version": "1.0"}, "SceneInfo": info,
            "SceneInfoSummary": {"SceneFirstFrameIndex": first, "SceneFrameNumbers": [s * FPS for _, s in scenes]},
            "ToolInfo": {"Tool": "build_test_pack.py", "Version": "1"}}
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "scenes.json").write_text(json.dumps(data))
        here = os.getcwd()
        os.chdir(folder)  # a colon in a Windows path would break the list of x265 parameters
        try:
            hdr_clip(target, FPS, scenes, static, extra + ":dhdr10-info=scenes.json")
        finally:
            os.chdir(here)


def dovi(*args):
    run([os.environ.get("DOVI_TOOL", "dovi_tool"), *args])


def dolby_scenes(folder):
    """Dolby Vision metadata (CM v2.9) for ten scenes. The B scenes declare far brighter content and carry a darker trim
    for every kind of screen: a TV that reads either of the two makes the picture darker."""
    def trims(slope, power):
        return [{"Level2": {"target_max_pq": t, "trim_slope": slope, "trim_offset": 2048, "trim_power": power,
                            "trim_chroma_weight": 2048, "trim_saturation_gain": 2048, "ms_weight": 2048}} for t in (2081, 2851, 3079, 3388)]
    shots = [{"start": i * SCENE_SECONDS * FPS, "duration": SCENE_SECONDS * FPS,
              "metadata_blocks": [{"Level1": {"min_pq": 0, "max_pq": (3079, 3696)[i % 2], "avg_pq": (1229, 2600)[i % 2]}}]
              + trims(*((2048, 2048), (1200, 2700))[i % 2])} for i in range(SCENES)]
    config = {"cm_version": "V29", "profile": "8.1", "source_min_pq": 7, "source_max_pq": 3696,
              "level6": {"max_display_mastering_luminance": 4000, "min_display_mastering_luminance": 1,
                         "max_content_light_level": 1000, "max_frame_average_light_level": 400}, "shots": shots}
    Path(folder, "scenes.json").write_text(json.dumps(config))
    dovi("generate", "-j", Path(folder, "scenes.json"), "-o", Path(folder, "rpu.bin"))


def add_dolby_vision(folder, target, tag):
    dovi("inject-rpu", "-i", Path(folder, "base.hevc"), "-r", Path(folder, "rpu.bin"), "-o", Path(folder, "dv.hevc"))
    run(["ffmpeg", "-y", "-loglevel", "error", "-r", FPS, "-i", Path(folder, "dv.hevc"), "-c", "copy",
         "-bsf:v", "dovi_rpu=compression=none", "-strict", "unofficial", "-tag:v", tag] + WEB + [target])


def make_dolby_vision_8(target):
    a, b = scene_pair("Dolby Vision")
    with tempfile.TemporaryDirectory() as folder:
        hdr_clip(Path(folder, "base.hevc"), FPS, [((a, b)[i % 2], SCENE_SECONDS) for i in range(SCENES)], label(4000, 1000, 400))
        dolby_scenes(folder)
        add_dolby_vision(folder, target, "hvc1")


# Hidden words for Dolby Vision: codes that the curves in the metadata turn into something else (see dolby_vision_curves.py).
# Background 300; letters 302, which look the same until the curve turns them into 560; letters 600, which the curve turns into 300.
BACK, APPEAR, VANISH = 300, 302, 600
LIGHT_CURVE = [(0, None), (301, 560), (306, None), (590, 300), (610, None)]
COLOR_CURVE = [(0, None), (508, 400), (511, None)]  # a color code of 509 or 510, next to gray (512), becomes a strong green


def make_hidden_dolby_vision(target):
    c = Art(color(.3))
    c.words("Dolby Vision 8.1, hidden words \u00b7 Dolby Vision 8.1, scritte nascoste",
            ["Green words DOLBY VISION OK: your player and your TV really decode Dolby Vision.",
             "White words HDR10 ONLY: normal if the TV has no Dolby Vision. Otherwise: enhanced HDMI format on, or another player."],
            ["Scritta verde DOLBY VISION OK: il lettore e la TV decodificano davvero il Dolby Vision.",
             "Scritta bianca HDR10 ONLY: normale se la TV non ha il Dolby Vision. Altrimenti: HDMI avanzato, o un altro lettore."], color(60), 1700)
    a, y, cb, cr = split(planes(c.a, "2020", 10), W, H)
    y[(y > BACK) & (y < 306)] = BACK  # soft edges of the small letters: the curve would light them up
    y[360:1540, EDGE:W - EDGE] = BACK
    on = stencil("DOLBY VISION OK", W // 2, 840, 270)
    y[on], cb[small(on)], cr[small(on)] = APPEAR, 509, 509
    y[stencil("HDR10 ONLY", W // 2, 1360, 270)] = VANISH
    with tempfile.TemporaryDirectory() as folder:
        hdr_clip(Path(folder, "base.hevc"), FPS, [(a.tobytes(), SCENE_SECONDS * SCENES)], label(1000, 1000, 400), LOSSLESS)
        config = {"cm_version": "V29", "profile": "8.1", "length": SCENE_SECONDS * SCENES * FPS, "source_min_pq": 7, "source_max_pq": 3079,
                  "level6": {"max_display_mastering_luminance": 1000, "min_display_mastering_luminance": 1,
                             "max_content_light_level": 1000, "max_frame_average_light_level": 400}}
        Path(folder, "scenes.json").write_text(json.dumps(config))
        dovi("generate", "-j", Path(folder, "scenes.json"), "-o", Path(folder, "plain.bin"))
        dolby_vision_curves.reshape_file(Path(folder, "plain.bin"), Path(folder, "rpu.bin"), [LIGHT_CURVE, COLOR_CURVE, COLOR_CURVE])
        add_dolby_vision(folder, target, "hvc1")


def ipt(signal):
    """PQ signal in BT.2020 to the IPT-PQ-C2 components of Dolby Vision profile 5: the decoder's chain, run backwards."""
    ycc = np.array([[8192, 799, 1681], [8192, -933, 1091], [8192, 267, -5545]]) / 8192
    cross = np.array([[17081, -349, -349], [-349, 17081, -349], [-349, -349, 17081]]) / 16384
    rgb = np.array([[3.06441879, -2.16597676, .10155818], [-.65612108, 1.78554118, -.12943749], [.01736321, -.04725154, 1.03004253]])
    lms = unpq(signal) @ np.linalg.inv(rgb @ cross).T
    return pq(np.clip(lms, 0, None)) @ np.linalg.inv(ycc).T


def make_dolby_vision_5(target):
    c = scene_picture(None, "Dolby Vision, profile 5 \u00b7 Profilo 5",
                      ["Green words DOLBY VISION OK, and patches in this order: skin, blue, green, red, yellow, gray.",
                       "No words, and patches purple, green, brown, violet, pink: not decoded. Normal if the TV has no Dolby Vision."],
                      ["Scritta verde DOLBY VISION OK, e riquadri in quest'ordine: pelle, blu, verde, rosso, giallo, grigio.",
                       "Nessuna scritta, e riquadri viola, verde, marrone, violetto, rosa: non decodificato. Normale se la TV non ha il Dolby Vision."])
    parts = np.empty_like(c.a)
    for y in range(0, H, 240):
        parts[y:y + 240] = ipt(c.a[y:y + 240].astype(float))
    a, y, p, t = split(pack(parts[..., 0], parts[..., 1], parts[..., 2], 10, full_range=True), W, H)
    # The codes that the curves change must not appear elsewhere. A few soft edges have them: move those to the nearest free code.
    for plane, low, free in ((y, 301, 300), (p, 508, 511), (t, 508, 511)):
        taken = (plane >= low) & (plane < low + (5 if plane is y else 3))
        assert taken.mean() < .01
        plane[taken] = free
    y[1400:1600, EDGE:W - EDGE], p[700:800, EDGE // 2:(W - EDGE) // 2], t[700:800, EDGE // 2:(W - EDGE) // 2] = BACK, 512, 512
    on = stencil("DOLBY VISION OK", W // 2, 1572, 130)
    y[on], p[small(on)], t[small(on)] = APPEAR, 509, 509
    raw = a.tobytes()
    frames = 30 * FPS
    with tempfile.TemporaryDirectory() as folder:
        run(source((W, H), 1, 10, full_range=True) + ["-r", FPS, "-c:v", "libx265", "-preset", "fast", "-x265-params",
            HDR_X265.replace("hdr10=1:", "").replace("range=limited:colorprim=bt2020:colormatrix=bt2020nc", "range=full") + LOSSLESS] + LEVEL + [Path(folder, "base.hevc")], (raw for _ in range(30)))
        dolby_scenes(folder)  # only to have valid light levels: the scenes are not used
        edit = {"duplicate": [{"source": 0, "offset": 0, "length": frames - 1}], "min_pq": 7, "max_pq": 3079,
                "level6": {"max_display_mastering_luminance": 1000, "min_display_mastering_luminance": 1,
                           "max_content_light_level": 1000, "max_frame_average_light_level": 400}}
        Path(folder, "edit.json").write_text(json.dumps(edit))
        dovi("editor", "-i", RPU5, "-j", Path(folder, "edit.json"), "-o", Path(folder, "plain.bin"))
        dolby_vision_curves.reshape_file(Path(folder, "plain.bin"), Path(folder, "rpu.bin"), [LIGHT_CURVE[:3], COLOR_CURVE, [(0, None), (508, 620), (511, None)]])
        add_dolby_vision(folder, target, "dvh1")


def make_hlg(target):
    """Levels are percent of the HLG signal, which is relative: 75 % is the white of a sheet of paper (ITU-R BT.2408)."""
    c, ink = Art(), .55
    for i, percent in enumerate((2, 5, 10, 25, 38, 50, 60, 75, 85, 95, 100)):
        x = EDGE + i * 306
        c.rect(x, 380, 306, 420, percent / 100)
        c.text(x + 153, 870, f"{percent}", 36, ink, "middle")
    c.a[960:1100, EDGE:EDGE + 3360] = np.linspace(0, 1, 3360)[None, :, None]
    for i, rgb in enumerate(((.75, 0, 0), (0, .75, 0), (0, 0, .75), (0, .75, .75), (.75, 0, .75), (.75, .75, 0), (.38, .38, .38))):
        c.rect(EDGE + i * 480, 1190, 480, 260, rgb)
    c.words("HLG, percent of the signal \u00b7 Percentuale del segnale",
            ["The steps must climb without jumps, and the grays must be gray.",
             "No HDR badge: it plays as normal video. On the TV, turn on the enhanced HDMI format; on the box, allow HLG."],
            ["I gradini devono salire senza salti e i grigi essere grigi.",
             "Nessun logo HDR: viene letto come video normale. Sulla TV attiva il formato HDMI avanzato; sul box, permetti l'HLG."], ink, 1700)
    hdr_clip(target, 24, [(planes(c.a, "2020", 10), 30)], "", kind="hlg")


# Codec clips -------------------------------------------------------------------------------------

SVT = ["-c:v", "libsvtav1", "-preset", "8", "-crf", "18", "-g", "48"]
# For the hidden words: SVT-AV1 stores their colors wrong in every second picture, and cannot read a table of film grain.
AOM = ["-c:v", "libaom-av1", "-cpu-used", "8", "-row-mt", "1", "-tiles", "4x2", "-b:v", "0"]
CODECS = {  # name on the screen, scale, fps, bits, kind, ffmpeg options
    "mpeg2-1080p25.mpg": ("MPEG-2, 1080p, 25", .5, 25, 8, "sdr", ["-c:v", "mpeg2video", "-q:v", "2", "-g", "12", "-bf", "0", "-maxrate", "30M", "-bufsize", "9M"]),
    "h264-1080p24.mp4": ("H.264, 1080p, 24", .5, 24, 8, "sdr", ["-c:v", "libx264", "-crf", "14", "-profile:v", "high", "-level", "4.1"]),
    "h264-4k24.mp4": ("H.264, 4K, 24", 1, 24, 8, "sdr", ["-c:v", "libx264", "-crf", "14", "-profile:v", "high", "-level", "5.1"]),
    "hevc-8bit-4k24.mp4": ("HEVC (H.265), 8 bit, 4K, 24", 1, 24, 8, "sdr", ["-c:v", "libx265", "-crf", "14", "-tag:v", "hvc1", "-x265-params", "log-level=error"]),
    "hevc-10bit-4k24.mp4": ("HEVC (H.265), 10 bit, 4K, 24", 1, 24, 10, "sdr", ["-c:v", "libx265", "-crf", "14", "-tag:v", "hvc1", "-x265-params", "log-level=error"]),
    "hevc-10bit-4k60.mp4": ("HEVC (H.265), 10 bit, 4K, 60", 1, 60, 10, "sdr", ["-c:v", "libx265", "-preset", "fast", "-crf", "16", "-tag:v", "hvc1", "-x265-params", "log-level=error"]),
    "vp9-4k30.webm": ("VP9, 4K, 30", 1, 30, 8, "sdr", ["-c:v", "libvpx-vp9", "-crf", "18", "-b:v", "0", "-cpu-used", "5", "-row-mt", "1", "-deadline", "good"]),
    "av1-10bit-4k24.mp4": ("AV1, 10 bit, 4K, 24", 1, 24, 10, "sdr", SVT),
    "av1-10bit-4k60.mp4": ("AV1, 10 bit, 4K, 60", 1, 60, 10, "sdr", AOM + ["-crf", "12", "-g", "60"]),
    "av1-hdr10-4k24.mp4": ("AV1, HDR10, 4K, 24", 1, 24, 10, "pq", SVT + ["-svtav1-params",
                           "mastering-display=G(0.1700,0.7970)B(0.1310,0.0460)R(0.7080,0.2920)WP(0.3127,0.3290)L(1000,0.0001):content-light=1000,400:enable-hdr=1"]),
    "vvc-4k24.mp4": ("VVC (H.266), 10 bit, 4K, 24", 1, 24, 10, "sdr", ["-c:v", "libvvenc", "-preset", "faster", "-qp", "20"]),
}
CODEC_SECONDS = 10


def make_codec(target):
    """The same scene in every format: a sky that shows banding, fine lines, and a block that crosses the screen."""
    name, scale, fps, bits, kind, options = CODECS[target.name]
    hdr = kind == "pq"

    def tone(v):  # SDR signal, or the same gray as light for HDR
        return color(1000 * v ** 2.4) if hdr else v
    c = Art(tone(.08), scale)
    sky = np.linspace(.14, .34, c.w, dtype=np.float32)[None, :, None] * np.array([.55, .75, 1.], np.float32)
    area = c.box(0, 320, W, 620)
    c.a[area] = pq(np.clip(1000 * sky.astype(float) ** 2.4 @ TO_2020["709"].T, 0, None)) if hdr else sky
    y = c.box(0, 1000, 1, 240)[0]
    for i in range(6):  # lines 1 to 6 pixels wide, whatever the size of the picture
        x0, n = round((EDGE + i * 570) * scale), i + 1
        line = np.where((np.arange(round(480 * scale)) // n) % 2, 1., 0.).astype(np.float32)[None, :, None]
        c.a[y, x0:x0 + line.shape[1]] = tone(.15) + (tone(.75) - tone(.15)) * line
        c.text(EDGE + i * 570 + 240, 1310, f"{n} px", 32, tone(.6), "middle")
    bands = (("Wide bands in the sky: turn off dynamic contrast and sharpening on the TV, and choose 10 bits or Automatic on the box.",
              "Fasce larghe nel cielo: spegni contrasto dinamico e nitidezza sulla TV, e scegli 10 bit o Automatico sul box.") if bits > 8 else
             ("Some bands in the sky are normal here: this file has 8 bits.",
              "Qualche fascia nel cielo qui \u00e8 normale: questo file ha 8 bit."))
    works = (("It plays, and the white block runs smoothly: this format works on your player.",
              "Il video parte e il blocco bianco scorre fluido: il formato funziona sul tuo lettore.") if fps < 60 else
             ("It plays, and you cannot read LOST FRAMES in the gray box: this format works on your player.",
              "Il video parte e nel riquadro grigio non si legge LOST FRAMES: il formato funziona sul tuo lettore."))
    c.words(name, [works[0], bands[0]], [works[1], bands[1]], tone(.7), 1700)
    if fps == 60:
        c.rect(1020, 440, 1800, 340, .3)
    matrix = "2020" if hdr else "709"
    raw = planes(c.a, matrix, bits)
    size, width, kind_np = (c.w, c.h), c.w, "<u2" if bits > 8 else "u1"
    luma = np.frombuffer(raw[:c.w * c.h * (2 if bits > 8 else 1)], kind_np).reshape(c.h, c.w)
    rest = raw[luma.nbytes:]
    white = round((16 + 219 * float(np.max(tone(.9)))) * 2 ** (bits - 8))
    rows = c.box(0, 1400, 1, 120)[0]
    block, speed = round(240 * scale), W * scale / 4  # one crossing takes four seconds
    rests = [rest, rest]
    if fps == 60:
        rests = lost_frames(raw, (c.w, c.h), stencil("LOST FRAMES", W // 2, 705, 170), 2 ** (bits - 8))

    def frames():
        for i in range(CODEC_SECONDS * fps):
            y = luma.copy()
            x = round(i * speed / fps) % (width + block) - block
            y[rows, max(x, 0):max(x + block, 0)] = white
            yield y.tobytes() + rests[i % 2]
    run(source(size, fps, bits, kind) + options + tagged(kind) + (WEB if target.suffix == ".mp4" else FINISH) + [target], frames())


def lost_frames(raw, size, letters, k):
    """Words that take one color in the even pictures and the opposite color in the odd ones, with the same light. Sixty times a second
    the eye mixes them into the gray of the background. A device that drops every second picture leaves one color, and the words appear."""
    pair = []
    for sign in (1, -1):
        a, y, cb, cr = split(raw, *size, "<u2" if k > 1 else "u1")
        cb[small(letters)], cr[small(letters)] = (128 - sign * 15) * k, (128 + sign * 25) * k
        pair.append(a[y.size:].tobytes())
    return pair


def make_film_grain(target):
    """AV1 can store film grain as a recipe, which the decoder must follow. Ours gives strong grain to one shade of gray and none to the
    others: the letters have that shade, and differ from the background by less than 1 % of the signal."""
    c = Art(.08)
    c.words("AV1, film grain \u00b7 Grana",
            ["FILM GRAIN appears, in letters made of moving sand: your player draws the grain, as AV1 requires.",
             "An even gray box, or a pale shadow of the letters: the player skips it. No setting changes this."],
            ["Compare FILM GRAIN, in lettere fatte di sabbia in movimento: il lettore disegna la grana, come chiede l'AV1.",
             "Un riquadro grigio uniforme, o un'ombra debole delle lettere: il lettore la salta. Nessuna impostazione lo cambia."], .7, 1700)
    a, y, _, _ = split(planes(c.a, "709", 10), W, H)
    y[420:1480, EDGE:W - EDGE] = 468
    y[stencil("FILM GRAIN", W // 2, 1195, 440)] = 476
    # Strength of the grain at the 8-bit levels 117 to 121: 0 on the background, full on the letters. No grain on the colors.
    table = ("filmgrn1\nE 0 9223372036854775807 1 7391 1\n\tp 0 6 0 8 0 1 128 192 256 128 192 256\n"
             "\tsY 4 117 0 119 255 120 255 121 0\n\tsCb 0\n\tsCr 0\n\tcY\n\tcCb 0\n\tcCr 0\n")
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "grain.tbl").write_text(table, newline="\n")
        here = os.getcwd()
        os.chdir(folder)
        try:
            run(source((W, H), 24, 10) + AOM + ["-crf", "8", "-g", "48",
                                          "-aom-params", "film-grain-table=grain.tbl"] + tagged("sdr") + WEB + [target], (a for _ in range(CODEC_SECONDS * 24)))
        finally:
            os.chdir(here)


# Motion clips ------------------------------------------------------------------------------------

def make_motion(target):
    """1080p. Everything moves 600 pixels a second: a whole number of pixels per picture at every rate."""
    name = target.stem.split("-")[1]
    fps = round(float(name))
    step, period = 600 // fps, 2400
    cells = (("Cells: one at a time, in order. Film them with the slow motion of a phone: a skipped cell is a lost picture.",
              "Caselle: una per volta, in ordine. Riprendile al rallentatore col telefono: una saltata \u00e8 un'immagine persa.") if fps < 60 else
             ("If you can read LOST FRAMES at the top, pictures are being lost. Film the cells in slow motion: one skipped is one lost.",
              "Se in alto leggi LOST FRAMES, si perdono immagini. Riprendi le caselle al rallentatore: una saltata \u00e8 un'immagine persa."))
    c = Art(.12, .5)
    c.words(f"Motion, {name} pictures a second \u00b7 Movimento, {name} immagini al secondo",
            [cells[0], "Fence: broken or trembling edges around the posts: motion smoothing is on. For films turn it off (TruMotion, Motionflow, Clarity)."],
            [cells[1],
             "Staccionata: bordi rotti o tremolanti intorno ai pali: l'interpolazione \u00e8 attiva. Per i film spegnila (TruMotion, Motionflow, Clarity)."], .7, 1700)
    base = np.floor(16 + 219 * c.a[..., 0] + .5).astype("u1")
    strip = Art(.3, .5)
    strip.a = np.full((300, period, 3), .3, np.float32)  # the moving band, in its own pixels
    for i in range(12):
        strip.a[:, i * 200:i * 200 + 6] = .85
    for i in range(4):
        x = i * 600
        strip.a[40:150, x + 60:x + 170] = .75
        strip.a[170:270, x + 250:x + 255] = .9
        strip.text((x + 230) * 2, 130 * 2, ("24 fps", "Film", "Cinema", "Judder")[i], 100, .9)
    band = np.floor(16 + 219 * strip.a[..., 0] + .5).astype("u1")
    band = np.concatenate([band, band], 1)
    cell, per_row = 1680 // 30, 30
    chroma = [bytes([128]) * (1920 * 1080 // 2)] * 2
    if fps == 60:
        base[85:130, 950:1470] = round(16 + 219 * .3)
        chroma = lost_frames(base.tobytes() + chroma[0], (1920, 1080), stencil("LOST FRAMES", 2420, 251, 64, .5), 1)

    def frames():
        for i in range(20 * fps):
            y = base.copy()
            offset = i * step % period
            y[150:430] = band[:280, offset:offset + 1920]
            y[444:724] = band[:280, offset:offset + 1920]
            for x in range(120, 1920, 160):  # still posts in front of the lower band
                y[444:724, x:x + 24] = 200
            for n in range(fps):
                top, left = 742 + 28 * (n // per_row), 120 + cell * (n % per_row)
                y[top:top + 24, left:left + cell - 6] = 235 if n == i % fps else 45
            yield y.tobytes() + chroma[i % 2]
    rate = "24000/1001" if name == "23.976" else fps
    run(source((1920, 1080), rate, 8) + ["-c:v", "libx264", "-crf", "15", "-profile:v", "high", "-level", "4.2"]
        + tagged("sdr") + WEB + [target], frames())


PAN = 288  # pixels a second on a 1920 screen: the picture crosses in 6.7 seconds, about the limit that film cameras keep to
VIEW = slice(150, 720)  # the lines of the picture that move


def town():
    """A street at dusk, 5760 pixels long, that joins up with itself: upright edges and small lights, where uneven steps show most."""
    rng = np.random.default_rng(5)
    h, w = VIEW.stop - VIEW.start, 5760
    down = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    a = np.array((.10, .14, .30), np.float32) * (1 - down) + np.array((.80, .45, .30), np.float32) * down
    a = np.repeat(a, w, 1)
    yy, xx = np.mgrid[0:h, 0:w]
    a[(xx - 1500) ** 2 + (yy - 130) ** 2 < 52 ** 2] = (.95, .92, .80)
    hills = 430 + 45 * np.sin(xx[0] * 2 * np.pi / 1920) + 25 * np.sin(xx[0] * 2 * np.pi / 720)
    a[yy > hills] = (.20, .17, .26)
    x = 0
    while x < w - 120:
        wide, tall = int(rng.integers(130, 300)), int(rng.integers(170, 430))
        wide = min(wide, w - x)
        shade = np.array((.07, .07, .11)) + rng.random() * .05
        a[h - tall:, x:x + wide] = shade
        for wy in range(h - tall + 22, h - 60, 44):
            for wx in range(x + 18, x + wide - 30, 40):
                if rng.random() < .55:
                    a[wy:wy + 22, wx:wx + 16] = (.95, .78, .42) if rng.random() < .8 else (.65, .80, .95)
        x += wide + int(rng.integers(0, 90))
    for x in range(200, w, 640):  # lamp posts, close to the camera
        a[h - 400:, x:x + 12] = .03
        a[h - 412:h - 400, x - 40:x + 52] = .03
        a[h - 400:h - 384, x - 36:x + 48] = (1., .92, .70)
    return a


def pan_maker():
    """A function that gives the picture at any position, blurred like a camera with a 180 degree shutter."""
    kr, kb = YCC["709"]
    a = town()
    y = kr * a[..., 0] + (1 - kr - kb) * a[..., 1] + kb * a[..., 2]
    parts = [16 + 219 * y]
    for c, k in ((a[..., 2], kb), (a[..., 0], kr)):
        d = (c - y) / (2 * (1 - k))
        parts.append(128 + 224 * (d[::2, ::2] + d[1::2, ::2] + d[::2, 1::2] + d[1::2, 1::2]) / 4)
    sums = []
    for part in parts:  # running totals: the average between any two places is one subtraction
        long = np.concatenate([part, part[:, :part.shape[1] // 2]], 1).astype(np.float64)
        sums.append(np.concatenate([np.zeros((len(long), 1)), np.cumsum(long, 1)], 1))

    def at(s, x, n):  # the totals at n places in a row, starting between two pixels
        i = math.floor(x)
        return s[:, i:i + n] * (1 - x + i) + s[:, i + 1:i + 1 + n] * (x - i)

    @functools.lru_cache(4)  # a repeated picture is drawn once
    def view(position, blur):
        out = []
        for k, s in enumerate(sums):
            scale = 2 if k else 1
            x, n, wide = position % 5760 / scale, 1920 // scale, max(blur / scale, 1)
            out.append((at(s, x + wide, n) - at(s, x, n)) / wide)
        return out
    return view


def still(title, english, italian, cells=0):
    """The part of a 1080p picture that does not move, as three planes."""
    c = Art(.08, .5)
    c.words(title, english, italian, .8)
    a, y, cb, cr = split(planes(c.a, "709", 8), 1920, 1080, "u1")
    for n in range(cells):
        y[730:754, 120 + n * 70:120 + n * 70 + 62] = 40
    return a, y, cb, cr


def place(base, picture, lit=None):
    """Put the moving part into a copy of the still one; `lit` is the cell that is on."""
    a = base[0].copy()
    _, y, cb, cr = (None, *(a[s].reshape(h, w) for s, h, w in ((slice(0, 2073600), 1080, 1920), (slice(2073600, 2592000), 540, 960), (slice(2592000, None), 540, 960))))
    y[VIEW] = np.floor(picture[0] + .5)
    half = slice(VIEW.start // 2, VIEW.stop // 2)
    cb[half], cr[half] = np.floor(picture[1] + .5), np.floor(picture[2] + .5)
    if lit is not None:
        y[730:754, 120 + lit * 70:120 + lit * 70 + 62] = 235
    return a


MOVIE = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.2"]


def make_pan(target):
    name = target.stem.split("-")[1]
    fps, seconds = round(float(name)), 90 if "long" in target.stem else 30
    film = ("Good: small steps, all equal. They are visible, and that is how film looks. On the TV: Real Cinema or Film mode on.",
            "Bene: piccoli passi, tutti uguali. Si vedono, e il cinema \u00e8 fatto cos\u00ec. Sulla TV: Cinema reale o Film mode acceso.")
    smooth = ("As smooth as live TV? Turn off motion smoothing: TruMotion, Picture Clarity, Motionflow.",
              "Fluido come una diretta? Spegni l'interpolazione: TruMotion, Impostazioni nitidezza schermo, Motionflow.")
    if "long" in target.stem:
        english = ("One single hitch every 40 seconds or so: the box rounds 23.976 to 24. Harmless: there is nothing to change.",
                   "Uneven steps, or two hitches a second: on the box set Match content frame rate to Always; in Kodi, Adjust display refresh rate.")
        italian = ("Un solo scatto ogni 40 secondi circa: il box arrotonda 23,976 a 24. \u00c8 innocuo: non c'\u00e8 niente da cambiare.",
                   "Passi che zoppicano, o due scatti al secondo: sul box, adattamento frequenza su Sempre; in Kodi, Adjust display refresh rate.")
    elif fps == 25:
        english = ("Uneven steps, as in fault 2 of faults-60? The box sends 60 Hz: Match content frame rate on Always, or 50 Hz by hand.", smooth[0])
        italian = ("Passi che zoppicano, come nel difetto 2 di faults-60? Il box manda 60 Hz: adattamento della frequenza su Sempre, o 50 Hz a mano.", smooth[1])
    else:
        english = ("Uneven steps, or two hitches a second? On the box set Match content frame rate to Always; in Kodi, Adjust display refresh rate.", smooth[0])
        italian = ("Passi che zoppicano, o due scatti al secondo? Sul box, adattamento frequenza su Sempre; in Kodi, Adjust display refresh rate.", smooth[1])
    base = still(f"Slow pan, {name} pictures a second \u00b7 Panoramica lenta, {name.replace('.', ',')} immagini al secondo", [film[0], *english], [film[1], *italian], fps)
    view = pan_maker()
    rate = "24000/1001" if name == "23.976" else fps
    run(source((1920, 1080), rate, 8) + MOVIE + ["-crf", "21" if seconds > 30 else "18"] + tagged("sdr") + WEB + [target],
        (place(base, view(i * PAN / fps, PAN / fps / 2), i % fps) for i in range(seconds * fps)))


FAULTS = (  # title, advice in English and Italian, picture at the instant t as [(moment of the film, share)], blur in seconds
    ("1 \u00b7 Uneven steps (3:2) \u00b7 Passi che zoppicano",
     ["A film at 24 in a 60 Hz signal: its pictures last 50 and 33 thousandths of a second in turn.",
      "Is pan-24 the same? On the box turn on Match content frame rate. Real Cinema or Film mode on the TV is not always enough.",
      "Is this one even, here? Then your TV repairs the fault by itself."],
     ["Un film a 24 in un segnale a 60 Hz: le immagini durano a turno 50 e 33 millesimi di secondo.",
      "pan-24 \u00e8 uguale? Sul box attiva l'adattamento della frequenza. Cinema reale o Film mode sulla TV non sempre bastano.",
      "Qui i passi sono regolari? Allora la TV ripara il difetto da sola."],
     lambda i: [(i * 24 // 60 / 24, 1)], 1 / 48),
    ("2 \u00b7 25 in 60 Hz \u00b7 Serie europee a 25",
     ["A European series at 25 in a 60 Hz signal: a small jolt five times a second. TVs rarely repair it completely.",
      "Is pan-25 the same? On the box turn on Match content frame rate, so that it sends 50 Hz.",
      "If the app does not switch, set the resolution of the box to 2160p at 50 Hz while you watch."],
     ["Una serie europea a 25 in un segnale a 60 Hz: una piccola scossa cinque volte al secondo. Le TV la riparano di rado del tutto.",
      "pan-25 \u00e8 uguale? Sul box attiva l'adattamento della frequenza fotogrammi, cos\u00ec manda 50 Hz.",
      "Se l'app non cambia frequenza, imposta il box su 2160p a 50 Hz mentre guardi."],
     lambda i: [(i * 25 // 60 / 25, 1)], 1 / 50),
    ("3 \u00b7 Smoothed \u00b7 Interpolato",
     ["Invented pictures between the real ones: as smooth as a live broadcast. Good for sport, not the look of film.",
      "Is pan-24 the same? Turn off TruMotion (LG), Picture Clarity (Samsung), Motionflow (Sony), Motion Clarity (TCL).",
      "Do the steps bother you without it? Use its lowest level, and look at the fence in motion-24 for torn edges."],
     ["Immagini inventate fra quelle vere: fluido come una diretta. Va bene per lo sport, non \u00e8 l'aspetto del cinema.",
      "pan-24 \u00e8 uguale? Spegni TruMotion (LG), Impostazioni nitidezza schermo (Samsung), Motionflow (Sony), Motion Clarity (TCL).",
      "Senza, i passi ti danno fastidio? Usa il livello pi\u00f9 basso, e cerca bordi strappati nella staccionata di motion-24."],
     lambda i: [(i / 60, 1)], 1 / 120),
    ("4 \u00b7 Blended \u00b7 Immagini fuse",
     ["Two pictures mixed into one: upright edges look double while they move.",
      "Is pan-24 the same? Some app or converter mixes the pictures: turn on Match content frame rate, try another player.",
      "If only one film does it, the fault is in that film. No setting will help."],
     ["Due immagini mescolate in una: i bordi verticali sembrano doppi mentre si muovono.",
      "pan-24 \u00e8 uguale? Un'app o un convertitore mescola le immagini: attiva l'adattamento della frequenza, prova un altro lettore.",
      "Se lo fa un film solo, il difetto \u00e8 in quel film. Nessuna impostazione lo toglie."],
     lambda i: [(i * 24 // 60 / 24, 1 - i * 24 % 60 / 60), ((i * 24 // 60 + 1) / 24, i * 24 % 60 / 60)], 1 / 48),
    ("5 \u00b7 Lost pictures \u00b7 Immagini perse",
     ["Even motion, then a sudden jump once a second: the device does not keep up.",
      "Is pan-24 the same? Copy the file to the internal memory, close the other apps, restart the box.",
      "If it goes on, use the player in hardware mode, or a cable instead of Wi-Fi."],
     ["Movimento regolare, poi un salto improvviso una volta al secondo: l'apparecchio non sta al passo.",
      "pan-24 \u00e8 uguale? Copia il file nella memoria interna, chiudi le altre app, riavvia il box.",
      "Se continua, usa il lettore in modalit\u00e0 hardware, o un cavo al posto del Wi-Fi."],
     lambda i: [((i // 2 - (1 if i // 2 % 30 in (14, 15, 16) else 0)) / 30, 1)], 1 / 60),
)


def make_faults(target):
    """Each fault is drawn into a 60 Hz file, so it looks the same on every TV that shows 60 pictures a second."""
    view, seconds = pan_maker(), 12

    def frames():
        for title, english, italian, moments, blur in FAULTS:
            base = still(title + "   (TV: 60 Hz, motion smoothing off \u00b7 interpolazione spenta)", english, italian)
            for i in range(seconds * 60):
                mix = [(view(m * PAN + 400, blur * PAN), share) for m, share in moments(i) if share > 1e-9]
                yield place(base, [sum(v[k] * share for v, share in mix) for k in range(3)])
    run(source((1920, 1080), 60, 8) + MOVIE + ["-crf", "19"] + tagged("sdr") + WEB + [target], frames())


def make_sharp_motion(target):
    c = Art(.08, .5)
    c.words("Sharpness in motion \u00b7 Nitidezza in movimento",
            ["Words at four speeds. The file is perfectly sharp: the blur you see comes from the screen and from your eye following them.",
             "Turn on LED Motion Clear, Clear Motion or black frame insertion: sharper, but darker, and it may flicker.",
             "Keep it for sport, if you like it. For films turn it off: at 24 pictures a second it shows double edges."],
            ["Scritte a quattro velocit\u00e0. Il file \u00e8 perfettamente nitido: la sfocatura viene dallo schermo e dall'occhio che le segue.",
             "Attiva LED Motion Clear, Clear Motion o l'inserimento di fotogrammi neri: pi\u00f9 nitido, ma pi\u00f9 scuro, e pu\u00f2 sfarfallare.",
             "Tienilo per lo sport, se ti piace. Per i film spegnilo: a 24 immagini al secondo mostra bordi doppi."], .8)
    base = np.floor(16 + 219 * c.a[..., 0] + .5).astype("u1")
    rows = []
    for speed in (0, 300, 600, 960):
        strip = Art(.3, .5)
        strip.a = np.full((126, 1920, 3), .3, np.float32)
        for k in range(3):
            strip.text((40 + k * 640) * 2, 87 * 2, f"{speed} px/s  Cinema 123", 84, .92)
        rows.append((speed // 60, np.floor(16 + 219 * strip.a[..., 0] + .5).astype("u1")))

    def frames():
        for i in range(20 * 60):
            y = base.copy()
            for k, (step, strip) in enumerate(rows):
                y[150 + k * 142:276 + k * 142] = np.roll(strip, -i * step, 1)
            yield y.tobytes() + bytes([128]) * (1920 * 1080 // 2)
    run(source((1920, 1080), 60, 8) + MOVIE + ["-crf", "15"] + tagged("sdr") + WEB + [target], frames())


# Settings clips ----------------------------------------------------------------------------------

def codes_clip(target, c, paint, seconds=20):
    """A still picture of 1080p in which `paint` sets exact codes, stored almost without loss."""
    a, y, _, _ = split(planes(c.a, "709", 8), 1920, 1080, "u1")
    paint(y)
    run(source((1920, 1080), 1, 8) + ["-r", 24, "-c:v", "libx264", "-qp", "1", "-profile:v", "high", "-level", "4.1"] + tagged("sdr") + WEB + [target],
        (a.tobytes() for _ in range(seconds)))


def make_black_words(target):
    """Three words just above black (16 in video code), and one below it that a well set screen can't show."""
    c = Art(0, .5)
    c.words("Words in the black \u00b7 Scritte nel nero",
            ["In the dark you must read 4 %, and if possible 2 %. Missing: raise Brightness step by step, and stop when the background lights up.",
             "Some TVs call it Black level. Careful: on LG TVs of 2020 the item Black Level is another setting, the HDMI one.",
             "All the words missing, or BLACK TOO HIGH: first put the HDMI black level on Auto and the box on Automatic. Then adjust."],
            ["Al buio devi leggere 4 %, e se possibile 2 %. Mancano: alza la Luminosit\u00e0 un passo alla volta, e fermati quando lo sfondo si accende.",
             "Su alcune TV si chiama Livello del nero. Attenzione: sulle LG del 2020 la voce Livello nero \u00e8 un'altra, quella dell'HDMI.",
             "Mancano tutte, o leggi BLACK TOO HIGH: prima metti il nero HDMI su Auto e il box su Automatico. Poi regola."], .3)

    def paint(y):
        for x, word, code in ((800, "1 %", 18), (1920, "2 %", 20), (3040, "4 %", 25)):
            y[stencil(word, x, 800, 340, .5)] = code
        y[stencil("BLACK TOO HIGH", 1920, 1330, 260, .5)] = 5
    codes_clip(target, c, paint)


def make_white_words(target):
    c = Art(.1, .5)
    c.words("Words in the white \u00b7 Scritte nel bianco",
            ["You must read 92 %, 95 % and 98 %. One missing: lower Contrast until it comes back. Two missing: first HDMI black level on Auto.",
             "The white looks blue: choose a warmer color temperature (Warm 2). A little yellow at first is normal: your eyes get used to it."],
            ["Devi leggere 92 %, 95 % e 98 %. Ne manca una: abbassa il Contrasto finch\u00e9 torna. Ne mancano due: prima il nero HDMI su Auto.",
             "Il bianco \u00e8 azzurrino: scegli una temperatura colore pi\u00f9 calda (Caldo 2). Un po' giallino all'inizio \u00e8 normale: l'occhio si abitua."], .75, 1740)

    def paint(y):
        y[180:800, 120:1800] = 235
        for x, word, code in ((880, "92 %", 217), (1920, "95 %", 224), (2960, "98 %", 231)):
            y[stencil(word, x, 1090, 330, .5)] = code
    codes_clip(target, c, paint)


def make_noise_reduction(target):
    """Two words with the same average light as their background, drawn only by grain that changes in each picture.
    A filter that averages neighboring pictures or pixels erases the weak one first, then the strong one."""
    c = Art(.08, .5)
    c.words("Noise reduction \u00b7 Riduzione del rumore",
            ["You must read both words, drawn in shimmering grain: it is what gives a film its texture. Go close to the screen.",
             "Compare Noise reduction off and on. With it on, SOFT fades or smears: keep it off, and MPEG noise reduction too."],
            ["Devi leggere tutte e due le parole, fatte di grana che brulica: \u00e8 quella che d\u00e0 materia a un film. Avvicinati allo schermo.",
             "Confronta Riduzione del rumore spenta e accesa. Da accesa SOFT sbiadisce o si impasta: tienila spenta, e anche quella MPEG."], .75, 1740)
    a, y, _, _ = split(planes(c.a, "709", 8), 1920, 1080, "u1")
    y[180:800, 120:1800] = 110
    words = [(stencil("SOFT", 1920, 900, 330, .5), 5), (stencil("STRONG", 1920, 1500, 330, .5), 10)]
    rng = np.random.default_rng(9)

    def frames():
        for _ in range(12 * 24):
            b = a.copy()
            noise = rng.normal(0, 1, (1081, 1921)).astype(np.float32)
            noise = (noise[1:, 1:] + noise[:-1, 1:] + noise[1:, :-1] + noise[:-1, :-1]) / 2  # grains two pixels wide
            for where, strength in words:
                b[:1920 * 1080].reshape(1080, 1920)[where] = np.clip(np.round(110 + strength * noise[where]), 60, 160)
            yield b.tobytes()
    run(source((1920, 1080), 24, 8) + MOVIE + ["-crf", "19", "-tune", "grain"] + tagged("sdr") + WEB + [target], frames())


def make_sdr_no_badge(target):
    c = Art(.08, .5)
    for k, rgb in enumerate(((.78, .58, .48), (.55, .38, .30), (.25, .4, .7), (.3, .5, .25), (.7, .2, .18), (.85, .7, .2), (.5, .5, .5))):
        c.rect(EDGE + k * 480, 330, 480, 420, rgb)
    for k in range(11):
        c.rect(EDGE + k * 306, 790, 306, 300, k / 10)
    c.text(1920, 1380, "SDR", 220, .8, "middle")
    c.words("Normal video stays normal \u00b7 Il video normale resta normale",
            ["This file is SDR. The TV must not show an HDR or Dolby Vision badge, and must stay in its SDR picture mode.",
             "If a badge appears, the box turns everything into HDR: choose Match content as its dynamic range. Then play hdr10-levels:",
             "now the HDR badge must appear. If it doesn't, turn on the enhanced HDMI format of that port on the TV."],
            ["Questo file \u00e8 SDR. La TV non deve mostrare il logo HDR o Dolby Vision, e deve restare nella modalit\u00e0 immagine SDR.",
             "Se compare un logo, il box trasforma tutto in HDR: scegli Adatta ai contenuti come intervallo dinamico. Poi apri hdr10-levels:",
             "ora il logo HDR deve comparire. Se non compare, attiva sulla TV il formato HDMI avanzato di quella presa."], .8)
    codes_clip(target, c, lambda y: None, 15)


def make_local_dimming(target):
    """HDR. Small dim dots that form a word, and a bright square that passes beneath it."""
    c = Art(color(0))
    rng = np.random.default_rng(3)
    where = stencil("STARS", W // 2, 900, 480)
    for x, y in zip(rng.integers(EDGE, W - EDGE, 9000) // 4 * 4, rng.integers(320, 940, 9000) // 4 * 4):
        if where[y, x]:
            c.a[y:y + 4, x:x + 4] = color(float(rng.choice((3, 6, 12))))
    c.words("Local dimming",
            ["STARS must always be readable, also when the square is far away. The square must not drag a large glow behind it.",
             "Stars vanish: Local dimming one step down. Large glow: keep the level with the smallest. No such setting, or OLED: nothing to do."],
            ["STARS deve leggersi sempre, anche quando il quadrato \u00e8 lontano. Il quadrato non deve portarsi dietro un grande alone.",
             "Le stelle spariscono: Local dimming un passo pi\u00f9 basso. Alone grande: tieni il livello col pi\u00f9 piccolo. TV senza, o OLED: niente da fare."], color(8), 1700)
    a, y, _, _ = split(planes(c.a, "2020", 10), W, H)
    white = round(64 + 876 * float(pq(np.array(1000.))))
    path = W - 2 * EDGE - 200

    def frames():
        for i in range(20 * FPS):
            b = a.copy()
            x = EDGE + round(path * (1 - math.cos(2 * math.pi * i / (20 * FPS))) / 2)
            b[:W * H].reshape(H, W)[1160:1360, x:x + 200] = white
            yield b
    hdr_clip(target, FPS, frames(), label(1000, 1000, 20), moving=True)


# Processing clips --------------------------------------------------------------------------------

def make_detail(target):
    """The same 4K drawing, stored with fewer pixels: what the player or the TV adds on the way back is processing."""
    size = int(target.stem.split("-")[1][:-1])
    c = Art(.5)
    yy, xx = np.mgrid[-500:500, -500:500]
    r2 = (xx + .5) ** 2 + (yy + .5) ** 2
    zone = .5 + .35 * np.cos(math.pi * r2 / 1000)  # the lines reach two pixels at the edge of the circle
    star = np.where(np.sin(np.arctan2(yy + .5, xx + .5) * 36) > 0, .85, .15)
    for x, art in ((EDGE, zone), (EDGE + 1180, star)):
        part = c.a[340:1340, x:x + 1000]
        part[r2 < 490 ** 2] = art[r2 < 490 ** 2][:, None]
    for i, tall in enumerate((60, 44, 32, 24, 18, 13)):
        c.text(EDGE + 2360, 430 + sum((60, 44, 32, 24, 18, 13)[:i]) * 1.6 + 40 * i, "Film 1234567890", tall, .9)
    for i in range(12):  # slanted lines
        for k in range(900):
            x, y = EDGE + 2360 + k, 980 + i * 32 + k * (i + 1) // 24
            c.a[y:y + 2, x] = .1 + .07 * i
    c.words(f"Detail, {size}p \u00b7 Dettaglio, {size}p",
            ["Play the four sizes, with super resolution (SR, AI-SR) off and then on.",
             "Good: sharper letters. Outlines around them, or lines that the 2160p file does not have: lower it, or turn it off."],
            ["Apri le quattro misure, con la super risoluzione (SR, AI-SR) spenta e poi accesa.",
             "Bene: lettere pi\u00f9 nitide. Aloni intorno, o righe che il file a 2160p non ha: abbassala, o spegnila."], .95, 1700)
    raw = planes(c.a, "709", 8)
    command = source((W, H), 1, 8)
    if size < H:
        command[command.index("-vf") + 1] += f",scale={size * 16 // 9}:{size}:flags=lanczos+accurate_rnd+full_chroma_int"
    run(command + ["-r", 24, "-c:v", "libx264", "-crf", "8", "-profile:v", "high"] + tagged("sdr") + WEB + [target], (raw for _ in range(20)))


def make_pixel_exact(target):
    """A chessboard of single pixels, and words in the one gray that gives off the same light. Seen from a distance the two are equal.
    Any scaling or sharpening averages signals instead of light, the chessboard gets darker and the words appear."""
    dark, bright = .2, .75
    gray = ((dark ** 2.3 + bright ** 2.3) / 2) ** (1 / 2.3)  # 2.3 is between the usual TV gammas, 2.2 and 2.4
    c = Art(.08)
    c.words("Pixel by pixel, 4K \u00b7 Pixel per pixel, 4K",
            ["Sit at your usual distance. An even gray: every pixel of the file has its own pixel on the screen.",
             "If you read NOT 4K: set the box to 2160p, the TV to Just Scan or Original size, and Sharpness to its neutral value."],
            ["Siediti alla distanza di sempre. Grigio uniforme: ogni pixel del file ha il suo pixel sullo schermo.",
             "Se leggi NOT 4K: imposta il box su 2160p, la TV su Adatta allo schermo (Just Scan), e la Nitidezza sul valore neutro."], .7, 1700)
    yy, xx = np.mgrid[0:H, 0:W]
    board = np.where((xx + yy) % 2, dark, bright)
    board[stencil("NOT 4K", W // 2, 1285, 600)] = gray
    area = c.box(EDGE, 360, W - 2 * EDGE, 1180)
    c.a[area] = board[area][..., None]
    run(source((W, H), 1, 8) + ["-r", 24, "-c:v", "libx264", "-qp", "4", "-profile:v", "high", "-level", "5.1"] + tagged("sdr") + WEB + [target],
        (planes(c.a, "709", 8) for _ in range(20)))


def make_constant(target):
    """A center that never changes, inside surroundings made to wake up scene recognition and dynamic contrast."""
    rng = np.random.default_rng(1)
    s = .5
    noise = rng.normal(0, 1, (1080, 1920, 1)).astype(np.float32)
    down = np.linspace(0, 1, 1080, dtype=np.float32)[:, None, None]

    def paint(top, bottom, grain=0.):
        return np.array(top, np.float32) * (1 - down) + np.array(bottom, np.float32) * down + grain * noise
    night = paint((.01, .01, .03), (.03, .03, .05))
    night[noise[..., 0] > 3.6] = .9
    around = {"Black \u00b7 Nero": paint((0, 0, 0), (0, 0, 0)), "Sky \u00b7 Cielo": paint((.25, .5, .9), (.7, .82, .95)),
              "Grass \u00b7 Prato": paint((.2, .42, .1), (.3, .55, .15), .07), "Sunset \u00b7 Tramonto": paint((.35, .15, .35), (.95, .5, .15)),
              "Night \u00b7 Notte": night, "Snow \u00b7 Neve": paint((.85, .88, .92), (.96, .96, .97), .015)}
    pictures = []
    for i, (name, back) in enumerate(around.items()):
        c = Art(0, s)
        c.a[:] = np.clip(back, 0, 1)
        c.rect(0, 1600, W, 560, .1)
        c.rect(0, 130, W, 150, .1)
        c.rect(1020, 560, 1800, 800, .22)
        for k in range(9):
            c.rect(1100 + k * 182, 640, 182, 260, .1 + .1 * k)
        for k, rgb in enumerate(((.78, .58, .48), (.25, .4, .7), (.3, .5, .25), (.7, .2, .18), (.85, .7, .2))):
            c.rect(1100 + k * 328, 980, 300, 300, rgb)
        c.words(f"Constant center \u00b7 Centro costante: {name}",
                ["The center is the same in every scene: only the surroundings change, every four seconds.",
                 "If the center changes: turn off AI Picture, Dynamic contrast, Energy saving and the light sensor, one at a time."],
                ["Il centro \u00e8 uguale in tutte le scene: cambia solo il contorno, ogni quattro secondi.",
                 "Se il centro cambia: spegni Immagine AI, Contrasto dinamico, Risparmio energetico e sensore di luce, uno per volta."], .75, 1740)
        pictures += [planes(c.a, "709", 8)] * 4
    run(source((1920, 1080), 1, 8) + ["-r", 24, "-c:v", "libx264", "-crf", "12", "-profile:v", "high", "-level", "4.1"]
        + tagged("sdr") + WEB + [target], pictures)


# Sound clips -------------------------------------------------------------------------------------

RATE, TURN = 48000, 3  # samples a second; seconds for each speaker, of which the last half is silent
PLACES = {  # channel: (name, position on the drawing)
    "FL": ("Left \u00b7 Sinistra", 1180, 480), "FC": ("Center \u00b7 Centro", 1920, 430), "FR": ("Right \u00b7 Destra", 2660, 480),
    "SL": ("Surround left \u00b7 sinistro", 1000, 1010), "SR": ("Surround right \u00b7 destro", 2840, 1010),
    "BL": ("Back left \u00b7 Dietro sinistra", 1400, 1400), "BR": ("Back right \u00b7 Dietro destra", 2440, 1400),
    "LFE": ("Subwoofer", 1550, 430)}
LAYOUTS = {"2.0": ("stereo", ("FL", "FR")), "5.1": ("5.1(side)", ("FL", "FR", "FC", "LFE", "SL", "SR")),
           "7.1": ("7.1", ("FL", "FR", "FC", "LFE", "BL", "BR", "SL", "SR"))}
ROUND = ("FL", "FC", "FR", "SR", "BR", "BL", "SL", "LFE")  # once around the room, then the subwoofer
SOUND = {  # file: (name on the screen, layout, ffmpeg options, what a receiver shows when it gets the original)
    "pcm-2.0.mkv": ("PCM 2.0", "2.0", ["-c:a", "pcm_s24le"], "PCM"),
    "pcm-5.1.mkv": ("PCM 5.1", "5.1", ["-c:a", "pcm_s24le"], "PCM, Multi"),
    "pcm-7.1.mkv": ("PCM 7.1", "7.1", ["-c:a", "pcm_s24le"], "PCM, Multi"),
    "aac-5.1.mp4": ("AAC 5.1", "5.1", ["-c:a", "aac", "-b:a", "448k"], "PCM"),
    "flac-5.1.mkv": ("FLAC 5.1", "5.1", ["-c:a", "flac"], "PCM"),
    "dolby-digital-5.1.mp4": ("Dolby Digital 5.1", "5.1", ["-c:a", "ac3", "-b:a", "640k"], "Dolby Digital, DD, Dolby D"),
    "dolby-digital-plus-5.1.mp4": ("Dolby Digital Plus 5.1", "5.1", ["-c:a", "eac3", "-b:a", "768k"], "Dolby Digital Plus, DD+, Dolby D+"),
    "dolby-truehd-5.1.mkv": ("Dolby TrueHD 5.1", "5.1", ["-c:a", "truehd", "-strict", "-2"], "Dolby TrueHD"),
    "dts-5.1.mkv": ("DTS 5.1", "5.1", ["-c:a", "dca", "-strict", "-2", "-b:a", "1509k"], "DTS"),
    "dts-hd-ma-5.1.mkv": ("DTS-HD Master Audio 5.1", "5.1", ["-c:a", "copy"], "DTS-HD MA, DTS-HD Master, DTS-HD MSTR"),
}


def noise(low, high, seconds, level, seed):
    """Pink noise between two frequencies, `level` dB below full scale (RMS), with soft ends."""
    n = round(seconds * RATE)
    f = np.fft.rfftfreq(n, 1 / RATE)
    spectrum = np.exp(2j * math.pi * np.random.default_rng(seed).random(len(f))) / np.sqrt(np.maximum(f, 1))
    spectrum *= 1 / (1 + (low / np.maximum(f, 1)) ** 8) / (1 + (f / high) ** 8)
    sound = np.fft.irfft(spectrum, n)
    sound *= 10 ** (level / 20) / np.sqrt(np.mean(sound ** 2))
    ramp = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (.02 * RATE))
    return sound * ramp


def write_wav(path, samples):
    """24 bits, little endian, without header: ffmpeg is told the rest."""
    v = np.clip(np.round(samples * 2 ** 23), -2 ** 23, 2 ** 23 - 1).astype("<i4")
    path.write_bytes(v.view("u1").reshape(-1, 4)[:, :3].tobytes())


def advice(name, shows):
    """What the display of a receiver or soundbar should say, in English and Italian."""
    if name.startswith("PCM"):
        return (["PCM is not coded: there is nothing to decode. The receiver or soundbar shows PCM or Multi.",
                 "Only left and right play: on the TV choose eARC and Pass through or Auto; on the box, Surround sound on Automatic."],
                ["Il PCM non \u00e8 codificato: non c'\u00e8 niente da decodificare. Sul sintoamplificatore leggi PCM o Multi.",
                 "Suonano solo sinistra e destra: sulla TV scegli eARC e Passthrough o Auto; sul box, audio surround su Automatico."])
    if shows == "PCM":
        return (["The player always decodes this format. The receiver or soundbar shows PCM, and that is right.",
                 "No sound: this format is not supported."],
                ["Questo formato lo decodifica sempre il lettore. Sul sintoamplificatore leggi PCM, ed \u00e8 giusto.",
                 "Nessun suono: il formato non \u00e8 supportato."])
    if "TrueHD" in shows or "DTS" in shows:
        return ([f"Original sound passed on (passthrough): the receiver or soundbar shows {shows}.",
                 "It shows PCM: the player decodes it, and on many boxes that is normal. No sound: this format is not supported."],
                [f"Suono originale inoltrato (passthrough): il sintoamplificatore o la soundbar mostra {shows}.",
                 "Mostra PCM: lo decodifica il lettore, e su molti box \u00e8 normale. Nessun suono: il formato non \u00e8 supportato."])
    return ([f"Original sound passed on (passthrough): the receiver or soundbar shows {shows}.",
             "It shows PCM: turn on Pass through or Auto in the sound output. No sound: this format is not supported, choose another track."],
            [f"Suono originale inoltrato (passthrough): il sintoamplificatore o la soundbar mostra {shows}.",
             "Mostra PCM: attiva Passthrough o Auto nell'uscita audio. Nessun suono: il formato non \u00e8 supportato, scegli un'altra traccia."])


def make_sound(target):
    name, layout, options, shows = SOUND[target.name]
    code, channels = LAYOUTS[layout]
    order = [ch for ch in ROUND if ch in channels]
    pictures = []
    for lit in order:
        c = Art(.08, .5)
        c.rect(840, 560, 2160, 1000, .13)
        c.rect(1500, 330, 840, 14, .5)  # the screen
        c.rect(1830, 1080, 180, 130, .35)  # the sofa
        for ch in channels:
            _, x, y = PLACES[ch]
            on = ch == lit
            c.rect(x - 70, y - 50, 140, 130, (.95, .8, .2) if on else .3)
        c.text(1920, 850, PLACES[lit][0], 64, .95, "middle")
        c.words(name, *advice(name, shows), .75, 1740)
        pictures += [planes(c.a, "709", 8)] * TURN
    samples = np.zeros((len(order) * TURN * RATE, len(channels)))
    for i, ch in enumerate(order):
        band = (35, 80) if ch == "LFE" else (500, 2000)
        weak = target.name == "dts-5.1.mkv" and ch == "LFE"  # ffmpeg's DTS encoder loses about 6 dB in this channel
        sound = noise(*band, TURN - .5, -13.5 if weak else -20, i)
        samples[i * TURN * RATE:][:len(sound), channels.index(ch)] = sound
    with_sound(target, (1920, 1080), 24, 1, pictures, samples, code, options)


class DcaxllConfig(ctypes.Structure):
    _fields_ = [(n, ctypes.c_int) for n in ("channels", "sample_rate", "pcm_bits", "exss_profile", "max_fixed_order", "max_adapt_order", "seg_search",
                                           "allow_linear", "allow_hybrid", "max_unary", "min_size_bits", "patch_core_header")]


def dts_hd_master_audio(samples, folder):
    """A normal DTS track for old receivers (ffmpeg), and beside it the exact sound (dcaxll): together they are DTS-HD Master Audio."""
    unit = 512
    pcm = np.clip(np.round(samples * 2 ** 23), -2 ** 23, 2 ** 23 - 1).astype(np.int32)
    units = -(-len(pcm) // unit)
    pcm = np.concatenate([pcm, np.zeros(((units + 2) * unit - len(pcm), 6), np.int32)])
    louder = pcm / 2 ** 23
    louder[:, 3] *= 10 ** (6.5 / 20)  # ffmpeg's DTS encoder loses about 6 dB in the subwoofer channel
    write_wav(Path(folder, "core.raw"), louder)
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s24le", "-ar", RATE, "-ch_layout", "5.1(side)", "-i", Path(folder, "core.raw"),
         "-c:a", "dca", "-strict", "-2", "-b:a", "1509k", "-f", "dts", Path(folder, "core.dts")])
    core = Path(folder, "core.dts").read_bytes()
    lib = ctypes.CDLL(os.environ.get("DCAXLL", "dcaxll"))
    lib.dcaxll_enc_create.restype = ctypes.c_void_p
    lib.dcaxll_enc_encode_unit.restype = ctypes.c_long
    config = DcaxllConfig()
    lib.dcaxll_config_default(ctypes.byref(config), 6)
    encoder = ctypes.c_void_p(lib.dcaxll_enc_create(ctypes.byref(config)))
    assert encoder, "dcaxll refused the configuration"
    at = lib.dcaxll_core_frame_size(core, ctypes.c_size_t(len(core)))  # ffmpeg's first packet is silence: packet n+1 goes with sound n
    buffer, out = ctypes.create_string_buffer(1 << 16), []
    for i in range(units):
        size = lib.dcaxll_core_frame_size(core[at:at + 16], ctypes.c_size_t(len(core) - at))
        channels = [np.ascontiguousarray(pcm[i * unit:(i + 1) * unit, ch]) for ch in range(6)]
        pointers = (ctypes.c_void_p * 6)(*[ch.ctypes.data for ch in channels])
        n = lib.dcaxll_enc_encode_unit(encoder, pointers, core[at:at + size], ctypes.c_size_t(size), buffer, ctypes.c_size_t(len(buffer)), None)
        assert n > 0, f"dcaxll error {n}"
        out.append(buffer.raw[:n])
        at += size
    lib.dcaxll_enc_destroy(encoder)
    return b"".join(out)


def make_steps(target):
    """One sound a step, left and right together: louder and louder, or lower and lower."""
    quiet = "quiet" in target.stem
    values = [-60, -54, -48, -42, -36, -30, -24, -18] if quiet else [200, 160, 125, 100, 80, 63, 50, 40, 31.5, 25]
    pictures, sounds = [], []
    for i, value in enumerate(values):
        c = Art(.08, .5)
        for k in range(len(values)):
            tall = 90 + 90 * k if quiet else 850 - 80 * k
            c.rect(EDGE + 40 + k * (3280 // len(values)), 1330 - tall, 3280 // len(values) - 40, tall, (.95, .8, .2) if k == i else .25)
        c.text(W // 2, 1470, (f"{i + 1}   {value} dB" if quiet else f"{value:g} Hz").replace("-", "\u2212"), 90, .95, "middle")
        if quiet:
            c.words("Quiet and loud \u00b7 Piano e forte",
                    ["Set the volume so that you just hear step 2. Each step must be clearly louder than the one before.",
                     "Steps 6, 7 and 8 sound alike: turn off Night mode, Auto volume, Volume leveling and AI sound. Late at night they are useful."],
                    ["Regola il volume in modo da sentire appena il gradino 2. Ognuno deve essere chiaramente pi\u00f9 forte del precedente.",
                     "6, 7 e 8 sembrano uguali: spegni Modalit\u00e0 notte, Volume automatico, Livellamento e Audio AI. A notte fonda sono utili."], .75, 1740)
        else:
            c.words("Bass, step by step \u00b7 Bassi, gradino per gradino",
                    ["All equally strong in the file. At the bottom they fade out: the limit of your speakers and of our ears. It is normal.",
                     "One missing in the middle: move the subwoofer, or change its crossover. One that booms: take the subwoofer out of the corner."],
                    ["Nel file hanno tutti la stessa forza. In fondo svaniscono: \u00e8 il limite dei diffusori e del nostro orecchio. \u00c8 normale.",
                     "Ne manca uno in mezzo: sposta il subwoofer, o cambia frequenza di taglio o fase. Uno rimbomba: allontana il subwoofer dall'angolo."], .75, 1740)
        pictures += [planes(c.a, "709", 8)] * TURN
        one = noise(500, 2000, TURN - .5, value, 1) if quiet else noise(value / 2 ** (1 / 6), value * 2 ** (1 / 6), TURN - .5, -20, i)
        sounds.append(np.concatenate([one, np.zeros(TURN * RATE - len(one))]))
    with_sound(target, (1920, 1080), 24, 1, pictures, np.repeat(np.concatenate(sounds)[:, None], 2, 1), "stereo", ["-c:a", "aac", "-b:a", "256k"])


def with_sound(target, size, fps, input_fps, pictures, samples, layout, options):
    with tempfile.TemporaryDirectory() as folder:
        sound = Path(folder, "sound.raw")
        kind = ["-f", "s24le", "-ar", RATE, "-ch_layout", layout, "-i", sound]
        if "copy" in options:
            sound.write_bytes(dts_hd_master_audio(samples, folder))
            kind = ["-f", "dts", "-i", sound]
        else:
            write_wav(sound, samples)
        command = source(size, input_fps, 8)
        at = command.index("-vf")
        command[at:at] = kind
        run(command + ["-r", fps, "-c:v", "libx264", "-crf", "16", "-profile:v", "high", "-level", "4.2", "-g", "48", *options]
            + tagged("sdr") + (WEB if target.suffix == ".mp4" else FINISH) + [target], pictures)


def make_lip_sync(target):
    """60 pictures a second. The needle crosses the zero of the scale, in milliseconds, exactly when the click sounds."""
    fps, beat, beats = 60, 2, 10
    c = Art(.08, .5)
    c.rect(EDGE, 900, 3360, 6, .5)
    for ms in range(-400, 401, 50):
        x = W / 2 + ms * 4
        c.rect(x - 2, 860, 4, 46, .5)
        if ms % 100 == 0:
            c.text(x, 980, f"{ms}".replace("-", "\u2212"), 34, .6, "middle")
    c.words("Lip sync \u00b7 Sincronia audio e video: " + ("PCM" if "pcm" in target.name else "Dolby Digital"),
            ["Flash and click must come together. Read where the needle is when you hear the click.",
             "Left of 0: the sound is early, raise the audio delay. Right: it is late, lower the delay or turn off the sound effects."],
            ["Lampo e clic devono arrivare insieme. Leggi dov'\u00e8 la lancetta quando senti il clic.",
             "A sinistra dello 0: il suono \u00e8 in anticipo, aumenta il ritardo audio. A destra: \u00e8 in ritardo, riducilo o spegni gli effetti audio."], .75, 1740)
    base = np.floor(16 + 219 * c.a[..., 0] + .5).astype("u1")
    chroma = bytes([128]) * (1920 * 1080 // 2)

    def frames():
        for i in range(beat * beats * fps):
            y = base.copy()
            ms = ((i + fps) % (beat * fps) - fps) * 1000 / fps  # -1000 to 983, zero at every beat after the first
            x = round(960 + ms * 2)
            if 4 <= x < 1916:
                y[300:450, x - 3:x + 3] = 220
            if ms == 0 and i:
                y[520:760, 760:1160] = 235
            yield y.tobytes() + chroma
    samples = np.zeros((beat * beats * RATE, 6 if "dolby" in target.name else 2))
    t = np.arange(round(.03 * RATE)) / RATE
    click = .4 * np.sin(2 * math.pi * 1000 * t) * np.exp(-t * 90)
    for k in range(1, beats):
        where = slice(k * beat * RATE, k * beat * RATE + len(click))
        if samples.shape[1] == 6:
            samples[where, 2] = click
        else:
            samples[where] = click[:, None]
    if samples.shape[1] == 6:
        with_sound(target, (1920, 1080), fps, fps, frames(), samples, "5.1(side)", ["-c:a", "ac3", "-b:a", "640k"])
    else:
        with_sound(target, (1920, 1080), fps, fps, frames(), samples, "stereo", ["-c:a", "pcm_s24le"])


# Heavy clips -------------------------------------------------------------------------------------
# A 4K disc needs 50 to 100 Mbps, and such a clip is too large for the repository. So only one second is kept (tools/test_pack),
# and the site build repeats it: the second begins with a complete picture and nothing in it refers to the others.

def make_heavy(rate):
    """One second of 4K HEVC, 10 bits, at a constant `rate` in Mbps: fine noise, different in each picture, which cannot be compressed."""
    c = Art(.25)
    c.words(f"Heavy 4K clip, {rate} Mbps \u00b7 Filmato 4K pesante, {rate} Mbps",
            ["The blocks run smoothly: your device can keep up with this much data.",
             "They stop or jerk: the chip, the USB stick or the network is too slow. Try the lighter file."],
            ["I blocchi scorrono fluidi: il tuo apparecchio regge questa quantit\u00e0 di dati.",
             "Si fermano o vanno a scatti: \u00e8 troppo lento il chip, la chiavetta o la rete. Prova il file pi\u00f9 leggero."], .8, 1700)
    a, y, _, _ = split(planes(c.a, "709", 10), W, H)
    rng = np.random.default_rng(3)

    def frames():
        for i in range(FPS):
            picture = a.copy()
            light = picture[:W * H].reshape(H, W)
            light[340:1500] = np.clip(light[340:1500] + rng.normal(0, 24 if rate < 60 else 40, (1160, W)), 64, 940)
            for k in range(-1, 4):  # four blocks, each in the place of the next after one second
                x = k * W // 4 + i * (W // 4) // FPS
                light[1120:1360, max(x, 0):max(x + 240, 0)] = 800
            yield picture
    params = (f"log-level=error:bitrate={rate * 1000}:vbv-maxrate={rate * 1000}:vbv-bufsize={rate * 1000}:strict-cbr=1:keyint={FPS}:min-keyint={FPS}:"
              "scenecut=0:bframes=0:open-gop=0:repeat-headers=1:level-idc=51:high-tier=1:aq-mode=0")
    target = HEAVY / f"heavy-{rate}.mp4"
    run(source((W, H), FPS, 10) + ["-c:v", "libx265", "-preset", "fast", "-tag:v", "hvc1", "-x265-params", params] + tagged("sdr") + WEB + [target], frames())
    print("made", target.name, target.stat().st_size // 1024, "KB", flush=True)


def boxes(data, start=0, end=None):
    """The boxes of an MP4 file: (type, start of the content, end)."""
    end = len(data) if end is None else end
    while start < end:
        size, kind = struct.unpack_from(">I4s", data, start)
        yield kind, start + 8, start + size
        start += size


def repeat(data, times):
    """A short MP4 with one video track, `times` times longer: the same pictures again and again, and an index that lists them all."""
    top = {kind: (a, b) for kind, a, b in boxes(data)}
    movie = data[slice(*top[b"mdat"])]

    def rebuild(a, b):
        out = b""
        for kind, x, y in boxes(data, a, b):
            body = data[x:y]
            if kind in (b"trak", b"edts", b"mdia", b"minf", b"stbl"):
                body = rebuild(x, y)
            elif kind in (b"mvhd", b"mdhd", b"tkhd"):
                assert body[0] == 0
                at = 20 if kind == b"tkhd" else 16
                body = body[:at] + struct.pack(">I", struct.unpack_from(">I", body, at)[0] * times) + body[at + 4:]
            elif kind == b"elst":
                assert struct.unpack_from(">II", body) == (0, 1)
                body = body[:8] + struct.pack(">I", struct.unpack_from(">I", body, 8)[0] * times) + body[12:]
            elif kind == b"stsz":
                fixed, count = struct.unpack_from(">II", body, 4)
                assert not fixed
                body = body[:4] + struct.pack(">II", 0, count * times) + body[12:] * times
            elif kind == b"stts":
                entries, count, step = struct.unpack_from(">III", body, 4)
                assert entries == 1
                body = body[:4] + struct.pack(">III", 1, count * times, step)
            elif kind == b"stss":
                count = struct.unpack_from(">I", body, 4)[0]
                keys = struct.unpack_from(f">{count}I", body, 8)
                body = body[:4] + struct.pack(f">I{count * times}I", count * times, *[k + FPS * n for n in range(times) for k in keys])
            elif kind == b"stsc":  # one chunk a second
                body = body[:4] + struct.pack(">IIII", 1, 1, FPS, 1)
            elif kind == b"stco":
                body = body[:4] + struct.pack(f">I{times}I", times, *[len(movie) * n for n in range(times)])
            else:
                assert kind not in (b"ctts", b"co64"), kind
            out += struct.pack(">I4s", len(body) + 8, kind) + body
        return out
    head = data[:top[b"ftyp"][1]]
    index = rebuild(*top[b"moov"])
    index = struct.pack(">I4s", len(index) + 8, b"moov") + index
    at = index.index(b"stco") + 4
    places = struct.unpack_from(f">{times}I", index, at + 8)
    first = len(head) + len(index) + 8
    index = index[:at + 8] + struct.pack(f">{times}I", *[p + first for p in places]) + index[at + 8 + 4 * times:]
    return head + index + struct.pack(">I4s", len(movie) * times + 8, b"mdat") + movie * times


# Dolby's license allows only your own tests and forbids passing the clips on: never add them to the repository or to the ZIP.
# https://ott.dolby.com/spott_releases/eula.html
DOLBY = "https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/"
ATMOS = [DOLBY + "Test_Signals/muxed_streams/MP4/Example/" + name + "_6ch_640kbps_ddp_joc.mp4"
         for name in ("ChID_voices_1280x720p_25fps_h264", "ChID_voices_1920x1080p_25fps_h265", "AVSync_1280x720p_25fps_h264")]


def atmos(folder):
    folder.mkdir(parents=True, exist_ok=True)
    print("For your own tests only: Dolby does not allow passing these files on.")
    for url in ATMOS:
        target = folder / url.rsplit("/", 1)[1]
        urllib.request.urlretrieve(url, target)
        print("saved", target, round(target.stat().st_size / 1e6, 1), "MB")


def heavy(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for rate in HEAVY_RATES:
        target = folder / f"hevc-4k24-{rate}mbps.mp4"
        target.write_bytes(repeat((HEAVY / f"heavy-{rate}.mp4").read_bytes(), HEAVY_SECONDS))
        print("wrote", target, round(target.stat().st_size / 1e6, 1), "MB")


# -------------------------------------------------------------------------------------------------

def make(path):
    target = FOLDER / path
    target.parent.mkdir(parents=True, exist_ok=True)
    special = {"hdr10-levels": make_hdr10_levels, "hdr10-hidden-text": make_hidden_hdr10, "hdr10plus-hidden-text": make_hidden_hdr10plus,
               "dolby-vision-8.1-hidden-text": make_hidden_dolby_vision, "av1-film-grain-4k24": make_film_grain, "pixel-exact-2160p": make_pixel_exact,
               "hdr10plus-a-b": make_hdr10plus, "dolby-vision-8.1-a-b": make_dolby_vision_8,
               "dolby-vision-5-colors": make_dolby_vision_5, "hlg-levels": make_hlg, "constant-center": make_constant,
               "faults-60": make_faults, "sharp-motion-60": make_sharp_motion, "black-words": make_black_words, "white-words": make_white_words,
               "noise-reduction-24": make_noise_reduction, "sdr-no-badge": make_sdr_no_badge, "local-dimming-hdr": make_local_dimming,
               "quiet-and-loud": make_steps, "bass-steps": make_steps,
               "hdr10-says-1000-nits": lambda t: make_label_clip(t, 1000), "hdr10-says-10000-nits": lambda t: make_label_clip(t, 10000)}
    if target.stem in special:
        special[target.stem](target)
    elif path.startswith("3-"):
        make_codec(target)
    elif path.startswith("4-motion/pan"):
        make_pan(target)
    elif path.startswith("4-"):
        make_motion(target)
    elif path.startswith("5-"):
        make_detail(target)
    elif "lip-sync" in path:
        make_lip_sync(target)
    else:
        make_sound(target)
    print("made", path, target.stat().st_size // 1024, "KB", flush=True)


def main(argv):
    if argv[:1] == ["--zip"]:
        archive(Path(argv[1]) if len(argv) > 1 else FOLDER / ARCHIVE)
    elif argv[:1] == ["--heavy"] and len(argv) == 2:
        heavy(Path(argv[1]))
    elif argv[:1] == ["--atmos"] and len(argv) == 2:
        atmos(Path(argv[1]))
    elif argv[:1] == ["--make"]:
        setup()
        for path in CLIPS:
            if len(argv) == 1 or any(word in path for word in argv[1:]):
                make(path)
        for rate in HEAVY_RATES:
            if len(argv) == 1 or f"heavy-{rate}" in argv[1:]:
                make_heavy(rate)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
