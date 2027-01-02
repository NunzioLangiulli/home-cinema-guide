# File di prova

> Video fatti da noi per controllare TV, box e soundbar: HDR, 4K, movimento, nero, audio. Aprili sulla TV e tieni aperte queste pagine sul telefono o sul computer: spiegano che cosa vedi, perché, e che cosa cambiare. Le etichette sono spiegate nella [pagina iniziale](../README.md#etichette-di-affidabilità).

## Che cosa fare

1. **[Scarica lo ZIP](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)**, estrai i file e [copia la cartella sulla TV o sul box](tests/get-the-files.md).
2. **Sulla TV,** comincia dalla cartella `0-start-here` e vai in ordine.
3. **Sul telefono,** inquadra il codice QR del video. Apre la spiegazione proprio di quella prova.

**Non hai il telefono a portata di mano?** Ogni video ha il suo numero in alto a sinistra: *0.4* è il file 04 della cartella 0. Cerca lo stesso numero in queste pagine.

| Cartella sulla TV | Pagina da tenere aperta | Aprila se vuoi sapere |
|---|---|---|
| `0-start-here` | **[0 · Impostazioni in dieci passi](tests/0-start-here.md)** | Le impostazioni principali sono giuste? Circa mezz'ora: a quasi tutti basta questa |
| `1-basics` | [1 · Nero, bianco e nitidezza](tests/1-basics.md) | Posso regolare nero, bianco e nitidezza con più precisione? |
| `2-hdr` | [2 · HDR](tests/2-hdr.md) | HDR10, HDR10+, Dolby Vision e HLG funzionano davvero? Arrivano 10 bit? |
| `3-codecs` | [3 · Codec video](tests/3-codecs.md) | Quali file sa leggere la mia TV o il mio box? |
| `4-motion` | [4 · Movimento](tests/4-motion.md) | Perché i film vanno a scatti, e come si risolve? |
| `5-processing` | [5 · Elaborazione dell'immagine](tests/5-processing.md) | Che cosa fanno all'immagine l'upscaling e le funzioni IA? |
| `6-sound` | [6 · Audio](tests/6-sound.md) | Quali formati audio arrivano, e il suono va a tempo con l'immagine? |

Anche: [Copiare e riprodurre i file](tests/get-the-files.md) · [Atmos e altri filmati](tests/other-clips.md)

## Come leggere un video

Tutti i video sono fatti allo stesso modo. Le parole a sinistra dicono a che cosa serve ogni riga:

| Parola sullo schermo | Che cosa ti dice |
|---|---|
| **LOOK** o **LISTEN** | Dove guardare, o che cosa ascoltare |
| **GOOD** | Che cosa trovi se va tutto bene |
| **IF NOT** | Altrimenti, che cosa cambiare per primo. L'elenco completo è nella pagina |
| **NORMAL** | Qualcosa che sembra sbagliato ma non lo è |
| **MEANS** | Che cosa dice della TV la tua risposta |
| **TRY** | Un'impostazione da spegnere e accendere mentre guardi |
| **SEE**, **SAME?** | Solo in 4.8: che cosa mostra l'esempio, e che cosa fare se nei tuoi film vedi lo stesso difetto |

I video sono solo in inglese, per tenere grandi le scritte. Queste pagine dicono le stesse cose, e di più, in italiano e in inglese.

## TV o box

**Apri i file con quello che usi per i film.** La presa USB della TV prova solo la TV. Un box prova insieme il box, il cavo e la TV.

Se con il box una prova non riesce, apri lo stesso file con il lettore interno della TV:

- **Lì funziona:** il difetto è nel box, nel cavo, nella porta HDMI o nell'app del lettore.
- **Non va nemmeno lì:** la TV non ne è capace, o una sua impostazione è sbagliata.

Dove si trova ogni impostazione: [TV o box](../settings/tv-or-box.md).

## Scritte nascoste

Alcuni video nascondono scritte che compaiono solo quando un formato viene decodificato davvero, o solo quando qualcosa non va. Così non devi fidarti di un logo. L'unica eccezione è 0.2: lì servono tutte e due le cose, *HDR ON* e il logo.

| Prova | Se funziona | Se non funziona |
|---|---|---|
| [0.2](tests/0-start-here.md#t0-2) HDR | *HDR ON* | *NOT HDR* |
| [0.3](tests/0-start-here.md#t0-3) Ogni pixel del 4K | *4K OK* | *NOT 4K* |
| [2.2](tests/2-hdr.md#t2-2) 10 bit | *10 BITS*, due volte | *10 BITS*, una volta |
| [2.5](tests/2-hdr.md#t2-5) HDR10+ ❓ | *HDR10+ OK* si accende per 3 secondi, ogni 6 | Niente |
| [2.7](tests/2-hdr.md#t2-7) Dolby Vision 8.1 | *DOLBY VISION OK*, in verde | *HDR10 ONLY* |
| [2.9](tests/2-hdr.md#t2-9) Dolby Vision 5 | *DOLBY VISION OK*, e colori naturali | Colori viola e verdi |

⚠️ **Dal divano, non con il naso sullo schermo.** *NOT HDR* e *NOT 4K* si nascondono in una trama di puntini che l'occhio deve fondere. Una traccia debole è normale. Contano solo se le leggi facilmente.

## Quanto fidarsi

❓ **Non ancora controllati uno per uno su una TV vera.** Li abbiamo controllati tutti su un computer: formato, livelli di luce, metadati, canali. Se un file si comporta male sulla tua TV, [scrivici](../CONTRIBUTING.md) il modello e il numero della prova.

Puoi usarli e condividerli liberamente (CC BY-SA 4.0). Abbiamo calcolato noi ogni immagine e ogni suono; niente è preso da film.

## I tuoi risultati

I risultati cambiano con gli aggiornamenti, quindi scrivili con la data.

| | TV, lettore interno | Box | La soundbar mostra |
|---|---|---|---|
| HDR10 · HDR10+ · Dolby Vision 8.1 · Dolby Vision 5 · HLG | | | – |
| HEVC 60 · VP9 · AV1 · AV1 HDR10 · VVC | | | – |
| Dolby Digital · Dolby Digital Plus · TrueHD · DTS | | | |
| Atmos · DTS-HD MA · DTS:X | | | |

<details markdown="1">
<summary>Per esperti: come sono fatti i file</summary>

- **Tutto viene da un solo script**, [build_test_pack.py](https://github.com/NunzioLangiulli/home-cinema-guide/blob/main/tools/build_test_pack.py): immagini calcolate dalle formule di BT.709, BT.2020 e BT.2100, e codificate con ffmpeg e con gli strumenti liberi [dovi_tool](https://github.com/quietvoid/dovi_tool) e [dcaxll](https://github.com/tinof/NuvioTV-Fork).
- ⚠️ I codificatori TrueHD e DTS di ffmpeg sono dichiarati *sperimentali*. Su un computer i file si decodificano correttamente, e il TrueHD torna identico bit per bit. Se un sintoamplificatore li rifiuta, prova un filmato dell'elenco di Kodi prima di dargli la colpa.
- **Le scritte nascoste** usano differenze che solo il percorso giusto conserva: una curva, un bit, un pixel, un fotogramma su due. Come funziona ognuna è scritto nella voce della sua prova.
- **Codici QR:** versione 4, correzione degli errori M, luminosi quanto il testo accanto e non di più, per non disturbare le prove al buio. Ognuno contiene solo l'indirizzo di questo sito e il numero della prova.
- **Immagini in queste pagine:** prese dai file finiti. Dove ce ne sono due, quella sotto è calcolata: l'aspetto del file quando qualcosa va storto.
- **Marchi:** Dolby, Dolby Vision, Dolby Atmos, DTS, DTS:X e HDR10+ appartengono ai rispettivi titolari, che non hanno creato né approvato questi file.

</details>
