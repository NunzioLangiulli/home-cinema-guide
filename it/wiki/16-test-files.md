# File di prova per TV, box e soundbar

> Un solo ZIP con tutti i nostri video di prova: HDR10, HDR10+, Dolby Vision, HLG, codec, movimento, upscaling e audio. Copialo sulla TV, apri un file e vedi subito se quel formato funziona davvero. Le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

1. **[Scarica il pacchetto di prova (ZIP)](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)** ed estrai i file.
2. **Metti la cartella sulla TV o sul box:** con una chiavetta USB o [via Wi-Fi](#come-mettere-i-file-sulla-tv-o-sul-box). La memoria interna del box è il posto migliore.
3. **Comincia dalla cartella `0-start-here`.** I suoi file sono i [dieci passi](#controlla-le-impostazioni-in-dieci-passi), già in ordine. Ogni video dice sullo schermo, in inglese e in italiano, che cosa guardare e che cosa cambiare.
4. **Prova sull'apparecchio con cui guardi i film.** La presa USB della TV prova la TV. Un box prova insieme il box, il cavo e la TV.

Puoi usarli e condividerli liberamente (CC BY-SA 4.0). Abbiamo calcolato noi ogni immagine e ogni suono; niente è preso da film.

❓ **Non ancora controllati uno per uno su una TV vera.** Li abbiamo controllati tutti su un computer: formato, livelli di luce, metadati, canali. Se un file si comporta male sulla tua TV, [scrivici](../CONTRIBUTING.md) il modello e il nome del file.

## Come mettere i file sulla TV o sul box

| Modo | Adatto a | Come si fa |
|---|---|---|
| **Chiavetta USB** | Qualsiasi TV | Formattala in FAT32 (funziona quasi ovunque) o exFAT (apparecchi recenti). Copia la cartella, inserisci la chiavetta, apri il lettore multimediale |
| **LocalSend** | Google TV e box Android | App gratuita. Installala sul telefono o sul computer **e** sulla TV, sulla stessa rete Wi-Fi. Scegli *Invia › Cartella* (Send › Folder) e seleziona la TV |
| **Rete** | TV e box con Kodi o un lettore simile | Condividi la cartella da un computer e aprila nel lettore |
| **Link** | Box con un browser o con l'app *Downloader* | Scrivi l'indirizzo di un singolo file |

**Perché la memoria interna è meglio.** Una chiavetta lenta può far andare a scatti un video, e daresti la colpa al codec. ✅ LocalSend salva nella memoria interna della TV, anche quando è collegato un disco ([LocalSend, richiesta 1299](https://github.com/localsend/localsend/issues/1299)). Il pacchetto pesa circa 225 MB da scaricare e 337 MB dopo l'estrazione.

❓ Sulle TV LG e Samsung non abbiamo trovato un modo ufficiale di copiare video nella memoria interna. Lì usa una chiavetta: i nostri file sono piccoli, e quasi tutte sono abbastanza veloci.

⚠️ **Non mandare i file con WhatsApp, come foto su Telegram o tramite un sito di video.** Li comprimono di nuovo e tolgono l'HDR. Non va bene nemmeno la duplicazione dello schermo.

### Quale lettore usare

Il lettore conta quanto la TV.

- **Hai fretta e usi un box Google TV?** Usa Just Player per i dieci passi, con *Corrispondenza automatica della frequenza dei fotogrammi* e la ripetizione attive. Usa Kodi per i formati audio. 💬
- **Il lettore multimediale della TV** è quello giusto per i formati della TV.
- **Su un box Android, Kodi** è un buon inizio: decodifica in hardware, inoltra l'audio ed è gratuito. Attiva *Consenti passaggio senza conversione* (Allow passthrough) e i formati della tua soundbar ([impostazioni](15-audio-formats.md#quando-il-formato-non-arriva)), e *Regola la frequenza di aggiornamento dello schermo* (Adjust display refresh rate) per i file del movimento: *All'avvio / arresto*.
- **VLC** apre quasi tutto, ma spesso decodifica da solo. Un file che funziona in VLC può comunque non essere supportato dall'apparecchio. 💬
- **Just Player** è un piccolo lettore gratuito per box Android. Resta aperto quando un video finisce, e poi propone il file successivo della cartella.
- **Netflix, YouTube e le altre app** hanno un lettore proprio. Se un formato funziona qui, la TV lo sa leggere; l'app deve comunque offrirlo.

### Mettiti comodo

Ogni video dura abbastanza da leggerlo e cambiare un'impostazione: da uno a tre minuti dove c'è qualcosa da regolare, da mezzo minuto a un minuto dove basta guardare o ascoltare. Quattro abitudini ti evitano di farli ripartire:

- **Per le impostazioni della TV usa il telecomando della TV:** il menu si apre sopra il video. Per quelle del box devi uscire dal video e farlo ripartire.
- **Metti in pausa solo le immagini ferme:** *sdr-no-badge*, *hdr10-levels*, *pixel-exact*, *black-words*, *white-words*, *detail*. Negli altri la prova è il cambiamento o il movimento. ❓ Su alcuni apparecchi i comandi coprono il testo, o parte il salvaschermo: allora fai ripetere il video.
- **Fai ripetere il video.** Quasi tutti si ricongiungono, quindi la ripartenza si nota appena.
- **Aspetta l'immagine.** Quando cambia il formato, la TV può restare nera per qualche secondo. I video mostrano tutto dalla prima immagine all'ultima, quindi perdi poco.

| Lettore | Ripetizione | Quando un video finisce | Conviene attivare |
|---|---|---|---|
| **[Just Player](https://github.com/moneytoo/Player)** | Tieni premuto l'ingranaggio per aprire le impostazioni, attiva *Attiva/diattiva la ripetizione* (scritto così nell'app), riavvia l'app: compare il pulsante per ripetere | Resta aperto | *Corrispondenza automatica della frequenza dei fotogrammi* (Auto frame rate matching): all'inizio è spenta |
| **[VLC](https://docs.videolan.me/vlc-user/android/3.X/en/video/video_player.html)** | *Ripeti*, nelle opzioni del lettore | Torna all'elenco ❓ | – |
| **Kodi** | Nella finestra della playlist, non fra i pulsanti del video | Torna all'elenco | *Ritardo dopo cambio frequenza di aggiornamento*, circa 5 secondi, se l'inizio è sempre nero (livello delle impostazioni *Avanzato* o *Esperto*) |

❓ Lo abbiamo letto nei documenti e nel codice dei tre lettori; non lo abbiamo provato su una TV.

## Controlla le impostazioni in dieci passi

Prima scegli la modalità immagine che usi per i film, e abbassa le luci. Poi apri i file della cartella `0-start-here` dal primo all'ultimo: ogni passo si appoggia ai precedenti. Calcola circa mezz'ora.

| | Apri | Va bene se | Altrimenti, sul box | Altrimenti, sulla TV |
|---|---|---|---|---|
| 1 | [sdr-no-badge](../../assets/test-pack/0-start-here/01-sdr-no-badge.mp4) | Nessun logo HDR o Dolby Vision | Attiva *Adatta ai contenuti* (intervallo dinamico) | Spegni *da SDR a HDR* |
| 2 | [hdr10-levels](../../assets/test-pack/0-start-here/02-hdr10-levels.mp4) | Compare il logo HDR | Permetti i formati HDR | [Formato HDMI avanzato](../settings/settings-explained.md#formato-hdmi-avanzato) attivo, per quella presa (*HDMI ULTRA HD Deep Colour* su LG) |
| 3 | [pixel-exact-2160p](../../assets/test-pack/0-start-here/03-pixel-exact-2160p.mp4) | Dal divano, un grigio uniforme | Uscita a 2160p | *Adatta allo schermo* (Just Scan; *Solo ricerca* sulle LG del 2020); abbassa la *Nitidezza* |
| 4 | [black-words](../../assets/test-pack/0-start-here/04-black-words.mp4) | Al buio leggi *4 %*, e se possibile *2 %*, ma non *BLACK TOO HIGH* | Formato colore su automatico | Mancano tutte, o l'immagine è slavata: prima [nero HDMI](../settings/settings-explained.md#livello-del-nero-hdmi-range) su Auto. Poi il [livello del nero](../settings/settings-explained.md#luminosità-livello-del-nero) |
| 5 | [white-words](../../assets/test-pack/0-start-here/05-white-words.mp4) | Leggi tutte e tre le percentuali | – | Abbassa il [Contrasto](../settings/settings-explained.md#contrasto) |
| 6 | [pan-24](../../assets/test-pack/0-start-here/06a-pan-24.mp4) · [pan-25](../../assets/test-pack/0-start-here/06b-pan-25.mp4) | Piccoli passi, tutti uguali | *Adatta alla frequenza fotogrammi dei contenuti* su *Sempre*, **e** nel lettore: *Corrispondenza automatica della frequenza dei fotogrammi* in Just Player, *Regola la frequenza di aggiornamento dello schermo* in Kodi | *Cinema reale* o *Film mode* acceso, [motion smoothing](../settings/settings-explained.md#motion-smoothing-fluidità-artificiale) spento |
| 7 | [noise-reduction-24](../../assets/test-pack/0-start-here/07-noise-reduction-24.mp4) | Da vicino leggi *SOFT* e *STRONG* | Funzioni IA per l'immagine spente, se il box le ha | *Riduzione del rumore* e *riduzione del rumore MPEG* spente |
| 8 | [constant-center](../../assets/test-pack/0-start-here/08-constant-center.mp4) | Il centro non cambia mai | Funzioni IA per l'immagine spente, se il box le ha | [Miglioramenti dell'immagine](../settings/settings-explained.md#miglioramenti-dellimmagine) e sensore di luce spenti |
| 9 | [local-dimming-hdr](../../assets/test-pack/0-start-here/09-local-dimming-hdr.mp4) | *STARS* resta leggibile, con un alone piccolo intorno al quadrato | – | Prova i livelli del [Local dimming](../settings/settings-explained.md#local-dimming). Salta il passo se la tua TV non ce l'ha |
| 10 | [dolby-digital-plus-5.1](../../assets/test-pack/0-start-here/10a-dolby-digital-plus-5.1.mp4) · [quiet-and-loud](../../assets/test-pack/0-start-here/10b-quiet-and-loud.mp4) | Ogni diffusore suona quando si illumina sullo schermo; ogni gradino è più forte del precedente | *Audio surround* su automatico | [eARC o ARC](06-audio.md#hdmi-arc-earc-o-cavo-ottico) attivo; *modalità notte* e *volume automatico* spenti |

- **Passo 4, TV LG del 2020:** la voce *Livello nero* è quella dell'HDMI. Il livello del nero è *Luminosità*.
- **Passo 4, *BLACK TOO HIGH* non compare mai, qualunque cosa fai?** Alcuni box tagliano il segnale sotto il nero. Abbassa il livello del nero finché *2 %* sparisce, poi torna indietro di uno scatto.
- **Passo 4, TV LCD:** al buio il nero sembra sempre un po' grigio. Dipende dal pannello, non da un'impostazione.
- **Al passo 6 zoppica ancora, ma la schermata informativa della TV dice 24 Hz?** Può essere il limite del pannello: non c'è altro da regolare.
- **Il passo 8 cambia ancora con tutto spento?** Probabilmente è la TV che regola da sola la potenza o la retroilluminazione. 💬 Può non esserci altro da impostare.
- **Passo 10, solo gli altoparlanti della TV:** tutto esce da due. È normale.
- **Poi ripeti per l'HDR.** La TV tiene impostazioni separate per l'HDR. Riapri *hdr10-levels* e, mentre è sullo schermo, spegni anche lì motion smoothing, riduzione del rumore e miglioramenti dell'immagine. Lascia luminosità e contrasto come sono.

**Usi un box?** Fai tutti e dieci i passi attraverso il box, poi guarda [che cosa aspettarti](../settings/players.md#che-cosa-sa-leggere-un-google-tv-streamer).

## Le scritte che danno la risposta

Alcuni video nascondono scritte che compaiono solo quando un formato viene decodificato davvero, o solo quando qualcosa non va. Non serve fidarsi di un logo: leggi lo schermo.

| Scritta | File | Che cosa vuol dire |
|---|---|---|
| **DOLBY VISION OK**, verde | [dolby-vision-8.1-hidden-text](../../assets/test-pack/2-hdr/dolby-vision-8.1-hidden-text.mp4) · [dolby-vision-5-colors](../../assets/test-pack/2-hdr/dolby-vision-5-colors.mp4) | Il Dolby Vision viene decodificato davvero |
| **HDR10 ONLY**, bianca | [dolby-vision-8.1-hidden-text](../../assets/test-pack/2-hdr/dolby-vision-8.1-hidden-text.mp4) | Il file viene letto come HDR10, qualunque logo compaia |
| **HDR10+ OK**, si accende ogni 3 secondi | [hdr10plus-hidden-text](../../assets/test-pack/2-hdr/hdr10plus-hidden-text.mp4) | L'HDR10+ viene usato davvero |
| **NOT HDR** | [hdr10-hidden-text](../../assets/test-pack/2-hdr/hdr10-hidden-text.mp4) | Il file viene mostrato come video normale |
| **10** e **BIT**, al buio | [hdr10-hidden-text](../../assets/test-pack/2-hdr/hdr10-hidden-text.mp4) | Ugualmente deboli: arrivano tutti i 10 bit. Una netta e una assente: restano solo 8 bit |
| **FILM GRAIN**, in sabbia in movimento | [av1-film-grain-4k24](../../assets/test-pack/3-codecs/av1-film-grain-4k24.mp4) | Il lettore disegna la grana chiesta dall'AV1 |
| **LOST FRAMES** | [hevc-10bit-4k60](../../assets/test-pack/3-codecs/hevc-10bit-4k60.mp4) · [av1-10bit-4k60](../../assets/test-pack/3-codecs/av1-10bit-4k60.mp4) · [motion-60](../../assets/test-pack/4-motion/motion-60.mp4) | L'apparecchio perde immagini |
| **BLACK TOO HIGH** | [black-words](../../assets/test-pack/0-start-here/04-black-words.mp4) | Il livello del nero è troppo alto: il nero è grigio |
| **NOT 4K** | [pixel-exact-2160p](../../assets/test-pack/0-start-here/03-pixel-exact-2160p.mp4) | Qualcosa ridimensiona l'immagine o ne aumenta la nitidezza: uscita a 1080p, bordi tagliati, o *Nitidezza* troppo alta |

⚠️ **Dal divano, non con il naso sullo schermo.** *NOT HDR* e *NOT 4K* si nascondono in una trama di puntini che l'occhio deve fondere. Una traccia debole è normale. Contano solo se le leggi facilmente.

❓ **La meno sicura è quella dell'HDR10+.** Ogni produttore di TV può applicare la curva a modo suo. Se *HDR10+ OK* non si accende mai ma il logo HDR10+ c'è, apri anche il [file A/B](#file-hdr) prima di decidere.

**Dove le scritte nascoste non sono possibili:**

- **L'HLG** è fatto per vedersi bene anche sulle vecchie TV, quindi niente può distinguerle.
- **Il motion smoothing (MEMC)** è diverso su ogni TV. Ci abbiamo provato, e le scritte si rompevano invece di comparire. Usa la [staccionata](#file-del-movimento).
- **H.264, VP9 e VVC:** se il video parte, il codec funziona. Non c'è altro da scoprire.
- **L'audio** non può scrivere sullo schermo. La risposta è sul display della soundbar.

## File di base

Cartella `1-basics`: nero, bianco, nitidezza, grigi e proporzioni. Utili se vuoi andare oltre i dieci passi. Sono spiegati passo per passo in [Calibrazione](08-calibration.md#immagini-di-prova-per-nero-e-nitidezza).

Prima di fidarti, fai **quattro controlli**:

1. La modalità immagine è la stessa dei film.
2. Nell'immagine della nitidezza, la riga bianca esterna si vede su tutti e quattro i lati.
3. Nella stessa immagine, le righe da 1 pixel sono righe separate e non un grigio uniforme.
4. Nell'immagine del nero, le barre −2 e −1 compaiono quando alzi il livello del nero. Se non compaiono mai, usa la barra del 2 %.

## File HDR

Cartella `2-hdr`; *hdr10-levels* è in `0-start-here`. Tutti in 4K, 10 bit, 24 immagini al secondo.

| File | Funziona se | Non funziona se |
|---|---|---|
| [hdr10-levels](../../assets/test-pack/0-start-here/02-hdr10-levels.mp4) | Compare il logo HDR; al buio vedi le barre scure da 0,5 nit in su. Su un OLED anche quelle più scure | Nessun logo, immagine grigia e pallida |
| [hdr10-hidden-text](../../assets/test-pack/2-hdr/hdr10-hidden-text.mp4) | Il riquadro in alto è un grigio uniforme; *10* e *BIT* sono ugualmente deboli | Leggi bene *NOT HDR*; di *10* e *BIT* ce n'è una sola |
| [hdr10-says-1000-nits](../../assets/test-pack/2-hdr/hdr10-says-1000-nits.mp4) e [hdr10-says-10000-nits](../../assets/test-pack/2-hdr/hdr10-says-10000-nits.mp4) | *In nessun caso è un difetto.* Fotografali tutti e due con il telefono, con la stessa esposizione. Luminosità diversa: la TV usa l'etichetta HDR10. Uguale: la ignora | |
| [hdr10plus-hidden-text](../../assets/test-pack/2-hdr/hdr10plus-hidden-text.mp4) | *HDR10+ OK* si accende ogni 3 secondi | Lo schermo resta quasi nero |
| [hdr10plus-a-b](../../assets/test-pack/2-hdr/hdr10plus-a-b.mp4) | Logo HDR10+, e la luminosità salta quando cambia la lettera | Solo HDR10, e non si muove niente |
| [dolby-vision-8.1-hidden-text](../../assets/test-pack/2-hdr/dolby-vision-8.1-hidden-text.mp4) | *DOLBY VISION OK* in verde | *HDR10 ONLY* in bianco |
| [dolby-vision-8.1-a-b](../../assets/test-pack/2-hdr/dolby-vision-8.1-a-b.mp4) | Logo Dolby Vision, e la luminosità salta con la lettera | Logo HDR, e non si muove niente: lo legge come HDR10 |
| [dolby-vision-5-colors](../../assets/test-pack/2-hdr/dolby-vision-5-colors.mp4) | *DOLBY VISION OK* in verde; pelle, blu, verde, rosso, giallo, grigio, in quest'ordine | Nessuna scritta; viola, verde, marrone, violetto, rosa; è giusto solo il grigio |
| [hlg-levels](../../assets/test-pack/2-hdr/hlg-levels.mp4) | Logo HDR o HLG, gradini senza salti | Nessun logo, colori slavati |

**Come funzionano i file A/B.** Se la TV non supporta il formato, non salta niente: è normale. L'immagine non cambia mai. Cambiano solo gli appunti nascosti: la scena A chiede un'immagine normale, la scena B una molto più scura. Se vedi un salto, gli appunti vengono usati. Li abbiamo esagerati apposta, quindi non giudicare la bellezza dell'immagine.

⚠️ Una TV molto luminosa può avere poco da adattare, e il salto può essere piccolo. Una TV in *Dolby Vision Vivido* o con un proprio tone mapping dinamico può nasconderlo: usa la modalità cinema.

**La striscia chiara in *hdr10-levels*.** Le barre che si confondono con la striscia sono dettagli che la TV taglia. Se le vedi tutte, la TV comprime le alte luci invece di tagliarle ([tone mapping](04-hdr.md#tone-mapping)).

Che cosa sono i formati: [I formati HDR, uno per uno](12-hdr-formats.md).

## File dei codec

Cartella `3-codecs`. La stessa scena in ogni formato. I filmati durano da 25 secondi a un minuto, e si ripetono senza un salto visibile.

| File | Che cosa ti dice |
|---|---|
| [mpeg2-1080p25](../../assets/test-pack/3-codecs/mpeg2-1080p25.mpg) | Vecchie registrazioni TV e file dei DVD |
| [h264-1080p24](../../assets/test-pack/3-codecs/h264-1080p24.mp4) · [h264-4k24](../../assets/test-pack/3-codecs/h264-4k24.mp4) | Il primo deve funzionare ovunque |
| [hevc-8bit-4k24](../../assets/test-pack/3-codecs/hevc-8bit-4k24.mp4) · [hevc-10bit-4k24](../../assets/test-pack/3-codecs/hevc-10bit-4k24.mp4) | Necessari per il 4K HDR |
| [hevc-10bit-4k60](../../assets/test-pack/3-codecs/hevc-10bit-4k60.mp4) | L'HEVC più difficile che una TV 4K deve saper leggere. *LOST FRAMES* non deve leggersi |
| [vp9-4k30](../../assets/test-pack/3-codecs/vp9-4k30.webm) | YouTube in 4K |
| [av1-10bit-4k24](../../assets/test-pack/3-codecs/av1-10bit-4k24.mp4) · [av1-10bit-4k60](../../assets/test-pack/3-codecs/av1-10bit-4k60.mp4) | Netflix e YouTube sugli apparecchi recenti. Nel file a 60, *LOST FRAMES* non deve leggersi |
| [av1-film-grain-4k24](../../assets/test-pack/3-codecs/av1-film-grain-4k24.mp4) | Compare *FILM GRAIN*: la grana della pellicola viene disegnata |
| [av1-hdr10-4k24](../../assets/test-pack/3-codecs/av1-hdr10-4k24.mp4) | AV1 e HDR insieme |
| [vvc-4k24](../../assets/test-pack/3-codecs/vvc-4k24.mp4) | Il futuro: su quasi tutti gli apparecchi non parte, ed è normale |

**Funziona se** il video parte e il blocco bianco scorre fluido. **Fasce larghe nel cielo** in un file a 10 bit vogliono dire che da qualche parte restano solo 8 bit, o che le aggiunge l'elaborazione della TV. Nei file a 8 bit qualche fascia è normale.

⚠️ Questi filmati sono leggeri: disegni semplici richiedono pochi dati. Un apparecchio che li legge può comunque faticare con un disco 4K a 80 Mbps. Per quello ci sono i filmati pesanti.

### Filmati pesanti: l'apparecchio sta al passo?

**A che cosa servono.** Un video è un flusso di dati. Per un film in 4K Netflix chiede una linea da [15 Mbps](https://help.netflix.com/en/node/306); un disco 4K ne richiede spesso da 50 a 80 e oltre. 💬 Un chip debole, una chiavetta lenta o un Wi-Fi scarso possono leggere il primo e inciampare sul secondo. Apri il filmato: se i blocchi scorrono fluidi, il tuo apparecchio regge quella quantità di dati.

| Filmato, 20 secondi | Peso | Se scorre fluido |
|---|---|---|
| [HEVC 4K, 40 Mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/hevc-4k24-40mbps.mp4) | 96 MB | Lo streaming non è un problema, e nemmeno la maggior parte dei film in file |
| [HEVC 4K, 80 Mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/hevc-4k24-80mbps.mp4) | 206 MB | Regge anche la maggior parte dei dischi 4K |

Non sono nello ZIP, perché pesano troppo. Copiali accanto agli altri file. Falli ripetere. Per provare il Wi-Fi, aprili attraverso la rete per qualche minuto: un lettore mette in memoria i primi secondi. Per trovare il limite esatto, [Jellyfin](#filmati-fatti-da-altri) ha filmati a molti altri bitrate.

Che cosa sono i codec: [I codec video, uno per uno](13-video-codecs.md).

## File del movimento

Cartella `4-motion`; *pan-24* e *pan-25* sono in `0-start-here`.

**Panoramiche lente**, per i film: una strada al tramonto scorre lenta, come in un'inquadratura da film. Guarda i lampioni.

| File | Bene | Che cosa cambiare altrimenti |
|---|---|---|
| [pan-24](../../assets/test-pack/0-start-here/06a-pan-24.mp4) | Piccoli passi, tutti uguali. Si vedono, e il cinema è fatto così | Zoppica, o fa due piccoli scatti al secondo: *adattamento della frequenza* sul box; *Cinema reale* o *Film mode* sulla TV aiuta su alcuni modelli. Troppo fluido: spegni il motion smoothing |
| [pan-25](../../assets/test-pack/0-start-here/06b-pan-25.mp4) | Lo stesso, per serie europee e canali TV | Zoppica solo qui: il box manda 60 Hz. *Adattamento della frequenza*, o 50 Hz a mano |
| [pan-23.976-long](../../assets/test-pack/4-motion/pan-23.976-long.mp4) | Tre minuti alla velocità di molti film in streaming | Un solo scatto ogni 40 secondi circa è innocuo. Due al secondo indicano un segnale a 50 Hz: *adattamento della frequenza* |
| [faults-60](../../assets/test-pack/4-motion/faults-60.mp4) | *Qui non c'è niente da superare.* Cinque difetti, 30 secondi l'uno, con il rimedio sullo schermo: passi zoppicanti, 25 in 60, interpolato, immagini fuse, immagini perse | Il difetto che somiglia al tuo *pan-24* è il tuo |
| [sharp-motion-60](../../assets/test-pack/4-motion/sharp-motion-60.mp4) | Leggi le parole in movimento a 300 pixel al secondo | La sfocatura viene dallo schermo. *LED Motion Clear* o *Clear Motion* aiutano nello sport; per i film lasciali spenti |

⚠️ Apri *faults-60* e *sharp-motion-60* quando alla TV arrivano 60 Hz e con il motion smoothing spento. A 50 Hz perdono immagini per conto loro. Anche qui, un solo scatto ogni tanto è innocuo.

Tutti i modi di adattare i fotogrammi, con un grafico: [Tutti i modi di far entrare 24 immagini in una TV](02-frame-rate-and-motion.md#tutti-i-modi-di-far-entrare-24-immagini-in-una-tv).

**Sei velocità della stessa scena:** [23,976](../../assets/test-pack/4-motion/motion-23.976.mp4), [24](../../assets/test-pack/4-motion/motion-24.mp4), [25](../../assets/test-pack/4-motion/motion-25.mp4), [30](../../assets/test-pack/4-motion/motion-30.mp4), [50](../../assets/test-pack/4-motion/motion-50.mp4) e [60](../../assets/test-pack/4-motion/motion-60.mp4) immagini al secondo. In tutti, ogni cosa si muove alla stessa velocità.

| Guarda | Bene | Male |
|---|---|---|
| **Le caselle** sotto l'immagine, riprese al rallentatore con un telefono | Si accendono in ordine, ognuna per lo stesso tempo | Una viene saltata (un'immagine persa) o resta accesa di più (judder) |
| ***LOST FRAMES***, in alto nel file a 60 | Non riesci a leggerla | La leggi: si perdono immagini |
| **La staccionata** davanti alla striscia che scorre | Bordi puliti intorno ai pali | Bordi rotti o tremolanti: è acceso il [motion smoothing](14-picture-processing.md#memc-il-motion-smoothing) |
| **24 contro 60** | Il 24 è chiaramente meno fluido | Sembrano uguali: è acceso il motion smoothing |
| **La schermata informativa della TV** | Segue il file: 24, 50, 60 Hz | Sempre 60: attiva [l'adattamento della frequenza](../settings/settings-explained.md#adattare-fotogrammi-e-intervallo-dinamico) |

## File dell'elaborazione

Cartella `5-processing`.

| File | Che cosa fare |
|---|---|
| [540p](../../assets/test-pack/5-processing/detail-540p.mp4), [720p](../../assets/test-pack/5-processing/detail-720p.mp4), [1080p](../../assets/test-pack/5-processing/detail-1080p.mp4), [2160p](../../assets/test-pack/5-processing/detail-2160p.mp4) | Aprili con *Super Resolution* (*Ottima risoluzione* sulle LG del 2020) o *AI-SR* spento, poi acceso. Lettere più nitide sono un bene. Gli aloni, e le righe che il file a 2160p non ha, sono inventati |

**Hai fretta?** Apri solo il 1080p, spento e acceso, poi il 2160p come riferimento.

*pixel-exact-2160p* e *constant-center*, in `0-start-here`, sono i passi 3 e 8 di [Controlla le impostazioni](#controlla-le-impostazioni-in-dieci-passi).

Che cosa fanno le funzioni: [L'elaborazione dell'immagine](14-picture-processing.md).

## File delle impostazioni

*sdr-no-badge*, *black-words*, *white-words*, *noise-reduction-24* e *local-dimming-hdr* sono i passi 1, 4, 5, 7 e 9 di [Controlla le impostazioni](#controlla-le-impostazioni-in-dieci-passi), in `0-start-here`. Ognuno risponde a una sola domanda: questa impostazione è giusta?

❓ **Il local dimming esiste solo su alcune TV.** Senza, tutto lo schermo si schiarisce un po' al buio, qualunque cosa tu scelga: non c'è niente da regolare. Su un OLED l'alone non c'è proprio.

## File audio

Cartella `6-sound`; *dolby-digital-plus-5.1* e *quiet-and-loud* sono in `0-start-here`. Un rumore leggero esce da un diffusore per volta, mentre lo schermo mostra quale. Il giro si ripete, perché l'inizio può perdersi mentre la soundbar cambia formato.

| File | La soundbar o il sintoamplificatore dovrebbe mostrare |
|---|---|
| [pcm-2.0](../../assets/test-pack/6-sound/pcm-2.0.mkv) · [pcm-5.1](../../assets/test-pack/6-sound/pcm-5.1.mkv) · [pcm-7.1](../../assets/test-pack/6-sound/pcm-7.1.mkv) | PCM, o *Multi PCM* |
| [dolby-digital-5.1](../../assets/test-pack/6-sound/dolby-digital-5.1.mp4) | Dolby Digital |
| [dolby-digital-plus-5.1](../../assets/test-pack/0-start-here/10a-dolby-digital-plus-5.1.mp4) | Dolby Digital Plus, DD+ |
| [dolby-truehd-5.1](../../assets/test-pack/6-sound/dolby-truehd-5.1.mkv) | Dolby TrueHD |
| [dts-5.1](../../assets/test-pack/6-sound/dts-5.1.mkv) | DTS |
| [dts-hd-ma-5.1](../../assets/test-pack/6-sound/dts-hd-ma-5.1.mkv) | DTS-HD MA, o *DTS-HD Master*. Se mostra solo DTS, la parte senza perdita si ferma per strada |
| [aac-5.1](../../assets/test-pack/6-sound/aac-5.1.mp4) · [flac-5.1](../../assets/test-pack/6-sound/flac-5.1.mkv) | PCM: li decodifica il lettore, ed è giusto così |
| [lip-sync-pcm](../../assets/test-pack/6-sound/lip-sync-pcm.mkv) · [lip-sync-dolby-digital](../../assets/test-pack/6-sound/lip-sync-dolby-digital.mp4) | Lampo e clic insieme |
| [quiet-and-loud](../../assets/test-pack/0-start-here/10b-quiet-and-loud.mp4) | *Ascolta.* Prima dieci secondi per regolare il volume, poi otto gradini, a 6 dB l'uno dall'altro, due volte. Se gli ultimi sembrano uguali, è attiva la *modalità notte* o il *volume automatico* |
| [bass-steps](../../assets/test-pack/6-sound/bass-steps.mp4) | *Ascolta.* Dieci gradini da 200 a 25 Hz. In fondo svaniscono: è normale. Se ne manca uno in mezzo, sposta il subwoofer o cambia la frequenza di taglio |

**Come leggere il risultato:**

- **Compare il nome del formato:** il passthrough funziona.
- **Compare PCM e suonano tutti i diffusori:** decodifica la TV o il box. Va bene lo stesso, tranne che per Atmos e DTS:X.
- **Compare PCM e suonano solo sinistra e destra:** l'audio viene ridotto a stereo. Controlla l'impostazione di uscita, oppure [ARC ed eARC](06-audio.md#hdmi-arc-earc-o-cavo-ottico).
- **Silenzio:** il formato non è supportato. Su molte TV è normale per DTS e TrueHD. LG, per esempio, ha tolto il DTS dalle TV dal 2020 al 2022 e di nuovo dal 2025 ([dettagli](06-audio.md#hdmi-arc-earc-o-cavo-ottico)).
- **Suona il diffusore sbagliato:** due cavi sono scambiati, o la disposizione è impostata male.

⚠️ **Parti con il volume basso.** Un apparecchio che non riconosce un formato può riprodurlo come un rumore fortissimo.

**Sincronia labiale:** leggi dov'è la lancetta quando senti il clic. A destra dello zero il suono è in ritardo di quei millisecondi. Prova PCM e Dolby Digital separatamente, perché la decodifica richiede tempo.

Che cosa sono i formati: [I formati audio, uno per uno](15-audio-formats.md).

### Che cosa il pacchetto non può contenere

**Dolby Atmos e DTS:X.** I filmati buoni appartengono a Dolby e a DTS, che non permettono ad altri di distribuirli. Quindi ecco i link:

| Formato | Filmato | Come averlo |
|---|---|---|
| **Atmos** | [Voci che nominano ogni diffusore, 1080p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1920x1080p_25fps_h265_6ch_640kbps_ddp_joc.mp4) (32 MB) · [lo stesso in 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (32 MB) | Download diretto da Dolby |
| **Atmos, sincronia** | [Immagine e suono insieme, 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/AVSync_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (15 MB) | Download diretto da Dolby |
| **Atmos in TrueHD** | [Trailer di Dolby](https://www.demolandia.net/cinema/dolby-demo-trailers-hd.html): *Amaze*, *Audiosphere* | Scegli il filmato nella pagina di Demolandia |
| **DTS:X** | [Trailer di DTS](https://www.demolandia.net/cinema/dts-demo-trailers-hd.html): *DTS X Object Emulator* (101 MB), *DTS:X Out of the Box* | Scegli il filmato nella pagina di Demolandia |

⚠️ Dolby permette di usare i suoi filmati solo per le proprie prove, e non di passarli ad altri ([licenza](https://ott.dolby.com/spott_releases/eula.html)). Va bene anche un film in Atmos su Netflix o Apple TV.

**Non possiamo creare un Atmos nostro?** ⚠️ Programmi gratuiti sanno scriverlo, ma gli apparecchi possono rifiutarlo. Il vero Atmos in Dolby Digital Plus contiene una specie di firma, fatta con una chiave segreta. Senza firma, l'autore di uno di questi programmi ha ottenuto il silenzio da un iPhone ([JOCForge](https://github.com/chyinan/JOCForge)), e l'autore di un altro avverte che i decoder di Dolby riproducono gli oggetti solo con quella firma ([ICL Forge](https://github.com/iainchesworthlabs/iclforge)). Una prova che fallisce su una soundbar sana è peggio di nessuna prova.

## Filmati fatti da altri

Queste sono le raccolte più usate per questo tipo di prove. ✅ Link controllati il 1 gennaio 2027. Non abbiamo provato tutti i file che contengono.

| Raccolta | Che cosa contiene | Note |
|---|---|---|
| [Kodi samples](https://kodi.wiki/view/Samples) | Quasi tutto: Atmos, TrueHD 7.1, DTS-HD MA e HRA, DTS:X, HDR10+, Dolby Vision, VC-1, 3D | L'elenco di riferimento. I file sono su Mega e Google Drive, raccolti dagli utenti; alcuni vengono da dischi |
| [Jellyfin test videos](https://repo.jellyfin.org/test-videos/) | H.264, HEVC, AV1, HDR10, HLG, Dolby Vision 5 e 8.1, da 3 Mbps fino a un 4K pesantissimo | I migliori per provare **quanti dati** regge un apparecchio. Licenza libera (CC BY-SA 4.0) |
| [Demolandia](https://www.demolandia.net/cinema.html) | I trailer di Dolby, DTS e THX mostrati nei cinema e nei negozi; [video 4K](https://www.demolandia.net/4k-video-test.html) dei produttori di TV | Di proprietà dei rispettivi titolari |
| [FF Pictures](https://ff.de/hdr10plus-metadata-test/) | Un minuto di HDR10+ con appunti esagerati | La stessa idea del nostro file A/B, con immagini reali |
| [Netflix Open Content](https://opencontent.netflix.com/) | Cortometraggi in HDR, Dolby Vision e Atmos, in qualità da studio | Licenza libera (CC BY 4.0). File molto grandi, per esperti |
| [Trinnov trailers](https://hub.trinnov.com/trailers) | Trailer in Atmos, DTS:X e Auro-3D | Di un produttore di processori per il cinema |
| [The Digital Theater](https://thedigitaltheater.com/) | Trailer in Atmos, DTS:X e IMAX | Gestito da appassionati |

**Per ogni formato che manca nel nostro pacchetto:**

| Formato | Dove | Che cosa deve comparire |
|---|---|---|
| **Atmos in Dolby Digital Plus** | I filmati di Dolby [qui sopra](#che-cosa-il-pacchetto-non-può-contenere); Kodi samples, sezione sull'Atmos (*EAC3-JOC*) | *Dolby Atmos* |
| **Atmos in TrueHD** | Kodi samples o Demolandia (*Amaze*, *Audiosphere*) | *Dolby Atmos* o *Atmos/TrueHD* |
| **DTS-HD Master Audio, 7.1** | Kodi samples (*channel check*) | *DTS-HD MA* o *DTS-HD Master* |
| **DTS-HD High Resolution** | Kodi samples | *DTS-HD HRA* o *DTS-HD Hi Res* |
| **DTS:X** | Demolandia o Kodi samples (*object emulator*) | *DTS:X* |

## Tieni un registro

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
- **Livelli HDR10:** PQ, BT.2020, limited range. Barre a 0,05, 0,1, 0,2, 0,5, 1, 2, 5 e 10 nit; da 200 a 3.000 nit su una striscia da 4.000; colori primari di BT.709, P3 e BT.2020. Etichetta del master: 4.000 nit.
- **HDR10+:** profilo B, schermo di destinazione da 400 nit, una serie di dati per ogni immagine. La curva della scena A segue l'originale fino a metà e poi si piega; quella della scena B parte circa cinque volte più in basso.
- **Dolby Vision 8.1:** content mapping 2.9, base HDR10. La scena A ha trim neutri e dichiara un picco di 1.000 nit. La scena B ne dichiara 4.000 e contiene un trim scuro di livello 2 per schermi da 100, 600, 1.000 e 2.000 nit. Una TV che legge solo uno dei due cambia comunque.
- **Dolby Vision 5:** l'immagine è convertita in IPT-PQ-C2 con le matrici trovate nei metadati di un file di prova di Jellyfin, e usa una copia di quei metadati con i nostri livelli di luce. Controllato con il decoder libplacebo: riquadri e grigi tornano come previsto.
- **Scritte nascoste, Dolby Vision.** I metadati contengono una curva per la luce e due per i colori, che ogni decoder applica prima di tutto il resto ([ETSI GS CCM 001](https://www.etsi.org/deliver/etsi_gs/CCM/001_099/001/01.01.01_60/gs_CCM001v010101p.pdf)). Le nostre spostano altrove pochi codici: le lettere verdi distano 2 codici dallo sfondo (su 1.023) finché la curva non le porta a 560; quelle bianche, a 600, finiscono sullo sfondo. Il video è salvato senza perdita, perché un solo codice di errore rovinerebbe il trucco.
- **Scritte nascoste, HDR10+.** Lettere da 0,2 nit sul nero. Una scena su due contiene una curva che solleva i 2,4 nit più scuri. Con la formula di [SMPTE ST 2094-40](https://pub.smpte.org/latest/st2094-40/st2094-40-2020.pdf), come è scritta in libplacebo, le lettere arrivano a 15-26 nit su schermi da 300 a 3.000 nit.
- **Scritte nascoste, HDR10.** *NOT HDR*: lettere da 50 nit su una scacchiera di 0 e 100. Con la curva PQ le due parti danno la stessa luce; con il gamma 2.4 le lettere sono più luminose del 42 %. *10 BIT*: codici 448 e 451, e 446 e 449. Tagliare due bit cancella la prima coppia, arrotondare cancella la seconda.
- **Scritte nascoste, 60 immagini al secondo.** Le lettere prendono a turno due colori opposti, con la stessa luminosità: 60 volte al secondo l'occhio vede grigio. Se si perde un'immagine su due, resta un solo colore.
- **Grana della pellicola.** La ricetta dell'AV1 dà molta grana a una sola sfumatura di grigio, quella delle lettere, e nessuna allo sfondo, più scuro di meno dell'1 %.
- **Pixel per pixel.** Una scacchiera di pixel singoli al 20 % e al 75 % del segnale, e lettere nell'unico grigio con la stessa luce media. Ogni ridimensionamento fa la media dei segnali invece che della luce, e la scacchiera diventa più scura delle lettere.
- **Panoramiche.** 288 pixel al secondo su un'immagine larga 1.920: 12 pixel per ogni immagine a 24. Ognuna è sfocata come in una cinepresa con l'otturatore a 180°. Misurato nel file finito: ogni passo di *pan-24* è di 12 pixel.
- **Difetti.** Tutti e cinque sono disegnati in un file a 60 Hz, così non dipendono dal box; la modalità film o l'interpolazione della TV possono comunque cambiarli. Misurato: le immagini restano 3 e 2 fotogrammi nel difetto 1; 3, 2, 3, 2 e 2 nel difetto 2; il terzo si muove a ogni fotogramma; l'ultimo salta di due passi una volta al secondo.
- **Scritte nel nero e nel bianco.** Codici 20 e 25 sul nero 16, cioè il 2 % e il 4 % del segnale, e l'avviso al codice 5, sotto il nero, dove una TV ben regolata non mostra niente. Codici 217, 224 e 231 sul bianco 235.
- **Riduzione del rumore.** Le lettere hanno la stessa media dello sfondo; cambia solo la grana, con una variazione di 5 e 10 codici. Un filtro antirumore forte (*nlmeans* di ffmpeg con s=3, p=5, r=9) riduce quella di *SOFT* a 1,3 e quella di *STRONG* a 6,6; uno leggero (*hqdn3d*) porta *SOFT* a 3,8. Per questo conviene confrontare con la funzione spenta e accesa.
- **Piano e forte:** rumore da −60 a −18 dBFS. **Bassi:** bande strette di rumore, tutte entro 2 dB da −20 dBFS.
- **DTS-HD Master Audio:** nucleo di ffmpeg a 1.509 kbps, parte senza perdita di dcaxll. Decodificati con ffmpeg, tutti i 1.728.000 campioni dei sei canali sono identici all'originale.
- **Filmati pesanti:** rumore fine, che non si può comprimere, a una quantità di dati costante. Un secondo ripetuto venti volte: misurati 38,6 e 82,5 Mbps.
- **HLG:** percentuali del segnale da 2 a 100.
- **Audio:** rumore rosa da 500 a 2.000 Hz a −20 dBFS, da 35 a 80 Hz per il canale del subwoofer; 48 kHz; PCM a 16 bit, perché qui la prova sono i canali. Il codificatore DTS di ffmpeg indebolisce il canale del subwoofer, quindi lì lo abbiamo alzato di 6,5 dB; dopo la decodifica è entro 2 dB dagli altri file da 35 a 65 Hz. Dolby Digital a 640 kbps, Dolby Digital Plus a 768, DTS a 1.509.
- ⚠️ I codificatori TrueHD e DTS di ffmpeg sono definiti *sperimentali*. I file si decodificano correttamente su un computer, e il TrueHD torna identico bit per bit. Se un sintoamplificatore li rifiuta, prova un filmato dell'elenco di Kodi prima di dare la colpa al sintoamplificatore.
- **Marchi:** Dolby, Dolby Vision, Dolby Atmos, DTS, DTS:X e HDR10+ appartengono ai rispettivi titolari, che non hanno creato né approvato questi file.

</details>
