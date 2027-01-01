# Lettori e box per lo streaming

> Come impostare l'apparecchio che riproduce il film, perché alla TV arrivi il segnale giusto: app, box, lettori di dischi, console, cavi e abbonamenti. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

| Sul lettore | Scegli | Perché |
|---|---|---|
| Porta HDMI della TV | Una con il [formato avanzato](settings-explained.md#formato-hdmi-avanzato) attivo | Senza, l'HDR potrebbe non funzionare |
| Risoluzione | 4K, oppure Automatico | I film in 4K conservano tutto il dettaglio |
| Gamma dinamica | **Adatta ai contenuti**. Se il box chiede anche un formato fisso, scegli 4K SDR | I film SDR restano in SDR, quelli HDR passano in HDR |
| Frequenza dei fotogrammi | **Adatta ai contenuti** | I film arrivano a 24 fotogrammi al secondo, senza [judder](../wiki/02-frame-rate-and-motion.md#judder-stutter-e-che-cosa-puoi-fare) |
| Formato colore | YCbCr, oppure Automatico | Eviti [neri sbagliati](settings-explained.md#livello-del-nero-hdmi-range) |
| Audio | Automatico su un box per lo streaming; *Bitstream* su un lettore di dischi | Surround e Atmos arrivano alla [soundbar o al sintoamplificatore](../wiki/06-audio.md#impostazioni-pratiche) |
| App e abbonamento | Il piano con il 4K, e il consumo dati su Alto o Automatico | I piani più economici spesso si fermano a 1080p |

Poi fai partire un film che sai essere in HDR. Per un attimo la TV dovrebbe mostrare un simbolo HDR o Dolby Vision. Per provare tutti i formati, uno per volta, usa i [file di prova](../wiki/16-test-files.md). Se non compare, vai a [Perché il film è in SDR, in HD o in stereo?](#perché-il-film-è-in-sdr-in-hd-o-in-stereo)

Vai al tuo apparecchio: [app della TV](#le-app-della-tv) · [Apple TV 4K](#apple-tv-4k) · [Google TV](#google-tv-streamer-e-chromecast) · [Fire TV](#amazon-fire-tv) · [NVIDIA Shield](#nvidia-shield) · [Roku](#roku) · [lettori di dischi](#lettori-blu-ray-4k) · [PlayStation 5](#playstation-5) · [Xbox](#xbox-series-x-e-s) · [computer](#computer) · [Sky e NOW](#sky-e-now)

I nomi dei menu vengono da pagine ufficiali lette il 30 dicembre 2026, salvo dove un'etichetta dice altro. Tra parentesi trovi il nome inglese; se c'è solo quello, non abbiamo trovato il nome italiano in una fonte ufficiale. Gli aggiornamenti spostano spesso le voci.

## Perché il lettore conta

Un film è un file con 24 immagini al secondo, in SDR (luminosità standard) o in HDR (gamma dinamica ampia). Il lettore dovrebbe consegnarlo così com'è. Molti box fanno altro: restano fissi su un formato, per esempio 60 Hz e HDR, e ci infilano a forza ogni film.

![Schema di un film SDR a 24 fotogrammi al secondo che passa per un box. Con l'adattamento attivo il box invia 24 Hz in SDR e la TV mostra un movimento regolare nella sua modalità SDR. Con l'adattamento spento il box ripete dei fotogrammi e trasforma l'SDR in HDR: il movimento è irregolare e la TV usa la modalità HDR](../assets/charts/signal-chain.svg)

Schema: disegno nostro. L'effetto sul movimento è misurato in [Fotogrammi e movimento](../wiki/02-frame-rate-and-motion.md#judder-stutter-e-che-cosa-puoi-fare).

Due impostazioni risolvono il problema. **Adatta alla frequenza dei fotogrammi** cambia la frequenza dello schermo in base al film. **Adatta all'intervallo dinamico** passa da SDR a HDR e viceversa. A ogni cambio lo schermo può restare nero per un secondo o due. È normale.

Su alcuni sistemi anche l'app deve fare la sua parte. Se l'adattamento funziona in un'app e non in un'altra, la causa è probabilmente l'app.

<details markdown="1">
<summary>Per esperti: quale formato colore inviare</summary>

- I film sono salvati in **4:2:0**: dettaglio pieno per la luminosità, un quarto dei pixel per il colore ([come funziona](../wiki/01-image-pipeline.md#sottocampionamento-del-colore-444-422-420)). Qualcuno deve ricostruire il colore che manca: il lettore o la TV.
- ✅ La [tabella dei formati](https://www.hdmi.org/download/savefile?fileKey=Marketing%2Fformat-data-rate-tables-2021.pdf) di HDMI.org prevede il 4:2:0 in 4K solo da 48 Hz in su. A 24 Hz un lettore invia 4:2:2 o 4:4:4.
- Il 4:2:2 porta fino a 12 bit nello spazio che di solito ne contiene 8. È la scelta più pratica per l'HDR a 50 o 60 Hz su un collegamento da 18 Gbps.
- 💬 Con i film la differenza visibile tra questi formati è piccola. Ci guadagnano di più i testi e i menu. Se l'immagine sfarfalla o sparisce, scegli il formato più leggero.

</details>

## Le app della TV

Qui non ci sono cavi HDMI né box da impostare: l'app e la TV sono lo stesso apparecchio. Controlla tre cose.

1. La **modalità immagine**, una volta in SDR e una in HDR, mentre un film è in riproduzione. Le TV [le memorizzano separatamente](settings-explained.md#modalità-immagine).
2. L'**HDR dentro l'app.** ✅ Netflix ha un interruttore tutto suo e avverte che su alcuni dispositivi l'HDR all'inizio è spento: apri il menu, poi *Chiedi assistenza › Video › HDR attivato* (*Get Help › Video › HDR On*, [Netflix](https://help.netflix.com/en/node/13444)).
3. L'**uscita audio**, impostata per far passare il segnale originale, se hai una [soundbar o un sintoamplificatore](../wiki/06-audio.md#impostazioni-pratiche).

## Apple TV 4K

*Impostazioni › Video e audio* (*Settings › Video and Audio*). ✅ Nomi dalle guide Apple per il [video](https://support.apple.com/guide/tv/change-video-settings-atvb553e7afe/tvos) e per l'[audio](https://support.apple.com/guide/tv/change-audio-settings-atvba773c3c9/tvos).

| Impostazione | Scegli |
|---|---|
| **Formato** (Format) | 4K SDR, a 50 Hz in Europa e a 60 Hz in Nord America |
| **Adatta ai contenuti › Adatta all'intervallo dinamico** (Match Content › Match Dynamic Range) | Attivo |
| **Adatta ai contenuti › Adatta alla frequenza dei fotogrammi** (Match Frame Rate) | Attivo |
| **Adatta ai contenuti › Quick Media Switching** | Attivo, se la TV lo supporta: toglie lo schermo nero quando cambia la frequenza |
| **Uscita HDMI** (HDMI Output) | YCbCr, che Apple preferisce per la maggior parte delle TV |
| **Chiave cromatica** (Chroma) | 4:2:0 funziona con quasi tutte le TV e i cavi; 4:4:4 se l'immagine resta stabile |
| **Formato audio** (Audio Format) | Automatico, con Dolby Atmos attivo |
| **Continuous Audio Connection** | Spento, se il sintoamplificatore indica Atmos per qualsiasi cosa o non distribuisce più lo stereo su tutti i diffusori |

💬 Partire da 4K SDR non è un consiglio di Apple. Viene da [FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1796713766) (recensione del 2026 della quarta generazione) e da Audioholics ([video 07:23](https://youtu.be/e0i52I79NaU?t=443)). I menu e i film SDR restano in SDR, e i film HDR partono comunque in HDR. Sulle TV LCD più economiche, dove l'HDR può rendere peggio, FlatpanelsHD suggerisce di spegnere l'adattamento all'intervallo dinamico.

✅ Il box di Apple si adatta a 24, 25, 30, 50 e 60 fotogrammi al secondo; 25 e 30 vengono inviati a 50 e 60 Hz ([Apple](https://support.apple.com/en-us/102277)). Per FlatpanelsHD è l'unico box che si adatta nella maggior parte delle app video.

**Prova il cavo** con *Verifica la connessione HDMI* (*Check HDMI Connection*), nello stesso menu. Bastano due minuti ([Apple](https://support.apple.com/en-us/102339)).

**Atmos ha un limite.** ✅ Apple lo invia in una forma che richiede molti dati e che non passa sul semplice ARC. Collega il box direttamente alla soundbar o al sintoamplificatore, oppure usa una TV e una soundbar con eARC ([Apple](https://support.apple.com/en-us/102310)).

## Google TV Streamer e Chromecast

*Tutte le impostazioni › Display e audio* (*All settings › Display & Sound*). ✅ Nomi da [Google](https://support.google.com/chromecast/answer/10117046?hl=en).

| Impostazione | Scegli |
|---|---|
| **Risoluzione** (Resolution) | 4K a 50 o 60 Hz |
| **Intervallo dinamico e formato colore** (Dynamic range and color format) | Formati HDR attivi; attiva *Adatta ai contenuti* (Match content) se i film SDR hanno colori troppo carichi |
| **Adatta alla frequenza fotogrammi dei contenuti** (Match content frame rate) | Attivo. Se il menu offre più scelte, *Solo seamless* funziona solo con le TV che cambiano senza interruzioni; *Sempre* accetta un breve schermo nero |
| **Impostazioni di visualizzazione avanzate › Selezione del formato** (Advanced display settings › Format selection) | Automatico |
| **Audio surround** (Surround sound) | Automatico |

✅ È l'app che deve chiedere il cambio. Lo dice il testo stesso dei menu di Android ([codice sorgente di Android](https://android.googlesource.com/platform/packages/apps/TvSettings/+/refs/heads/main/Settings/res/values/strings.xml)). Nel 2023 Netflix è stata la prima grande app a farlo, mentre Disney+, Prime Video e Apple TV non lo facevano ancora ([What Hi-Fi](https://www.whathifi.com/news/netflixs-latest-update-on-google-and-android-tvs-adds-this-highly-requested-picture-setting)). ❓ Non abbiamo trovato un elenco più recente.

Le TV con Google TV integrato usano lo stesso sistema, ma ogni marca può cambiare i nomi dei menu.

### Che cosa sa leggere un Google TV Streamer

Così sai quali risultati dei nostri [file di prova](../wiki/16-test-files.md) sono normali.

| | Dovrebbe funzionare | È normale se non va |
|---|---|---|
| **Video** | ✅ H.264, HEVC, VP9 e AV1, fino al 4K a 60 ([elenco di Google per chi fa app](https://developers.google.com/cast/docs/media)) | Il VVC: Google non lo elenca |
| **HDR** | ✅ HDR10, HDR10+, HLG e Dolby Vision ([Google](https://support.google.com/chromecast/answer/3046409?hl=en)) | I formati che mancano alla **tua TV**. Le TV LG non hanno l'HDR10+; alcune non hanno il Dolby Vision |
| **Audio** | ✅ Dolby Digital, Dolby Digital Plus, Dolby Atmos ([Google](https://support.google.com/chromecast/answer/3046409?hl=en)) | TrueHD e tutti i DTS così come sono: Google non li elenca. Kodi può decodificarli e mandare PCM; se arrivano tutti i canali non è verificato ❓ |
| **Film a 24** | Passi regolari in *pan-24*, con Kodi e *Adjust display refresh rate* attivo | Passi zoppicanti in un'app che non chiede il cambio |

⚠️ **Atmos:** l'[elenco di Google per chi fa app](https://developers.google.com/cast/docs/media) aggiunge *no passthrough*. Che cosa arrivi a una soundbar non l'abbiamo verificato ❓: apri uno dei [filmati Atmos](../wiki/16-test-files.md#che-cosa-il-pacchetto-non-può-contenere) e leggi il suo display.

✅ Con il metodo abituale di Android, un cambio di frequenza richiede sia l'impostazione sia la richiesta dell'app ([Android per sviluppatori](https://developer.android.com/media/optimize/performance/frame-rate)). Quindi un filmato regolare in Kodi non dimostra che lo siano tutte le app. Confronta: avvia un film nell'app e leggi la frequenza sulla schermata informativa della TV.

❓ Non abbiamo provato questo box di persona. La tabella mette insieme quello che Google dichiara.

## Amazon Fire TV

*Impostazioni › Suoni e schermo › Schermo* (*Settings › Display & Sounds › Display*).

| Impostazione | Scegli |
|---|---|
| **Risoluzione video** (Video Resolution) | Auto |
| ***Match Original Frame Rate*** | Attivo |
| ***Dynamic Range Settings*** | *Adaptive*, così l'SDR resta SDR |
| ***Color Depth*** | 10 bit o più, se la TV li accetta |

⚠️ Queste voci vengono da una [recensione di Home Theater Forum](https://www.hometheaterforum.com/amazon-fire-tv-stick-4k-max-review/) del 2021. Non abbiamo trovato una pagina di aiuto di Amazon che le spieghi, quindi i modelli più recenti possono essere diversi ❓. L'autore ha notato anche che in alcune app l'adattamento della frequenza non aveva effetto.

✅ Per vedere che cosa sta davvero inviando la chiavetta, apri *Impostazioni › Suoni e schermo › Diagnostica audio/video* (*Audio/Video Diagnostics*), se il tuo modello ce l'ha ([Amazon](https://www.amazon.com/gp/help/customer/display.html?nodeId=G8GNX2B27JG726AH)).

## NVIDIA Shield

*Impostazioni › Preferenze dispositivo › Schermo e suono* (*Settings › Device Preferences › Display & Sound*). ✅ Nomi da [NVIDIA](https://www.nvidia.com/en-us/shield/support/shield-tv-pro/).

| Impostazione | Scegli |
|---|---|
| **Risoluzione** (Resolution) | Una modalità 4K con la scritta *Dolby Vision Ready*, se la TV ha il Dolby Vision |
| **Dolby Vision** | Controllalo: queste modalità non sono attive di serie |
| **Corrispondenza frame rate (beta)** (Match frame rate) | Fai partire il film, apri *Impostazioni rapide* (Quick Settings) e selezionala |
| **Impostazioni audio avanzate › Formati disponibili** (Advanced sound settings › Available formats) | Automatico; Manuale solo per togliere un formato che la soundbar non sa riprodurre |

⚠️ Qui l'adattamento della frequenza si fa a mano. Va ripetuto per ogni film, e alla fine il box torna com'era. NVIDIA permette di assegnarlo al tasto del menu sul telecomando.

Lo Shield può inviare Dolby TrueHD e DTS:X intatti a un sintoamplificatore: per questo piace a chi ha una raccolta di film in casa.

## Roku

✅ Di serie un Roku invia tutto a 60 fotogrammi al secondo. Attiva *Settings › System › Advanced system settings › Advanced display settings › Auto-adjust display refresh rate*. Roku dice che in alcune app non funziona, e cita Netflix e Hulu ([Roku](https://support.roku.com/article/change-the-refresh-rate), giugno 2026).

## Lettori Blu-ray 4K

Un lettore di dischi invia già i film a 24 fotogrammi al secondo. Lascia risoluzione, 24p, colore e HDR su **Automatico**. Quattro impostazioni meritano un'occhiata.

| | Panasonic UB820 e UB9000 | Sony X800M2 (l'X700 ha menu simili ❓) |
|---|---|---|
| Menu | *Setup › Impostazioni Lettore › HDMI* (Player Settings) | *Setup › Impostazioni schermo* (Screen Settings) |
| **Dolby Vision** | *Impostazione Dolby Vision* (Dolby Vision Setting): On | *Uscita Dolby Vision* (Dolby Vision Output): On per i dischi Dolby Vision, **Off** per tutto il resto |
| **HDR10+** | *Impostazione HDR10+* (HDR10+ Setting): On | Non serve per l'HDR10 |
| **Audio** | *Dolby Audio* e *DTS/DTS-HD*: Bitstream | *Uscita audio digitale* (Digital Audio Output): Auto |
| **Audio secondario** | *Audio secondario BD-Video* (BD-Video Secondary Audio): Off | *Audio Secondario BD* (BD Secondary Audio): Off |

**La trappola di Sony.** ✅ Con *Uscita Dolby Vision* su On il lettore trasforma **tutto** in Dolby Vision, anche i dischi HD e lo streaming SDR ([Sony](https://www.sony.co.uk/electronics/support/articles/00199921)). Una scelta automatica non c'è. Su Off, un disco Dolby Vision viene riprodotto in HDR10.

L'**audio secondario** è il suono dei menu e dei commenti a comparsa. Il lettore deve mescolarlo al film, e per farlo elimina Atmos e DTS:X. ✅ Sia il [manuale Panasonic](https://eww.pavc.panasonic.co.jp/bd/UB820/DP-UB820_EB_EN_TQBS0208-5.pdf) sia il [manuale Sony](https://www.richersounds.com/content/product_files/SonyUBPX800M2Manual.pdf) dicono di spegnerlo.

**Due prese HDMI.** Usa la principale per la TV e quella audio per un vecchio sintoamplificatore. Sul Panasonic metti *Modo Uscita HDMI(AUDIO)* (HDMI(AUDIO) Output Mode) su *Solo Audio*, altrimenti il lettore non invia 4K e HDR.

**Ottimizzatore HDR** (HDR Optimizer, Panasonic). Il lettore può adattare alla tua TV i film HDR10 molto luminosi prima di inviarli. Indica il tipo di schermo in *Tipo TV HDR* (HDR TV Type). Funziona solo con l'HDR10. Se il [tone mapping](settings-explained.md#tone-mapping-hdr) della TV ti piace, lascialo spento: il lavoro deve farlo un solo apparecchio, non due 💬.

**Altri lettori universali.** Il [manuale del Magnetar UDP800](https://img.audiomania.ru/data/magnetar_udp_800.pdf) (copia sul sito di un negozio) parte da *Automatic* per HDR, Dolby Vision e audio HDMI. ❓ Non abbiamo trovato un manuale per i lettori Reavon.

<details markdown="1">
<summary>Per esperti: Dolby Vision gestito dalla TV o dal lettore, e formati che si escludono</summary>

- Il Dolby Vision può seguire due strade. In quella standard è la **TV** ad adattare il film al proprio schermo (*TV-led*). In quella a bassa latenza lo fa il **lettore**, usando i limiti che la TV dichiara (*player-led*).
- ✅ Il manuale Magnetar le chiama *TV-dominated* e *Player-dominated*, e può lasciare la scelta al lettore. Panasonic offre *Mode 1* per la maggior parte degli schermi e *Mode 2* per quelli che vogliono un segnale particolare ([Panasonic](https://help.na.panasonic.com/answers/how-to-select-dolby-vision-modes-1-or-2/)).
- 💬 [HIFI.DE](https://hifi.de/ratgeber/dolby-vision-low-latency-51959) preferisce TV-led, perché la TV conosce meglio il proprio schermo. Indica le TV Sony fino al 2020 come le principali a usare l'altra strada. Non abbiamo trovato misure. Lascia Automatico, oppure Mode 1.
- Sul Panasonic, se il disco e la TV supportano entrambi i formati, vince l'HDR10+. Il Dolby Vision disattiva le regolazioni dell'immagine del lettore.
- *Uscita 4K(50p/60p)* (4K(50p/60p) Output) su 4:4:4 richiede un cavo da 18 Gbps. Per i film a 24p Panasonic chiede un cavo lungo al massimo 5 m.

</details>

## PlayStation 5

*Impostazioni › Schermo e video › Uscita video* (*Settings › Screen and Video › Video Output*). ✅ Nomi dalle pagine Sony sul [video](https://www.playstation.com/en-us/support/hardware/ps5-4k-resolution-guide/) e sull'[audio](https://www.playstation.com/en-us/support/hardware/ps5-change-audio-output/).

| Impostazione | Scegli |
|---|---|
| **Risoluzione** e **Velocità di trasferimento video** (Resolution, Video Transfer Rate) | Automatico; se lo schermo sfarfalla abbassa la velocità a -1 o -2 |
| **HDR** | *Attivo se supportato* (On When Supported), non *Sempre attivo* (Always On) |
| **Uscita colore intenso** e **Intervallo RGB** (Deep Color Output, RGB Range) | Automatico |
| **Audio › Uscita audio › Tipo di dispositivo HDMI** (Sound › Audio Output › HDMI Device Type) | TV, soundbar o amplificatore AV: quello che hai davvero |
| **Formato audio (priorità)** (Audio Format (Priority)) | Dolby Atmos, se il menu lo offre ([Sony](https://www.sony.ca/en/electronics/support/televisions-projectors-lcd-tvs-android-/kd-43x85j/articles/00269743)) |

✅ Il lettore di dischi ha impostazioni audio proprie, che hanno la precedenza. Cercale mentre un disco è in riproduzione.

⚠️ Due limiti. La PS5 non compare nell'[elenco dei dispositivi Dolby Vision](https://help.hbomax.com/it-it/Answer/Detail/000002523) di HBO Max, e nel 2021 [TechRadar](https://www.techradar.com/news/ps5-has-a-better-4k-blu-ray-player-than-xbox-series-x) scriveva che lo aveva solo la Xbox. Quando *Attivo se supportato* è arrivato, nel 2021, alcune app lo ignoravano ([What Hi-Fi](https://www.whathifi.com/news/ps5-firmware-update-includes-fix-for-hdr-output-issue)). ❓ Non sappiamo come si comporti oggi.

Per i dischi, nel 2021 HDTVTest ha confrontato le console usando immagini di prova in 4K a 24 Hz ([Tom's Guide](https://www.tomsguide.com/news/ps5-just-beat-the-xbox-series-x-in-this-4k-movie-face-off)). ❓ Per le app di streaming, le pagine di Sony non parlano di 24 Hz.

## Xbox Series X e S

*Settings › General › TV & display options*.

| Impostazione | Scegli |
|---|---|
| ***4K TV details*** | Leggila per prima: le spunte verdi mostrano che cosa accetta la TV |
| ***Video modes*** | Consenti 4K, HDR10, Dolby Vision, **24 Hz** e 50 Hz |
| ***Volume & audio output › HDMI audio*** | *Bitstream out*, poi *Dolby Atmos for home theater* o *DTS:X* |

✅ Il percorso, il 4K, l'HDR10 e l'audio sono nella [guida del 2020](https://news.xbox.com/en-us/2020/11/06/is-your-tv-ready-to-power-your-dreams/) di Microsoft. ⚠️ I nomi per 24 Hz, 50 Hz e Dolby Vision vengono da una [guida di TFTCentral](https://tftcentral.co.uk/guides/guide-how-to-configure-the-xbox-series-x-for-use-with-a-desktop-monitor) del 2021, perché i nostri strumenti non riescono a leggere il sito di assistenza della Xbox.

*Auto HDR* aggiunge l'HDR ai vecchi giochi. Con i film non c'entra.

## Computer

La qualità la decide il browser.

| Servizio | Che cosa ottieni su un computer |
|---|---|
| Netflix | 4K con Edge o Chrome su Windows e con Safari su Mac; gli altri browser si fermano a 1080p, Edge su Mac a 720p ([Netflix](https://help.netflix.com/en/node/30081)) |
| Apple TV | 4K HDR con Safari su Mac; 1080p con Chrome, Edge e Firefox ([Apple](https://support.apple.com/en-us/119599)) |
| Disney+ | 720p con qualsiasi browser ([Disney+](https://help.disneyplus.com/article/disneyplus-video-quality)) |
| NOW (Italia) | 720p in stereo ([NOW](https://www.nowtv.it/assistenza/articolo/massima-qualita-di-streaming-dispositivo)) |

✅ In Windows, per i video HDR deve essere attivo anche *Impostazioni › Sistema › Schermo › HDR › Streaming video HDR* (*HDR video streaming*), e in certi casi serve lo schermo intero ([Microsoft](https://support.microsoft.com/en-us/windows/hardware/display-graphics/stream-hdr-video-on-windows)). Se colleghi un computer alla TV, controlla il [livello del nero HDMI](settings-explained.md#livello-del-nero-hdmi-range).

Per i film di solito è più semplice un box, oppure l'app della TV 💬.

## Sky e NOW

**Sky Stream e Sky Q nel Regno Unito.** ✅ Si sceglie *2160p (UHD), 10-bit*. Su Sky Stream è in *Settings › Picture and sound › Picture format*, su Sky Q in *Settings › Setup › Audio visual › Picture resolution* ([Sky UK](https://www.sky.com/help/articles/setting-up-ultra-hd)). *Find it for me* prova che cosa accetta la TV.

**In Italia.** ✅ Per il 4K serve uno Sky Q Black o Platinum con la parabola, oppure uno Sky Stream, più l'opzione Ultra HD. Sky Q senza parabola e Sky Q Mini si fermano all'HD. Su Sky Stream la voce è *Impostazioni › Audio e Video › Video › Qualità di streaming predefinita › 4K* ([Sky Italia](https://assistenza.sky.it/sky-q/guida-sky-q-4k)). Le app dentro il box, come Netflix, richiedono il loro piano con il 4K.

**I film sui box Sky.** ❓ Nelle pagine ufficiali non abbiamo trovato un adattamento alla frequenza dei fotogrammi. Se un film sul box va a scatti, prova l'app dello stesso servizio sulla TV.

**NOW (Italia).** ✅ Per il 4K servono l'opzione Premium, una TV, un box o una console compatibile e un film con il simbolo 4K. NOW Box e i computer si fermano a 720p in stereo ([pagina sul 4K](https://www.nowtv.it/assistenza/articolo/4k-uhd-su-now), [qualità per dispositivo](https://www.nowtv.it/assistenza/articolo/massima-qualita-di-streaming-dispositivo)).

Sugli altri decoder via cavo o satellite cerca le stesse tre impostazioni: uscita 4K, HDR su automatico e audio Dolby via HDMI.

## Cavo e porta HDMI

**La porta.** Molte TV danno la velocità piena solo ad alcune porte HDMI, e la tengono spenta finché non la attivi tu. I nomi per ogni marca sono in [Formato HDMI avanzato](settings-explained.md#formato-hdmi-avanzato). La porta, il box e l'eventuale sintoamplificatore in mezzo devono supportare anche l'**HDCP 2.2**, la protezione anticopia del 4K. Netflix segnala che spesso è la porta HDMI 1 ([Netflix](https://help.netflix.com/en/node/13444)).

**Il cavo.** Ne serve uno con la scritta **Premium High Speed** (18 Gbps). Va bene anche un *Ultra High Speed* (48 Gbps), ma per i film non serve.

![Grafico a barre dei dati sul cavo HDMI. Un film 4K HDR a 24 Hz richiede 8,9 gigabit al secondo, il 4K HDR a 50 o 60 Hz ne richiede 17,8. Un cavo High Speed è fatto per 10,2, un Premium High Speed per 18, un Ultra High Speed per 48](../assets/charts/hdmi-bandwidth.svg)

Quanto serve: calcolo nostro dai tempi standard del 4K, per il colore 4:2:2. Cavi: [HDMI.org](https://www.hdmi.org/resource/cables).

| Nome del cavo | Fatto per | Va bene per |
|---|---|---|
| High Speed | 10,2 Gbps | 1080p, 4K fino a 30 Hz |
| **Premium High Speed** | 18 Gbps | 4K HDR fino a 60 Hz: **tutti i film, le serie e i canali sportivi** |
| Ultra High Speed | 48 Gbps | 4K a 120 Hz e 8K, per i giochi |

- ✅ I cavi certificati Premium e Ultra hanno sulla confezione un'etichetta con un codice da inquadrare ([Premium](https://www.hdmi.org/spec/premiumcable), [Ultra](https://www.hdmi.org/spec21sub/ultrahighspeedcable)). "Cavo HDMI 2.1", da solo, non è il nome di una certificazione.
- ❌ "Un cavo migliore dà colori migliori." L'HDMI è digitale. Un cavo che non regge mostra puntini luminosi, interruzioni o uno schermo nero, oppure gli apparecchi ripiegano su un formato più leggero. L'immagine non diventa più morbida né più pallida.
- **Ultra96** è una classe più recente, da 96 Gbps ([HDMI.org](https://www.hdmi.org/spec2sub/ultrahdmicables)). Nessun film ne ha bisogno.
- Più corto è, meglio è. Per le distanze lunghe compra un cavo certificato di quella lunghezza.

<details markdown="1">
<summary>Per esperti: i calcoli</summary>

- ✅ Un'immagine 4K a 24 Hz occupa 5500 × 2250 pixel, bordi nascosti compresi: 297 milioni di pixel al secondo. A 60 Hz ne occupa 4400 × 2250, cioè 594 milioni (tempi nel [kernel Linux](https://android.googlesource.com/kernel/common/+/refs/heads/android-mainline/drivers/gpu/drm/drm_edid.c)).
- L'HDMI fino alla versione 2.0 ha tre canali di dati e usa 10 bit per inviarne 8. In 4:2:2, fino a 12 bit: 297 milioni × 3 × 10 = **8,91 Gbps**. A 50 o 60 Hz: **17,82 Gbps**.
- Il 4:4:4 a 10 bit richiede un quarto in più: 11,14 Gbps a 24 Hz. A 60 Hz ne servirebbero 22,3: per questo, con i menu in HDR, un box scende a 4:2:2 o 4:2:0.
- ✅ La [tabella](https://www.hdmi.org/download/savefile?fileKey=Marketing%2Fformat-data-rate-tables-2021.pdf) di HDMI.org concorda: High Speed per il 4K fino a 30 Hz in 4:2:2, Premium per il 4K fino a 60 Hz in 4:2:2.
- Il film da solo passerebbe in un cavo High Speed. Consigliamo comunque il Premium, perché serve ai menu e al ritorno a 60 Hz.
- Allo streaming servono da 15 a 25 Mbps, al cavo 8900. Il lettore decomprime il film, quindi le due cifre non hanno niente a che fare l'una con l'altra.

</details>

## Velocità di internet

| Servizio | Velocità richiesta per il 4K |
|---|---|
| Netflix | [15 Mbps](https://help.netflix.com/en/node/306) |
| YouTube | [20 Mbps](https://support.google.com/youtube/answer/78358?hl=en) |
| Apple TV | [25 Mbps](https://support.apple.com/en-us/119599) |
| Prime Video, per il Dolby Vision (pagina americana) | [25 Mbps](https://www.amazon.com/gp/help/customer/display.html?nodeId=TgOTJ3ON5Q3ftaI7ZF) |
| HBO Max | [25 Mbps, meglio 50](https://help.hbomax.com/it-it/Answer/Detail/000002523) |

**Punta a 25 Mbps liberi alla TV**, misurati lì e non accanto al router. Una linea più veloce non migliora l'immagine: ogni servizio ha un [suo massimo](../wiki/01-image-pipeline.md#la-compressione-il-vero-collo-di-bottiglia).

**Wi-Fi o Ethernet?** Vanno bene entrambi, se la velocità tiene. Il cavo è più stabile 💬. ✅ Con il Wi-Fi, per il 4K Apple consiglia la banda a 5 o 6 GHz ([Apple](https://support.apple.com/en-us/102339)).

**Consumo dati.** Netflix ha un'impostazione che può limitare la qualità. In un browser apri *Account › Profili › Impostazioni di riproduzione* (*Playback settings*) e scegli *Alto* o *Auto*. Alto consuma fino a 7 GB all'ora in 4K ([Netflix](https://help.netflix.com/en/node/87)), cioè circa 16 Mbps. Disney+ ne ha una su ogni dispositivo, in *Impostazioni app* (*App Settings*, [Disney+](https://help.disneyplus.com/en-GB/article/disneyplus-managing-data-usage)).

## Quale piano dà 4K, HDR e Atmos

Dati controllati il 30 dicembre 2026. I piani cambiano spesso e variano da un paese all'altro: apri il link prima di pagare. I prezzi non li riportiamo.

| Servizio | Piano con 4K, HDR e Atmos | Altri piani | Fonte |
|---|---|---|---|
| **Netflix** | Premium | 1080p | ✅ [Piani](https://help.netflix.com/en/node/24926), [Atmos](https://help.netflix.com/en/node/64066) |
| **Disney+** (Italia) | Premium, con i limiti spiegati sotto | 1080p, audio 5.1 | ✅ [Piani](https://help.disneyplus.com/it/article/disneyplus-it-it-price) |
| **HBO Max** (Italia) | Premium | 1080p | ✅ [Piani](https://help.hbomax.com/it-it/Answer/Detail/000002547), [4K e HDR](https://help.hbomax.com/it-it/Answer/Detail/000002523) |
| **Prime Video** (Stati Uniti) | Prime Video Ultra per 4K e Atmos | HD, con il Dolby Vision su alcuni titoli | ✅ [Ultra](https://www.amazon.com/gp/help/customer/display.html?nodeId=TY4VVa4DCmK331KhLS). ❓ Italia: non abbiamo trovato una pagina ufficiale |
| **Paramount+** | Premium | 1080p | ⚠️ [Formati](https://support.paramountplus.com/s/article/PI-premium-video-and-audio-formats?language=en_US), letti solo nell'estratto di una ricerca |
| **Apple TV** | 4K sui film e sulle serie che mostrano il simbolo | ❓ non abbiamo trovato una pagina sui limiti dei piani | [Apple](https://support.apple.com/en-us/119599) |
| **NOW** (Italia) | Opzione Premium, per il 4K. L'HDR non è nominato | 1080p o 720p | ✅ [NOW](https://www.nowtv.it/assistenza/articolo/4k-uhd-su-now) |
| **Sky** (Italia) | Opzione Ultra HD | HD | ✅ [Sky](https://assistenza.sky.it/sky-q/guida-sky-q-4k) |

Il piano è solo la prima condizione. Anche il film, l'app, l'apparecchio e il cavo devono supportare il formato.

**Disney+ in Europa è un caso a parte.** ⚠️ Nel 2026 una causa sui brevetti con InterDigital ha tolto il Dolby Vision, e su molti dispositivi anche 4K e HDR, agli abbonati di undici paesi dell'UE: Austria, Belgio, Danimarca, Finlandia, Francia, Germania, Italia, Paesi Bassi, Portogallo, Romania e Svezia ([FlatpanelsHD, ottobre 2026](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1792580357)). Il 4K sta tornando da agosto e l'HDR10 da ottobre, ma solo sui dispositivi che sanno riprodurre un altro formato video, il VP9.

A fine ottobre [FlatpanelsHD](https://www.flatpanelshd.com/news.php?id=1793333433) scriveva che in questi paesi il Dolby Vision mancava ancora, che Apple TV 4K e NVIDIA Shield non avevano il 4K e che le TV Samsung e Panasonic non erano nell'elenco. ❓ Non abbiamo trovato notizie successive, e la causa va avanti. La [pagina italiana](https://help.disneyplus.com/it/article/disneyplus-it-it-video-quality) di Disney elenca i dispositivi con il 4K, molti dei quali anche con l'HDR: Google TV e Android TV, Fire TV, Hisense dal 2019, LG dal 2020, Sky Glass e Stream, PlayStation 5. (Per FlatpanelsHD le console erano escluse.)

Se paghi il piano Premium in uno di questi paesi, cerca il tuo dispositivo in quella pagina. L'app della TV può darti il 4K dove il box non lo dà.

## Perché il film è in SDR, in HD o in stereo?

Parti dall'alto: le prime righe sono le cause più comuni.

| Che cosa vedi | Causa probabile | Che cosa fare |
|---|---|---|
| Nessun simbolo 4K o HDR nella pagina del film | Il piano, il film o il dispositivo non lo prevede | Controlla il [piano](#quale-piano-dà-4k-hdr-e-atmos). Prova un titolo sicuro: per l'HDR Netflix suggerisce *Il nostro pianeta* (*Our Planet*) |
| Il simbolo c'è, ma la TV resta in SDR | Porta HDMI senza il formato avanzato | [Attivalo per quella porta](settings-explained.md#formato-hdmi-avanzato), poi riavvia il box |
| L'HDR funziona in un'app e non in un'altra | HDR spento dentro l'app | Netflix: *Chiedi assistenza › Video › HDR attivato* |
| 4K rifiutato, o un messaggio sull'HDCP | Un sintoamplificatore, una porta o un adattatore vecchio lungo il percorso | Per prova collega il box direttamente alla TV. Se così funziona, il problema è l'apparecchio in mezzo |
| Immagine poco nitida nei primi secondi | Lo streaming parte basso e poi sale | Aspetta un minuto. Se non migliora, misura la velocità alla TV e controlla il consumo dati nell'app |
| HD su un computer | Limite del browser | Usa [il browser giusto](#computer), o l'app della TV |
| **Tutto** è in HDR, e i film SDR hanno colori troppo accesi | Il box è fisso su HDR | Attiva [l'adattamento all'intervallo dinamico](#perché-il-lettore-conta) |
| I film vanno a piccoli scatti | Il box è fisso a 50 o 60 Hz | Attiva l'adattamento alla frequenza dei fotogrammi; vedi [judder](../wiki/02-frame-rate-and-motion.md#judder-stutter-e-che-cosa-puoi-fare) |
| Neri grigi, o nessun dettaglio nel buio | Lettore e TV non concordano sul livello del nero | Scegli YCbCr o Automatico, poi controlla il [livello del nero HDMI](settings-explained.md#livello-del-nero-hdmi-range) |
| Puntini luminosi, sfarfallio, schermo nero | Cavo troppo lento, troppo lungo o rovinato | Usa un [cavo Premium High Speed](#cavo-e-porta-hdmi), o scendi al formato 4:2:0 |
| Stereo invece di 5.1 | Traccia stereo selezionata, o uscita su PCM o stereo | Scegli la traccia *5.1* o *Atmos* nel menu audio del film; metti l'uscita su Automatico ([Netflix](https://help.netflix.com/en/node/14163)) |
| 5.1 invece di Atmos | Il piano, l'ARC, o l'audio secondario su un lettore di dischi | Controlla il piano; usa l'[eARC](../wiki/06-audio.md#hdmi-arc-earc-o-cavo-ottico) con un'Apple TV 4K o con i dischi; spegni l'[audio secondario](#lettori-blu-ray-4k) |

**Una prova che vale per tutto:** fai partire un film in 4K HDR e premi il tasto delle informazioni sul telecomando della TV. Quasi tutte le TV mostrano la risoluzione, il formato HDR e a volte la frequenza che ricevono. Devi leggere 2160p, HDR o Dolby Vision, e 24 Hz.
