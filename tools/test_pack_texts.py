"""Words on the screen of the test clips: title, two lines in English, two lines in Italian.

Read from a sofa, on a TV that may be small: large letters, so two short lines for each language and no more.
First what you should see, then the first thing to change. The reasons are on the page (wiki/16-test-files.md).
"""

SMOOTH = ("As smooth as live TV: turn off motion smoothing (TruMotion, Picture Clarity, Motionflow).",
          "Fluido come una diretta: spegni l'interpolazione (TruMotion, Motionflow, Nitidezza schermo).")
FENCE = ("Look at the fence. Broken or trembling edges around the posts: motion smoothing is on.",
         "Guarda la staccionata. Bordi rotti o tremolanti intorno ai pali: l'interpolazione è attiva.")

TEXTS = {
    # 0-start-here, in the order of the ten steps
    "sdr-no-badge": (
        "Step 1 of 10 · Passo 1 di 10 · SDR",
        ["Normal video: the TV must not show an HDR or Dolby Vision badge.",
         "A badge appears: on the box, set the dynamic range to Match content."],
        ["Video normale: la TV non deve mostrare il logo HDR o Dolby Vision.",
         "Il logo compare: sul box, intervallo dinamico su Adatta ai contenuti."]),
    "hdr10-levels": (
        "Step 2 of 10 · Passo 2 di 10 · HDR10, nit",
        ["The HDR badge must appear. If not: HDR on in the box, enhanced HDMI format on in the TV.",
         "In the dark you see the bars from 0.5 up. Bright bars that vanish: normal on a dim TV."],
        ["Deve comparire il logo HDR. Se no: HDR attivo sul box, formato HDMI avanzato sulla TV.",
         "Al buio vedi le barre da 0,5 in su. Quelle chiare spariscono? Normale se la TV è poco luminosa."]),
    "pixel-exact-2160p": (
        "Step 3 of 10 · Passo 3 di 10 · 4K",
        ["From your usual seat you see an even gray: the picture is shown pixel by pixel.",
         "You read NOT 4K: box at 2160p, TV on Just Scan or Original, then lower Sharpness."],
        ["Dal tuo posto vedi un grigio uniforme: l'immagine è mostrata pixel per pixel.",
         "Leggi NOT 4K: box a 2160p, TV su Adatta allo schermo (Just Scan), poi abbassa la Nitidezza."]),
    "black-words": (
        "Step 4 of 10 · Passo 4 di 10 · Black · Nero",
        ["In the dark you read 4 %, maybe 2 %. Missing: raise the black level (Brightness, Shadow Detail).",
         "No words: HDMI black level on Auto. BLACK TOO HIGH: the same, then lower the black level."],
        ["Al buio leggi 4 %, forse 2 %. Mancano: alza il livello del nero (Luminosità, Dettagli ombre).",
         "Nessuna scritta: nero HDMI su Auto. BLACK TOO HIGH: lo stesso, poi abbassa il livello del nero."]),
    "white-words": (
        "Step 5 of 10 · Passo 5 di 10 · White · Bianco",
        ["You read 92 %, 95 % and 98 %. One is missing: lower Contrast until it comes back.",
         "Two or three are missing: first put the HDMI black level on Auto."],
        ["Leggi 92 %, 95 % e 98 %. Ne manca una: abbassa il Contrasto finché torna.",
         "Ne mancano due o tre: prima metti il nero HDMI su Auto."]),
    "pan-24": (
        "Step 6 of 10 · Passo 6 di 10 · 24",
        ["Small steps, all equal: right. Uneven: match the frame rate, on the box (Always) and in the player.", SMOOTH[0]],
        ["Piccoli passi, tutti uguali: giusto. Zoppicano: adatta la frequenza, sul box (Sempre) e nel lettore.", SMOOTH[1]]),
    "pan-25": (
        "Step 6 of 10 · Passo 6 di 10 · 25",
        ["Small steps, all equal: right. Uneven: match the frame rate, on the box (Always) and in the player.", SMOOTH[0]],
        ["Piccoli passi, tutti uguali: giusto. Zoppicano: adatta la frequenza, sul box (Sempre) e nel lettore.", SMOOTH[1]]),
    "noise-reduction-24": (
        "Step 7 of 10 · Passo 7 di 10 · Grain · Grana",
        ["Go close. You read SOFT and STRONG, drawn in shimmering grain like that of films.",
         "Noise reduction on: SOFT fades? Keep it off, and the MPEG one too. Do not pause here."],
        ["Avvicinati. Leggi SOFT e STRONG, fatte di grana che brulica come quella dei film.",
         "Accendi Riduzione del rumore: SOFT sbiadisce? Tienila spenta, anche MPEG. Non usare la pausa."]),
    "constant-center": (
        "Step 8 of 10 · Passo 8 di 10",
        ["The center never changes, only the surroundings do, every four seconds.",
         "It changes: turn off AI Picture, Dynamic contrast, Energy saving, Motion Eye Care, one by one."],
        ["Il centro non cambia mai: cambia solo il contorno, ogni quattro secondi.",
         "Cambia: spegni Immagine AI, Contrasto dinamico, Risparmio energetico, Motion Eye Care, a turno."]),
    "local-dimming-hdr": (
        "Step 9 of 10 · Passo 9 di 10 · Local dimming",
        ["You always read STARS, and the square has little glow. OLED, or no such setting: skip this.",
         "Stars vanish: one level lower. Large glow: keep the level that glows least."],
        ["Leggi sempre STARS, e il quadrato ha poco alone. OLED, o TV senza questa voce: salta.",
         "Le stelle spariscono: un livello più basso. Alone grande: tieni il livello che ne fa meno."]),
    "quiet-and-loud": (
        "Step 10 of 10 · Passo 10 di 10 · Volume",
        ["First set the volume: you just hear the noise. Then each step is clearly louder.",
         "6, 7 and 8 alike: turn off Night mode, Auto volume, Volume leveling and AI sound."],
        ["Prima regola il volume: senti appena il rumore. Poi ogni gradino è chiaramente più forte.",
         "6, 7 e 8 uguali: spegni Modalità notte, Volume automatico, Livellamento e Audio AI."]),

    # 2-hdr
    "hdr10-says-1000-nits": (
        "HDR10: the file says 1,000 nits · Il file dichiara 1.000 nit",
        ["Play this file, then its twin: only a label inside the file changes, not the picture.",
         "Photograph both with the same exposure. Equally bright: your TV ignores the label."],
        ["Apri questo file, poi il gemello: cambia solo un'etichetta nel file, non l'immagine.",
         "Fotografali con la stessa esposizione. Stessa luce: la tua TV ignora l'etichetta."]),
    "hdr10-hidden-text": (
        "HDR10, hidden words · Scritte nascoste",
        ["Top, from the sofa: you clearly read NOT HDR? HDR on in the box, enhanced HDMI in the TV.",
         "Below, in the dark: 10 and BIT equally faint. Only one: on the box, color format on Automatic."],
        ["In alto, dal divano: leggi bene NOT HDR? HDR attivo sul box, formato HDMI avanzato sulla TV.",
         "Sotto, al buio: 10 e BIT ugualmente deboli. Una sola: sul box, formato colore su Automatico."]),
    "hdr10plus-hidden-text": (
        "HDR10+, hidden words · Scritte nascoste",
        ["HDR10+ OK lights up every 3 seconds: your TV really uses HDR10+.",
         "Nothing lights up: normal on every LG, and on any TV without HDR10+."],
        ["HDR10+ OK si accende ogni 3 secondi: la tua TV usa davvero l'HDR10+.",
         "Non si accende niente: normale su tutte le LG, e su ogni TV senza HDR10+."]),
    "a-b": (  # {0}: the name of the format
        "{0}: A and B · A e B",
        ["The letter changes every 4 seconds, the picture never does.",
         "The brightness jumps with the letter: your TV uses the {0} data."],
        ["La lettera cambia ogni 4 secondi, l'immagine mai.",
         "La luminosità salta con la lettera: la tua TV usa i dati {0}."]),
    "dolby-vision-8.1-hidden-text": (
        "Dolby Vision 8.1, hidden words · Scritte nascoste",
        ["Green words DOLBY VISION OK: your player and your TV really decode Dolby Vision.",
         "White words HDR10 ONLY: normal without Dolby Vision. If the TV has it: enhanced HDMI format on."],
        ["Scritta verde DOLBY VISION OK: il lettore e la TV decodificano davvero il Dolby Vision.",
         "Scritta bianca HDR10 ONLY: normale senza Dolby Vision. Se la TV ce l'ha: HDMI avanzato."]),
    "dolby-vision-5-colors": (
        "Dolby Vision, profile 5 · Profilo 5",
        ["Green words DOLBY VISION OK, and natural colors: Dolby Vision is really decoded.",
         "No words, and purple and green patches: it is not. Normal on a TV without Dolby Vision."],
        ["Scritta verde DOLBY VISION OK, e colori naturali: il Dolby Vision viene decodificato.",
         "Nessuna scritta, e riquadri viola e verdi: no. Normale se la TV non ha il Dolby Vision."]),
    "hlg-levels": (
        "HLG, percent of the signal · Percentuale del segnale",
        ["The steps climb without jumps, and the grays are gray.",
         "No HDR badge: enhanced HDMI format on in the TV, and HLG allowed on the box."],
        ["I gradini salgono senza salti, e i grigi sono grigi.",
         "Nessun logo HDR: attiva il formato HDMI avanzato sulla TV, e permetti l'HLG sul box."]),

    # 3-codecs
    "codec": ("", ["It plays, and the white block runs smoothly: this format works on your player."],
              ["Il video parte e il blocco bianco scorre fluido: il formato funziona sul tuo lettore."]),
    "codec-60": ("", ["It plays, and you can't read LOST FRAMES in the gray box: this format works."],
                 ["Il video parte e nel riquadro grigio non leggi LOST FRAMES: il formato funziona."]),
    "bands-10": ("", ["Wide bands in the sky: turn off dynamic contrast and sharpening. Box: color format on Automatic."],
                 ["Fasce larghe nel cielo: spegni contrasto dinamico e nitidezza. Box: formato colore Automatico."]),
    "bands-8": ("", ["Some bands in the sky are normal here: this file has 8 bits."],
                ["Qualche fascia nel cielo qui è normale: questo file ha 8 bit."]),
    "av1-film-grain-4k24": (
        "AV1, film grain · Grana",
        ["FILM GRAIN in letters made of moving sand: your player draws the grain, as AV1 requires.",
         "An even gray, or a pale shadow: the player skips it. No setting changes this."],
        ["FILM GRAIN in lettere di sabbia in movimento: il lettore disegna la grana, come vuole l'AV1.",
         "Grigio uniforme, o un'ombra debole: il lettore la salta. Nessuna impostazione lo cambia."]),

    # 4-motion
    "motion": ("", [FENCE[0], "For films turn it off: TruMotion (LG), Picture Clarity (Samsung), Motionflow (Sony)."],
               [FENCE[1], "Per i film spegnila: TruMotion (LG), Nitidezza schermo (Samsung), Motionflow (Sony)."]),
    "motion-60": ("", ["You read LOST FRAMES at the top: pictures are lost. Play it from the box's own memory.", FENCE[0]],
                  ["In alto leggi LOST FRAMES: si perdono immagini. Aprilo dalla memoria del box.", FENCE[1]]),
    "pan-23.976-long": (
        "Slow pan · Panoramica lenta · 23.976",
        ["One hitch every 40 seconds or so: the box rounds 23.976 to 24. Harmless: change nothing.",
         "Uneven, or two hitches a second: match the frame rate, on the box (Always) and in the player."],
        ["Uno scatto ogni 40 secondi circa: il box arrotonda 23,976 a 24. È innocuo: non cambiare niente.",
         "Passi che zoppicano, o due scatti al secondo: adatta la frequenza, sul box (Sempre) e nel lettore."]),
    "fault-1": (
        "1 of 5 · Uneven steps · Passi che zoppicano   (60 Hz)",
        ["24 pictures in 60 Hz: 50 and 33 thousandths of a second in turn. Looks regular? Your TV repairs it.",
         "Is pan-24 like this? Match the frame rate, on the box (Always) and in the player."],
        ["24 immagini in 60 Hz: 50 e 33 millesimi di secondo a turno. Qui è regolare? La TV lo ripara.",
         "pan-24 è così? Adatta la frequenza, sul box (Sempre) e nel lettore."]),
    "fault-2": (
        "2 of 5 · 25 in 60 Hz · Serie europee a 25   (60 Hz)",
        ["European series at 25 in 60 Hz: a small jolt five times a second. TVs rarely repair it.",
         "Is pan-25 like this? Match the frame rate on the box and in the player, or set 50 Hz by hand."],
        ["Serie europee a 25 in 60 Hz: una piccola scossa cinque volte al secondo.",
         "pan-25 è così? Adatta la frequenza sul box e nel lettore, o imposta 50 Hz a mano."]),
    "fault-3": (
        "3 of 5 · Smoothed · Interpolato   (60 Hz)",
        ["Invented pictures between the real ones: good for sport, not the look of film.",
         "Is pan-24 like this? Turn off TruMotion, Picture Clarity, Motionflow or Motion Clarity."],
        ["Immagini inventate fra quelle vere: bene per lo sport, non è l'aspetto del cinema.",
         "pan-24 è così? Spegni TruMotion, Nitidezza schermo, Motionflow o Motion Clarity."]),
    "fault-4": (
        "4 of 5 · Blended · Immagini fuse   (60 Hz)",
        ["Two pictures mixed into one: upright edges look double while they move.",
         "Is pan-24 like this? Match the frame rate on the box and in the player, or try another player."],
        ["Due immagini mescolate in una: i bordi verticali sembrano doppi.",
         "pan-24 è così? Adatta la frequenza sul box e nel lettore, o prova un altro lettore."]),
    "fault-5": (
        "5 of 5 · Lost pictures · Immagini perse   (60 Hz)",
        ["Even motion, then a jump once a second: the device does not keep up.",
         "Is pan-24 like this? Copy the file to the box's memory, close the other apps, restart."],
        ["Movimento regolare, poi un salto ogni secondo: l'apparecchio non sta al passo.",
         "pan-24 è così? Copia il file nella memoria del box, chiudi le altre app, riavvia."]),
    "sharp-motion-60": (
        "Sharpness in motion · Nitidezza in movimento",
        ["Read the moving words with LED Motion Clear, or black frame insertion, off and then on.",
         "On: sharper, but darker. For films keep it off: at 24 the edges become double."],
        ["Leggi le scritte in movimento con LED Motion Clear, o fotogrammi neri, spento e poi acceso.",
         "Acceso: più nitido, ma più scuro. Per i film tienilo spento: a 24 i bordi diventano doppi."]),

    # 5-processing
    "detail": (
        "",
        ["Super resolution (SR, AI-SR) off, then on. Sharper letters: good.",
         "Outlines around them, or lines that the 2160p file lacks: lower it, or turn it off."],
        ["Super risoluzione (SR, AI-SR) spenta, poi accesa. Lettere più nitide: bene.",
         "Aloni intorno, o righe che il file a 2160p non ha: abbassala, o spegnila."]),

    # 6-sound
    "pcm": (
        "",
        ["PCM needs no decoding: the soundbar or receiver shows PCM or Multi.",
         "Only left and right play: normal with plain ARC, it takes eARC. On the box, surround on Automatic."],
        ["Il PCM non va decodificato: la soundbar o il sintoamplificatore mostra PCM o Multi.",
         "Solo sinistra e destra: normale con l'ARC, serve l'eARC. Sul box, audio surround su Automatico."]),
    "pcm-stereo": (
        "",
        ["PCM stereo: the soundbar or receiver shows PCM. Left and right play in turn.",
         "They are swapped: swap the two speaker cables. No sound: check the sound output of the TV."],
        ["PCM stereo: la soundbar o il sintoamplificatore mostra PCM. Sinistra e destra suonano a turno.",
         "Sono scambiate: inverti i cavi dei due diffusori. Nessun suono: controlla l'uscita audio della TV."]),
    "always-pcm": (
        "",
        ["The player always decodes this format: PCM on the soundbar's display is right.", "No sound: this format is not supported."],
        ["Questo formato lo decodifica sempre il lettore: PCM sul display della soundbar è giusto.", "Nessun suono: il formato non è supportato."]),
    "often-pcm": (  # {0}: what the display shows
        "",
        ["If the format arrives untouched, the display shows {0}.",
         "PCM: the player decodes it, normal on many boxes. No sound: not supported."],
        ["Se il formato arriva intatto, il display mostra {0}.",
         "PCM: lo decodifica il lettore, normale su molti box. Nessun suono: non è supportato."]),
    "passed-on": (
        "",
        ["If the format arrives untouched, the display shows {0}.",
         "PCM: choose Pass through or Auto for the sound output. No sound: not supported."],
        ["Se il formato arriva intatto, il display mostra {0}.",
         "PCM: scegli Passthrough o Auto nell'uscita audio. Nessun suono: non è supportato."]),
    "bass-steps": (
        "Bass, step by step · Bassi, gradino per gradino",
        ["All equally strong in the file. At the bottom they fade out: it is normal.",
         "One missing in the middle: move the subwoofer. One that booms: take it out of the corner."],
        ["Nel file hanno tutti la stessa forza. In fondo svaniscono: è normale.",
         "Ne manca uno in mezzo: sposta il subwoofer. Uno rimbomba: allontana il subwoofer dall'angolo."]),
    "lip-sync": (
        "Lip sync · Sincronia audio e video: {0}",
        ["Flash and click come together. Read where the needle is when you hear the click.",
         "Left of 0: raise the audio delay. Right: lower it, or turn off the sound effects."],
        ["Lampo e clic arrivano insieme. Leggi dov'è la lancetta quando senti il clic.",
         "A sinistra dello 0: aumenta il ritardo audio. A destra: riducilo, o spegni gli effetti audio."]),
    "heavy": (
        "Heavy 4K clip, {0} Mbps · Filmato 4K pesante, {0} Mbps",
        ["The blocks run smoothly: your device keeps up with this much data.",
         "They stop or jerk: the chip, the USB stick or the network is too slow. Try the lighter file."],
        ["I blocchi scorrono fluidi: il tuo apparecchio regge questa quantità di dati.",
         "Si fermano o vanno a scatti: chip, chiavetta o rete troppo lenti. Prova il file più leggero."]),
}
TEXTS["hdr10-says-10000-nits"] = ("HDR10: the file says 10,000 nits · Il file dichiara 10.000 nit",) + TEXTS["hdr10-says-1000-nits"][1:]
