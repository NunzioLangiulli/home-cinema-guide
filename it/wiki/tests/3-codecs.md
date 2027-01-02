# 3 · Prove dei codec

> Tieni aperta questa pagina mentre guardi i video della cartella `3-codecs`. Ti dice quali tipi di video sa leggere la tua TV o il tuo box, e quanto bene. Le etichette sono spiegate nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. Apri i file con **il lettore che usi per i film**. Un altro lettore sullo stesso box può dare un altro risultato.
2. Comincia da quelli che ti servono: 3.5 e 3.6 per i film in 4K su file, 3.7 per YouTube, 3.8 e 3.9 per lo streaming di oggi.
3. Se uno non va, provalo con un secondo lettore prima di dare la colpa alla TV o al box.

| Prova | La domanda |
|---|---|
| [3.1](#t3-1) | Vecchie registrazioni TV e file dei DVD? |
| [3.2](#t3-2) · [3.3](#t3-3) | Il video più comune, in HD e in 4K? |
| [3.4](#t3-4) · [3.5](#t3-5) | Il video dei film in 4K, a 8 e 10 bit? |
| [3.6](#t3-6) | Lo stesso a 60 fotogrammi al secondo? |
| [3.7](#t3-7) | YouTube in 4K? |
| [3.8](#t3-8) · [3.9](#t3-9) | Lo streaming più recente, a 24 e a 60? |
| [3.10](#t3-10) · [3.11](#t3-11) | Lo stesso con l'HDR, e con la grana della pellicola? |
| [3.12](#t3-12) | Il codec del futuro? |
| [3.13](#t3-13) · [3.14](#t3-14) | Tanti dati, come su un disco 4K? |

## Come leggere i video dei codec

![Un cielo blu scuro che si schiarisce, sei gruppi di righe sottili e un blocco bianco che attraversa lo schermo](../../../assets/test-stills/3-5.webp)

Un **codec** è il metodo che rimpicciolisce un film. Alla TV o al box serve un chip che lo conosca: un aggiornamento non può aggiungerlo. La stessa scena qui è salvata in undici file, con sei codec, quindi ogni differenza viene dal lettore. Solo 3.11 ha un disegno suo.

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Il blocco bianco si muove a piccoli passi, tutti uguali** | Giusto: il formato funziona. A 24, 25 e 30 fotogrammi al secondo i passi si vedono. Solo 3.6 e 3.9 sembrano fluidi |
| **Il blocco si ferma e poi salta**, o l'immagine si blocca | Il lettore decodifica con il processore, che è troppo lento. Nel lettore attiva la *decodifica hardware*. Se non basta, questo formato non è per questo box |
| **Schermo nero, o un errore** | Il formato o il tipo di file non è supportato. Un file con lo stesso codec in MP4 o MKV può comunque funzionare ([codec, contenitore, formato](../13-video-codecs.md#codec-contenitore-formato)) |
| **Manca l'audio** | Non c'è: questi video sono muti |
| **Fasce larghe nel cielo**, in un file a 10 bit | Arrivano solo 8 bit, o le crea l'elaborazione della TV. [2.2](2-hdr.md#t2-2) risponde per l'HDR, dove conta. Per i video normali un box può mandare 8 bit, e non fa danni. Nei file a 8 bit (da 3.1 a 3.4 e 3.7) qualche fascia è normale |
| **Le righe da 1 pixel sono un grigio uniforme**, viste da mezzo metro | Qualcosa ridimensiona l'immagine: [0.3](0-start-here.md#t0-3) |
| ***LOST FRAMES*** nel riquadro grigio (3.6 e 3.9) | Il lettore perde fotogrammi: vedi [3.6](#t3-6) |

**Se un formato non va, perdi qualcosa?** Con lo streaming no: ogni servizio manda il formato che la tua TV o il tuo box sa leggere. Perdi solo con i file tuoi, e lì puoi cercarne un'altra versione.

Questi filmati richiedono pochi dati, perché i disegni sono semplici. Per il peso di un vero film in 4K ci sono [3.13](#t3-13) e [3.14](#t3-14).

Storia e confronto: [Codec video](../13-video-codecs.md).

<a id="t3-1"></a>

## 3.1 · MPEG-2

**File:** [01-mpeg2-1080p25](../../../assets/test-pack/3-codecs/01-mpeg2-1080p25.mpg) · 34 secondi · 8 bit, 1080p, 25 al secondo

**A che cosa serve.** DVD e registrazioni dei vecchi canali TV. Lo legge praticamente ogni TV.

**Se non va:** al box può mancare la licenza, o il lettore può non accettare i file `.mpg`. Prova VLC, che lo decodifica con il processore: a queste dimensioni basta. Di più: [MPEG-2](../13-video-codecs.md#mpeg-2).

<a id="t3-2"></a>

## 3.2 · H.264 in HD

**File:** [02-h264-1080p24](../../../assets/test-pack/3-codecs/02-h264-1080p24.mp4) · 1 minuto e 8 secondi · 8 bit, 1080p, 24 al secondo

**A che cosa serve.** Blu-ray in HD e la maggior parte dei video sul web.

**Se non va:** la colpa non è del formato. Questo deve funzionare ovunque: controlla che il file sia stato copiato per intero, e prova un altro lettore. Guardalo per primo ogni volta che qualcos'altro non funziona. Di più: [H.264](../13-video-codecs.md#h264-avc).

<a id="t3-3"></a>

## 3.3 · H.264 in 4K

**File:** [03-h264-4k24](../../../assets/test-pack/3-codecs/03-h264-4k24.mp4) · 1 minuto e 8 secondi · 8 bit, 4K, 24 al secondo

**A che cosa serve.** Video in 4K di fotocamere, droni e alcuni telefoni.

**Se non va** mentre 3.2 funziona: il chip legge l'H.264 solo fino all'HD. Per i film conta poco, perché quelli in 4K usano l'HEVC ([3.5](#t3-5)).

<a id="t3-4"></a>

## 3.4 · HEVC, 8 bit

**File:** [04-hevc-8bit-4k24](../../../assets/test-pack/3-codecs/04-hevc-8bit-4k24.mp4) · 1 minuto e 8 secondi · 8 bit, 4K, 24 al secondo

**A che cosa serve.** Video in 4K senza HDR. È la metà più facile dell'HEVC: confronta il suo cielo con quello di 3.5, e vedi a che cosa servono i due bit in più.

**Se non va:** l'HEVC manca del tutto, cosa rara su una TV 4K. Su un computer può dipendere da un componente aggiuntivo del sistema. Di più: [HEVC](../13-video-codecs.md#hevc-h265).

<a id="t3-5"></a>

## 3.5 · HEVC, 10 bit

**File:** [05-hevc-10bit-4k24](../../../assets/test-pack/3-codecs/05-hevc-10bit-4k24.mp4) · 1 minuto e 8 secondi · 10 bit, 4K, 24 al secondo

**A che cosa serve.** Il video dei dischi 4K e di quasi tutto lo streaming in 4K HDR. **Il file più importante di questa cartella.**

**Se non va** mentre 3.4 funziona: il chip legge solo 8 bit, quindi i film in 4K HDR su file non partiranno. Per quelli usa un altro box.

**Se il cielo ha fasce larghe:** spegni il *Contrasto dinamico* e abbassa la *Nitidezza*, perché tutti e due rendono le fasce più forti ([banding](../01-image-pipeline.md#banding)). Questo file è un video normale, e alcuni box lo mandano a 8 bit. Se arrivano 10 bit nell'HDR, dove contano, te lo dice [2.2](2-hdr.md#t2-2).

<a id="t3-6"></a>

## 3.6 · HEVC, 10 bit, 60 al secondo

**File:** [06-hevc-10bit-4k60](../../../assets/test-pack/3-codecs/06-hevc-10bit-4k60.mp4) · 25 secondi · 10 bit, 4K, 60 al secondo

![Sopra, arrivano tutti i fotogrammi: nel riquadro grigio c'è solo una traccia debole. Sotto, se ne perde uno su due: LOST FRAMES compare a colori](../../../assets/test-stills/3-6.webp)

**A che cosa serve.** Sport, alcuni concerti e i canali TV in 4K. È l'HEVC più difficile che una TV 4K deve saper leggere: due volte e mezzo i fotogrammi di un film.

| Che cosa vedi nel riquadro grigio | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Niente**, o una traccia debole che tremola | Giusto. Arrivano tutti e 60 i fotogrammi |
| ***LOST FRAMES*** (fotogrammi persi), in rosso o in verde | Si perde un fotogramma su due. **Sul box:** uscita a 60 Hz, non a 30 o 24; formato HDMI avanzato attivo **sulla TV**; nessun'altra app aperta |
| **La scritta lampeggia** ogni tanto | Si perdono singoli fotogrammi: copia il file nella memoria del box |

**Se questo non va ma 3.5 funziona,** con i film non avrai problemi: hanno 24 fotogrammi al secondo.

<details markdown="1">
<summary>Per esperti: come funziona la scritta</summary>

Le lettere hanno un colore nei fotogrammi pari e quello opposto nei dispari, con la stessa luminosità. Sessanta volte al secondo l'occhio li mescola nel grigio del riquadro. Se manca un fotogramma su due, resta un colore solo. Può farla comparire anche una funzione che inserisce fotogrammi neri o ne inventa.

</details>

<a id="t3-7"></a>

## 3.7 · VP9

**File:** [07-vp9-4k30](../../../assets/test-pack/3-codecs/07-vp9-4k30.webm) · 1 minuto e 8 secondi · 8 bit, 4K, 30 al secondo

**A che cosa serve.** YouTube in 4K.

**Se non va:** il lettore può rifiutare solo il file *WebM*. Apri un video in 4K nell'app di YouTube e attiva *Statistiche per nerd*: se dice *vp09* e 2160p, il chip lo conosce. Di più: [VP9](../13-video-codecs.md#vp9).

<a id="t3-8"></a>

## 3.8 · AV1, 10 bit

**File:** [08-av1-10bit-4k24](../../../assets/test-pack/3-codecs/08-av1-10bit-4k24.mp4) · 1 minuto e 8 secondi · 10 bit, 4K, 24 al secondo

**A che cosa serve.** Lo streaming più recente: Netflix, YouTube e Prime Video lo usano quando la TV o il box lo sa leggere. È comune su TV e box dal 2021 circa; sull'Apple TV 4K solo dal modello del 2026 ([Apple](https://www.apple.com/apple-tv-4k/specs/)).

**Se non va:** normale su una TV più vecchia. I servizi ti mandano HEVC o VP9, e non perdi qualità che noteresti. 💬 Quando scegli un box nuovo, conviene che ce l'abbia. Di più: [AV1](../13-video-codecs.md#av1).

<a id="t3-9"></a>

## 3.9 · AV1, 10 bit, 60 al secondo

**File:** [09-av1-10bit-4k60](../../../assets/test-pack/3-codecs/09-av1-10bit-4k60.mp4) · 25 secondi · 10 bit, 4K, 60 al secondo

**A che cosa serve.** L'AV1 più pesante: sport e giochi su YouTube. Guarda il riquadro grigio come in [3.6](#t3-6): deve restare vuoto.

**Se questo non va ma 3.8 funziona:** con i film non avrai problemi. Un box che decodifica l'AV1 con il processore di solito qui non ce la fa.

<a id="t3-10"></a>

## 3.10 · AV1 con HDR10

**File:** [10-av1-hdr10-4k24](../../../assets/test-pack/3-codecs/10-av1-hdr10-4k24.mp4) · 1 minuto e 8 secondi · 10 bit, 4K, 24 al secondo

**A che cosa serve.** I film in HDR dei servizi che usano l'AV1. Il blocco deve muoversi a passi uguali **e** deve comparire il logo HDR.

**Se manca il logo** mentre [0.2](0-start-here.md#t0-2) dice *HDR ON*: il lettore decodifica l'AV1 ma dimentica la sua etichetta HDR. Prova un altro lettore; con le app dei servizi di solito funziona. 💬

<a id="t3-11"></a>

## 3.11 · AV1: grana della pellicola

**File:** [11-av1-film-grain-4k24](../../../assets/test-pack/3-codecs/11-av1-film-grain-4k24.mp4) · 1 minuto · 10 bit, 4K, 24 al secondo

![Sopra, si legge FILM GRAIN in lettere fatte di grana. Sotto, solo un grigio uniforme](../../../assets/test-stills/3-11.webp)

**La domanda.** La grana è casuale, quindi salvarla costa molti dati. L'AV1 ha un trucco: il servizio la toglie dal film e manda una ricetta, e il tuo lettore ne disegna una simile. Il tuo lo fa?

| Che cosa vedi nel riquadro grigio | Che cosa vuol dire, e che cosa fare |
|---|---|
| ***FILM GRAIN***, scritto con una sabbia che si muove | Giusto. La ricetta viene seguita |
| **Un grigio uniforme**, o un'ombra pallida delle lettere | Il lettore salta la ricetta: i film sembrano più lisci del dovuto. Nessuna impostazione lo cambia, ma un altro lettore potrebbe seguirla |
| **La sabbia c'è, ma è debole** | La cancella la TV: *Riduzione rumore* spenta, come in [0.7](0-start-here.md#t0-7) |

**Perché conta.** Netflix usa questo trucco per una parte dei suoi film. Senza la grana un film sembra pulito, ma un po' ceroso ([dettagli](../01-image-pipeline.md#rimasterizzazioni-grana-e-ia)).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

La ricetta dà molta grana a una sola sfumatura di grigio, quella delle lettere, e nessuna allo sfondo, più scuro di meno dell'1 % del segnale. Codificato con libaom. In ffmpeg puoi spegnere e accendere la grana per vedere la differenza.

</details>

<a id="t3-12"></a>

## 3.12 · VVC (H.266)

**File:** [12-vvc-4k24](../../../assets/test-pack/3-codecs/12-vvc-4k24.mp4) · 1 minuto e 8 secondi · 10 bit, 4K, 24 al secondo

**A che cosa serve.** È il successore dell'HEVC. Su quasi tutte le TV e i box **non parte, ed è normale**.

**Se va senza intoppi:** hai uno dei pochi chip che lo conoscono, o un processore molto veloce. Oggi in questo formato non c'è quasi niente da guardare. Di più: [VVC](../13-video-codecs.md#vvc-h266).

<a id="t3-13"></a>

## 3.13 · File pesante, 40 Mbps

**File:** [13-heavy-40mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/13-heavy-40mbps.mp4), 98 MB, **non è nello ZIP** · 20 secondi

![Blocchi bianchi su uno sfondo grigio pieno di rumore fine](../../../assets/test-stills/3-13.webp)

**La domanda.** Un video è un flusso di dati. Per un film in 4K Netflix chiede una linea da [15 Mbps](https://help.netflix.com/en/node/306); un disco 4K ne richiede spesso da 50 a 80 e oltre. 💬 La tua catena tiene il passo?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **I quattro blocchi si muovono a passi uguali** | Lo streaming non è un problema, e nemmeno quasi tutti i film su file. Ora prova [3.14](#t3-14) |
| **Si fermano dopo qualche secondo** | Il lettore aveva dei dati da parte e li ha finiti: la chiavetta USB o la rete è troppo lenta. Copia il file nella memoria del box |
| **Si fermano e saltano dall'inizio** | Il chip è troppo lento per tutti questi dati, o si decodifica con il processore |

**Come provare il Wi-Fi.** Apri il file attraverso la rete per qualche minuto, con la ripetizione attiva. Se lì si ferma ma dalla memoria interna no, usa il cavo o avvicinati al router.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Rumore fine, che non si può comprimere, in HEVC a 10 bit con una quantità di dati costante. Un secondo ripetuto venti volte: misurati 39,2 Mbps qui, 83,2 in 3.14. Per trovare il limite esatto, [Jellyfin](other-clips.md#altri-filmati-di-prova) ha filmati a molti altri bitrate.

</details>

<a id="t3-14"></a>

## 3.14 · File pesante, 80 Mbps

**File:** [14-heavy-80mbps](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/heavy/14-heavy-80mbps.mp4), 208 MB, **non è nello ZIP** · 20 secondi

Lo stesso di [3.13](#t3-13), con il doppio dei dati. **Se i blocchi si muovono a passi uguali,** la tua catena regge anche la maggior parte dei dischi 4K. **Se non va solo questo,** perdi qualcosa soltanto con le copie integrali dei dischi 4K: per tutto il resto 40 Mbps bastano.

**Avanti:** [cartella 4, movimento](4-motion.md).
