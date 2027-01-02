# 6 · Prove audio

> Tieni aperta questa pagina mentre ascolti i file della cartella `6-sound`. Ti dice quali formati audio arrivano alla tua soundbar o al sintoamplificatore, se suona ogni diffusore, e se immagine e suono sono sincronizzati. Le etichette sono spiegate nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. ⚠️ **Parti con il volume basso.** Una soundbar o un sintoamplificatore che non riconosce un formato può riprodurlo come un rumore fortissimo.
2. Hai solo gli altoparlanti della TV? Apri 6.1 e 6.11, e salta il resto.
3. Con una soundbar o un sintoamplificatore, tieni **d'occhio il suo display**: il nome del formato compare lì, non sulla TV. Su alcune soundbar lo trovi nell'app.
4. Apri prima [0.10a](0-start-here.md#t0-10a): è il formato dello streaming.

| Prova | La domanda |
|---|---|
| [6.1](#t6-1) | Sinistra e destra sono al loro posto? |
| [6.2](#t6-2) · [6.3](#t6-3) | Arriva il surround non compresso? |
| [6.4](#t6-4) · [6.5](#t6-5) | Il lettore decodifica l'audio del web e della musica? |
| [6.6](#t6-6) | Arriva il formato dei DVD e dei canali TV? |
| [6.7](#t6-7) | Arriva l'audio senza perdita dei Blu-ray? |
| [6.8](#t6-8) · [6.9](#t6-9) | Arriva il DTS, e la sua versione senza perdita? |
| [6.10](#t6-10) | I bassi sono uniformi? |
| [6.11](#t6-11) · [6.12](#t6-12) | Le voci sono a tempo con le labbra? |

## Come leggere i video audio

![La pianta di una stanza, con un divano al centro e otto diffusori intorno, uno dei quali giallo](../../../assets/test-stills/6-3.webp)

Un rumore leggero esce da un diffusore per volta. Lo schermo mostra quale: quello giallo. Il giro si ripete, perché l'inizio può perdersi mentre la soundbar cambia formato.

| Che cosa mostra il display, e che cosa senti | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Il nome del formato**, suonano tutti i diffusori | L'audio arriva intatto (*passthrough*) |
| **PCM**, suonano tutti i diffusori | La decodifica la fa la TV o il box, e la qualità è la stessa. Perdi solo i suoni dall'alto di Atmos e DTS:X |
| **PCM, solo sinistra e destra** | L'audio è stato ridotto a stereo. **Sul box:** audio surround su *Automatico*. **Sulla TV:** *Uscita audio digitale* su *Pass through* o *Auto*, [eARC](../06-audio.md#hdmi-arc-earc-o-cavo-ottico) attivo |
| ***Dolby Digital*** con tutti i file | La TV o il box converte tutto. Per il 5.1 va bene; per avere di più, passa l'uscita a *Pass through* |
| **Silenzio** | Qualcosa nella catena non conosce il formato. Fai decodificare il box o la TV: lì metti l'uscita audio su *PCM*. Con il semplice ARC o con un cavo ottico così ottieni solo lo stereo: per il 5.1 usa l'eARC, il box collegato direttamente alla soundbar, o un lettore che [converte in Dolby Digital](../15-audio-formats.md#decodificare-o-inoltrare) |
| **Il diffusore sbagliato** | Due cavi sono scambiati, o la disposizione nel menu è sbagliata |

**Decodificare o inoltrare?** Vanno bene tutti e due. Che cosa cambia e quando conta: [Decodificare o inoltrare](../15-audio-formats.md#decodificare-o-inoltrare). Se un formato non arriva: [che cosa provare](../15-audio-formats.md#se-il-formato-non-arriva).

Per Atmos e DTS:X ci sono i filmati di chi li produce: [Atmos e altri filmati](other-clips.md).

<details markdown="1">
<summary>Per esperti: come sono fatti</summary>

Rumore rosa da 500 a 2.000 Hz a −20 dBFS; da 35 a 80 Hz per il canale del subwoofer; 48 kHz. 2,5 secondi di suono e mezzo secondo di silenzio per ogni diffusore. Tutti i formati contengono lo stesso segnale, quindi dopo la decodifica devono suonare uguali. Abbiamo confrontato i canali di ogni file su un computer.

</details>

<a id="t6-1"></a>

## 6.1 · PCM stereo

**File:** [01-pcm-2.0](../../../assets/test-pack/6-sound/01-pcm-2.0.mkv) · 30 secondi · display: PCM

**La domanda.** Due canali senza compressione: l'audio più semplice che ci sia. Sinistra e destra suonano a turno.

- **I lati sono scambiati:** scambia i due cavi dei diffusori. Con gli altoparlanti della TV non succede.
- **Suonano insieme tutti e due i lati:** da qualche parte l'audio è mono. Cerca *Audio mono* nel menu dell'accessibilità della TV o del box.
- **Se qui non c'è suono, non c'è da nessuna parte:** controlla l'uscita audio della TV prima di provare gli altri file.

<a id="t6-2"></a>

## 6.2 · PCM 5.1

**File:** [02-pcm-5.1](../../../assets/test-pack/6-sound/02-pcm-5.1.mkv) · 36 secondi · display: PCM, *Multi* o *Multichannel*

**La domanda.** Sei canali senza compressione: è così che un box manda l'audio quando lo decodifica da solo.

- **Suonano tutti i diffusori:** box e soundbar si capiscono in PCM, quindi puoi far decodificare tutto al box.
- **Solo sinistra e destra:** normale con il semplice ARC o con un cavo ottico, che hanno posto per due canali soltanto. Con l'eARC, o con il box collegato direttamente alla soundbar: **sul box** metti l'audio surround su *Automatico*.

<a id="t6-3"></a>

## 6.3 · PCM 7.1

**File:** [03-pcm-7.1](../../../assets/test-pack/6-sound/03-pcm-7.1.mkv) · 30 secondi · display: PCM, *Multi* o *Multichannel*

**La domanda.** Lo stesso con otto canali: altri due diffusori alle tue spalle.

- **Hai un impianto 5.1:** il suono dei diffusori posteriori esce da quelli laterali. È giusto.
- **Posteriori e laterali sono scambiati:** controlla i collegamenti del sintoamplificatore. I laterali stanno ai tuoi fianchi, i posteriori dietro ([angoli](../17-speaker-layouts.md#angoli-e-posizioni)).

<a id="t6-4"></a>

## 6.4 · AAC 5.1

**File:** [04-aac-5.1](../../../assets/test-pack/6-sound/04-aac-5.1.mp4) · 36 secondi · display: PCM

**La domanda.** L'AAC è l'audio dei video sul web e dei telefoni. Lo decodifica sempre il lettore: **PCM sul display è giusto**, e anche *Dolby Digital*, se la TV o il box converte.

- **Solo sinistra e destra:** il box lo riduce a stereo, o il collegamento ha posto per due canali soltanto, come in [6.2](#t6-2).

<a id="t6-5"></a>

## 6.5 · FLAC 5.1

**File:** [05-flac-5.1](../../../assets/test-pack/6-sound/05-flac-5.1.mkv) · 36 secondi · display: PCM

**La domanda.** Il FLAC è il formato senza perdita della musica, e di alcuni concerti e film su file. Anche qui **PCM è giusto**: i sintoamplificatori non lo accettano via HDMI.

- **Nessun suono:** il lettore non lo conosce. Kodi e VLC sì.

<a id="t6-6"></a>

## 6.6 · Dolby Digital 5.1

**File:** [06-dolby-digital-5.1](../../../assets/test-pack/6-sound/06-dolby-digital-5.1.mp4) · 36 secondi · display: *Dolby Digital*, *DD* o *Dolby D*

**La domanda.** È il formato dei DVD e di molti canali TV. Passa attraverso tutto, cavo ottico compreso: **questo deve arrivare**.

- **Dice PCM:** **sulla TV o sul box** metti l'uscita audio su *Pass through* o *Auto*.
- **Questo funziona ma 0.10a no:** il collegamento è probabilmente un cavo ottico, dove il Dolby Digital Plus non entra. Usa la porta HDMI con la scritta ARC.

Di più: [Dolby Digital](../15-audio-formats.md#dolby-digital-ac-3).

<a id="t6-7"></a>

## 6.7 · Dolby TrueHD 5.1

**File:** [07-dolby-truehd-5.1](../../../assets/test-pack/6-sound/07-dolby-truehd-5.1.mkv) · 36 secondi · display: *Dolby TrueHD*

**La domanda.** È l'audio senza perdita di molti Blu-ray, e quello che trasporta l'Atmos su disco.

- **PCM, e suonano tutti i diffusori:** la decodifica la fa il box. La qualità è la stessa; si perderebbero solo i suoni dall'alto dell'Atmos.
- **Silenzio, o stereo:** normale attraverso quasi tutte le TV, e sempre con il semplice ARC, dove non entra. Serve l'eARC, o il box collegato direttamente al sintoamplificatore.
- **I servizi di streaming non lo usano:** se guardi solo quelli, non conta.

⚠️ Il programma che ha creato questo file dichiara *sperimentale* il suo TrueHD. Su un computer torna identico bit per bit. Se il tuo sintoamplificatore lo rifiuta, prova un [filmato preso da un disco](other-clips.md#altri-filmati-di-prova) prima di dargli la colpa. Di più: [Dolby TrueHD](../15-audio-formats.md#dolby-truehd).

<a id="t6-8"></a>

## 6.8 · DTS 5.1

**File:** [08-dts-5.1](../../../assets/test-pack/6-sound/08-dts-5.1.mkv) · 36 secondi · display: *DTS*

**La domanda.** È il rivale del Dolby Digital, comune sui dischi e nei file.

- **Silenzio su una TV Samsung o LG:** spesso è normale. Samsung ha tolto il DTS dal 2018, LG dalle TV dal 2020 al 2022 e di nuovo dal 2025 ([dettagli](../06-audio.md#hdmi-arc-earc-o-cavo-ottico)). Rimedio: il box collegato direttamente alla soundbar, o un lettore che lo decodifica in PCM, come Kodi. Con il semplice ARC il PCM è solo stereo: lì fai convertire a Kodi in Dolby Digital ([come](../15-audio-formats.md#decodificare-o-inoltrare)).
- **PCM:** la decodifica la fa il box. Va bene.

⚠️ Anche questo file viene da un codificatore *sperimentale*. Di più: [DTS](../15-audio-formats.md#dts).

<a id="t6-9"></a>

## 6.9 · DTS-HD Master Audio 5.1

**File:** [09-dts-hd-ma-5.1](../../../assets/test-pack/6-sound/09-dts-hd-ma-5.1.mkv) · 36 secondi · display: *DTS-HD MA* o *DTS-HD Master*

**La domanda.** È il DTS senza perdita dei Blu-ray. È fatto di due parti: una traccia DTS normale e, accanto, quello che manca per essere esatta.

- **Il display dice solo *DTS*:** la parte senza perdita si è fermata per strada. L'audio è comunque buono. Cerca un box o un lettore di dischi che inoltri il DTS-HD, e collegalo direttamente al sintoamplificatore.
- **PCM:** la decodifica la fa il box. Se usa Kodi, l'audio è quello esatto.
- **Silenzio:** come in [6.8](#t6-8).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Nucleo di ffmpeg a 1.509 kbps, parte senza perdita di [dcaxll](https://github.com/tinof/NuvioTV-Fork). Decodificati con ffmpeg, tutti i 1.728.000 campioni dei sei canali sono identici all'originale. Il codificatore DTS di ffmpeg indebolisce il canale del subwoofer, quindi nella traccia DTS normale l'abbiamo alzato di 6,5 dB.

</details>

<a id="t6-10"></a>

## 6.10 · Bassi, da 200 a 25 Hz

**File:** [10-bass-steps](../../../assets/test-pack/6-sound/10-bass-steps.mp4) · 1 minuto e 40 secondi · riguarda diffusori, subwoofer e stanza

![Dieci barre, ognuna più corta della precedente; la prima è gialla, e sotto c'è scritto 200 Hz](../../../assets/test-stills/6-10.webp)

**La domanda.** Dieci rumori, sempre più profondi, tutti ugualmente forti nel file. Nella tua stanza si sentono tutti con la stessa forza?

| Che cosa senti | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Più o meno uguali, poi svaniscono** in fondo | Giusto. I tuoi diffusori si fermano lì: una TV a circa 100-200 Hz, un subwoofer piccolo a 40-50, uno grande sotto i 30 💬 |
| **Ne manca uno in mezzo** | Dove sei seduto la stanza lo cancella: sposta il subwoofer, o il divano di mezzo metro |
| **Uno rimbomba** | La stanza lo rinforza: togli il subwoofer dall'angolo, o abbassa il suo livello |
| **Un buco fra 80 e 100 Hz** | Subwoofer e diffusori non si incontrano: cambia la [frequenza di taglio](../17-speaker-layouts.md#subwoofer), o sposta l'interruttore della fase del subwoofer |

**Cammina per la stanza** mentre suona: le differenze da un punto all'altro sorprendono. Per questo la posizione del subwoofer conta più del suo prezzo. 💬 Meglio ancora, fai misurare la stanza alla soundbar o al sintoamplificatore con il suo [microfono](../17-speaker-layouts.md#calibrazione-con-il-microfono).

⚠️ Non alzare il volume per sentire gli ultimi gradini: i diffusori piccoli possono rovinarsi. E l'orecchio sente meno i suoni profondi: una parte del calo dipende dall'orecchio.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Bande di rumore rosa larghe un terzo d'ottava, centrate su 200, 160, 125, 100, 80, 63, 50, 40, 31,5 e 25 Hz, tutte entro 2 dB da −20 dBFS, a sinistra e a destra insieme. AAC stereo, così si sente ovunque: il subwoofer suona solo se l'impianto gli manda i bassi degli altri canali.

</details>

<a id="t6-11"></a>

## 6.11 · Sincronia labiale, PCM

**File:** [11-lip-sync-pcm](../../../assets/test-pack/6-sound/11-lip-sync-pcm.mkv) · 1 minuto · riguarda immagine e suono insieme

![Una scala in millisecondi da meno 400 a 400, con una lancetta mobile sullo zero e un lampo bianco](../../../assets/test-stills/6-11.webp)

**La domanda.** Una lancetta attraversa la scala. Sullo 0 c'è un lampo, e si sente un clic. Arrivano insieme?

| Dov'è la lancetta quando senti il clic | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Sullo 0**, o entro 50 | Giusto: in un film non lo noterai |
| **A destra dello 0** | Il suono è in ritardo di quei millisecondi. **Sulla TV o sulla soundbar:** abbassa il *ritardo audio*. È già a 0? Spegni gli effetti sonori, o prova un'altra uscita audio |
| **A sinistra dello 0** | Il suono è in anticipo: l'immagine ha bisogno di tempo per l'elaborazione. Alza il *ritardo audio* di quel numero |

**Come leggerlo.** A occhio e orecchio servono alcuni giri. Guarda la scala, non la lancetta, e cambia il ritardo di 20 alla volta.

**Perché conta.** Una differenza dà più fastidio quando il suono arriva prima, perché in natura non succede mai. Nella modalità per i film la TV elabora l'immagine meno che nelle altre: misura con quella che usi.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

60 fotogrammi al secondo, un battito di due secondi. La lancetta si sposta di 33 millisecondi ogni due fotogrammi. Un clic di 30 millisecondi a 1 kHz comincia esattamente con il fotogramma del lampo. ITU-R BT.1359 mette la soglia a cui gli spettatori se ne accorgono a circa 45 millisecondi per il suono in anticipo e a 125 per quello in ritardo.

</details>

<a id="t6-12"></a>

## 6.12 · Sincronia labiale, Dolby Digital

**File:** [12-lip-sync-dolby-digital](../../../assets/test-pack/6-sound/12-lip-sync-dolby-digital.mp4) · 1 minuto · riguarda immagine e suono insieme

Lo stesso di [6.11](#t6-11), con l'audio codificato: decodificarlo richiede tempo, quindi il ritardo può essere diverso. Il clic esce dal diffusore centrale, come le voci di un film.

- **Lo stesso numero in tutti e due:** imposta il ritardo una volta e dimenticalo.
- **Due numeri diversi:** impostalo per questo, perché film e serie hanno l'audio codificato.

**Avanti:** [Atmos e altri filmati](other-clips.md), oppure scrivi [i tuoi risultati](../16-test-files.md#i-tuoi-risultati).
