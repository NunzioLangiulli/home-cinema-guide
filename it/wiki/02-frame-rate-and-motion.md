# Fotogrammi e movimento

> Perché i film si muovono in modo diverso dallo sport, da dove vengono gli scatti e quali impostazioni aiutano. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

| Che cosa guardi | Impostazione |
|---|---|
| Film e serie | [Motion smoothing](../settings/settings-explained.md#motion-smoothing-fluidità-artificiale) (fluidità artificiale) **disattivato**. Sul [box o sul lettore](../settings/players.md#che-cosa-fare) attiva la voce che adatta la frequenza dei fotogrammi al film (*match frame rate*). Sulla TV lascia attiva la voce che mostra i film con un ritmo regolare (*Real Cinema* su LG, *Modalità Film* su Sony, chiamata *CineMotion* in America) |
| Film che ti sembrano ancora troppo a scatti, spesso su un OLED | Il livello più basso del motion smoothing, spesso chiamato *de-judder*. Inventa qualche fotogramma, quindi decidi tu. Aiuta anche un'immagine meno luminosa in una stanza buia |
| Sport ed eventi in diretta | Motion smoothing a piacere, salvato in un'altra modalità immagine |
| Videogiochi | Modalità gioco, con il VRR (frequenza di aggiornamento variabile) attivo |

## Il cinema va a 24, la TV a 50 o 60

Il cinema mostra **24 fotogrammi al secondo** (fps). ✅ Il numero risale al 1927 e nasce da un compromesso tra il sonoro e il costo della pellicola ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence)). La TV invece è nata seguendo la frequenza della rete elettrica: 60 al secondo in Nord America, 50 in Europa. Né 60 né 50 sono divisibili per 24, e i problemi cominciano da qui.

**Hz** (hertz) vuol dire "volte al secondo": una TV a 60 Hz aggiorna l'immagine 60 volte al secondo.

![Grafico di quanto restano sullo schermo sei fotogrammi di un film. A 60 Hz si alternano 50 e 33 millisecondi; a 120 Hz e a 48 Hz ogni fotogramma dura 42 millisecondi; a 50 Hz, con il film accelerato, ne dura 40](../assets/charts/cadence.svg)

✅ A 60 Hz ogni fotogramma andrebbe mostrato 2,5 volte. Non si può, quindi la TV li mostra a turno 3 volte e 2 volte (**3:2 pulldown**). Uno resta per 50 ms, il successivo per 33. Così una panoramica lenta avanza a passi irregolari. A 120 Hz ogni fotogramma è mostrato 5 volte e i passi tornano tutti uguali.

## Judder, stutter e che cosa puoi fare

✅ RTINGS distingue due effetti che spesso si confondono ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence)):

| | Judder | Stutter |
|---|---|---|
| Che cosa vedi | Passi irregolari | Passi regolari, ma li noti uno per uno |
| Causa | Fotogrammi mostrati per tempi diversi (3:2) | Solo 24 fotogrammi al secondo, su uno schermo che cambia immagine molto in fretta |
| Si può eliminare? | **Sì**: manda il film a 24 fotogrammi al secondo ("24p") a una TV che lo mostra con un ritmo regolare | **No**, puoi solo nasconderlo con il motion smoothing |
| Dove si nota di più | Box per lo streaming bloccati a 60 Hz | [TV OLED](09-tv-panels.md#movimento-nitido-o-fluido), immagini luminose |

Non sempre serve una TV a 120 Hz: molte TV a 60 Hz sanno scendere a 48 Hz per i film. ✅ In un gruppo di prove di RTINGS, 17 TV su 70 non riuscivano a eliminare il judder.

**Le serie europee a 25 fps** sono un caso più difficile. ✅ Secondo RTINGS, nessuna delle TV provate elimina del tutto il judder quando una serie a 25 fps arriva dentro un segnale a 60 Hz. Se il lettore [adatta la frequenza al contenuto](../settings/players.md#perché-il-lettore-conta), manda 50 Hz e il problema non si presenta.

**Più l'immagine è luminosa, più entrambi si notano.** ✅ In uno studio del 2019, un film a 24 fps sullo schermo poco luminoso di un cinema sembrava a scatti quanto uno a circa 31 fps su uno schermo quattro volte più luminoso ([Chapiro, Atkins e Daly](https://doi.org/10.1145/3338696); pochi spettatori, autori di Dolby). Ecco perché un film che al cinema era fluido può andare più a scatti su una TV luminosa.

<details markdown="1">
<summary>Per esperti: VRR, QMS e una contraddizione</summary>

- ⚠️ Un video presenta il **VRR** (frequenza di aggiornamento variabile) come la soluzione per i film ([video 34:33](https://youtu.be/CFol4HFxVec?t=2073)). Il VRR è nato per i videogiochi, dove i fotogrammi al secondo cambiano di continuo. Per i film serve che il lettore adatti la frequenza al contenuto.
- Una funzione imparentata, il **QMS** (HDMI 2.1a), usa il meccanismo del VRR per passare a 24p **senza lo schermo nero**, se sia il lettore sia la TV lo supportano.
- ⚠️ Un altro video consiglia il de-judder ([video 11:54](https://youtu.be/Ki1QMLMkt0A?t=714)) e più avanti dice di evitare il motion smoothing ([video 33:32](https://youtu.be/Ki1QMLMkt0A?t=2012)). È la stessa tecnologia, con intensità diverse.
- I direttori della fotografia limitano la velocità delle panoramiche anche per questi effetti. Un video cita un calcolatore per la velocità delle panoramiche su [phfx.com](https://phfx.com/tools/panSpeedCalc/), non più raggiungibile a novembre 2026.

</details>

## Tutti i modi di far entrare 24 immagini in una TV

Qualcuno deve sempre adattare il film allo schermo: il servizio, il box o la TV. Ognuno ha il suo modo, e ogni modo lascia il suo segno.

![Grafico con nove linee del tempo dello stesso quinto di secondo. In un segnale a 60 Hz, e per i film anche a 50 Hz, alcune immagini restano più di altre; alla frequenza giusta durano tutte uguali; l'interpolazione riempie i vuoti con immagini inventate; la fusione mescola due immagini; i fotogrammi neri si alternano alle immagini; un'immagine persa lascia sullo schermo la precedente per il doppio del tempo](../assets/charts/motion-methods.svg)

### Trova il tuo caso con due filmati

Apri [pan-24](../../assets/test-pack/0-start-here/06a-pan-24.mp4) dai nostri [file di prova](16-test-files.md#file-del-movimento), poi confrontalo con [faults-60](../../assets/test-pack/4-motion/faults-60.mp4), che mostra cinque difetti uno dopo l'altro.

| Che cosa vedi nella panoramica | Che cosa succede | Che cosa cambiare |
|---|---|---|
| Piccoli passi, tutti uguali | Il film arriva e viene mostrato com'è | Niente |
| Passi che zoppicano, come il difetto 1 | 24 immagini in un segnale a 60 Hz | Box: *adattamento della frequenza fotogrammi*. *Cinema reale*, *Film mode* o *CineMotion* sulla TV lo riparano solo su alcuni modelli |
| Passi regolari, ma due piccoli scatti al secondo | 24 immagini in un segnale a 50 Hz, comune in Europa | Box: *adattamento della frequenza fotogrammi* |
| Passi regolari a 24 e zoppicanti a 25, come il difetto 2 | 25 immagini in un segnale a 60 Hz | Box: *adattamento della frequenza fotogrammi*, o 50 Hz a mano mentre guardi |
| Fluido come una diretta, come il difetto 3 | Motion smoothing | Spegnilo, o usa il livello più basso |
| Bordi doppi, come il difetto 4 | Due immagini mescolate, o fotogrammi neri | Un altro lettore o un'altra app; spegni l'*inserimento di fotogrammi neri* |
| Un salto improvviso ogni tanto, come il difetto 5 | Immagini perse | Memoria interna al posto di USB o Wi-Fi; un altro lettore; riavvia |
| Un solo scatto ogni 40 secondi circa | Un film a 23,976 mandato a 24 | Niente: è innocuo |

### I metodi, uno per uno

| Metodo | Chi lo fa | Come funziona | Giudizio per i film |
|---|---|---|---|
| **Ripetizione regolare** | TV | Ogni immagine è mostrata 2, 3 o 5 volte: 24 a 48, 72 o 120 Hz; 25 a 50 o 100 | L'ideale: non si aggiunge niente |
| **3:2 pulldown** | Box o servizio | Le immagini sono mostrate a turno 3 e 2 volte, per riempire i 60 Hz | Irregolare, ma molte TV lo riparano |
| **24 in 50** | Box | Ogni immagine è mostrata due volte, ma due al secondo sono mostrate tre volte | Due piccoli scatti al secondo: cambia la frequenza |
| **25 in 60** | Box | Le immagini sono mostrate 3, 2, 3, 2 e 2 volte | Irregolare, e nessuna TV provata da RTINGS lo ripara del tutto |
| **Cambio di frequenza** (*adattamento della frequenza fotogrammi*) | Box, se l'app lo chiede | Il segnale stesso passa a 24, 50 o 60 Hz | La risposta migliore. Lo schermo può restare nero per un secondo o due |
| **QMS** | Box e TV insieme | Lo stesso cambio, senza lo schermo nero | Altrettanto buono, più comodo. Devono averlo tutti e due |
| **VRR** | Console o computer e TV | Lo schermo aspetta ogni immagine | Nato per i giochi; per i film è meglio adattare la frequenza |
| **Modalità film** (*Cinema reale*, *CineMotion*) | TV | Su molte TV riconosce lo schema 3:2 e mostra i 24 originali a passo regolare. Altre, come la UN7300 di LG, lo fanno solo se ricevono 24 Hz ([RTINGS](https://www.rtings.com/tv/reviews/lg/un7300/settings)) | Accesa, ma prima cambia la frequenza |
| **Cambio di velocità** | Servizio o canale TV, alcuni lettori | I 24 vanno a 25, il 4 % più veloci; o i 23,976 a 24, lo 0,1 % più veloci | Movimento regolare. Il primo accorcia il film e rende le voci più acute |
| **Fusione** (blending) | Convertitori, alcune app | Due immagini vicine vengono mescolate in una | Bordi sfocati e doppi. Da evitare |
| **Motion smoothing** (interpolazione, [MEMC](14-picture-processing.md#memc-il-motion-smoothing)) | TV, alcuni box | Fra un'immagine vera e l'altra ne vengono calcolate di nuove | Fluido, ma non è più il film. Spento |
| **Fotogrammi neri** (BFI, *LED Motion Clear*) | TV | La luce si spegne per un istante fra un'immagine e l'altra | Movimento più nitido, immagine più scura. Spenti |
| **Immagini perse** | Nessuno di proposito | Un apparecchio lento salta un'immagine | Un difetto: elimina la causa |

✅ Le due condizioni del box: con il metodo abituale di Android, un cambio che passa per lo schermo nero richiede **la tua impostazione** e **la richiesta dell'app** ([Android per sviluppatori](https://developer.android.com/media/optimize/performance/frame-rate)). Quindi l'impostazione può essere giusta e un film può zoppicare lo stesso, per colpa dell'app. Alcuni lettori, come Kodi, hanno un'impostazione propria.

✅ Il QMS tiene accesa l'immagine quando cambia solo il numero di fotogrammi al secondo, e per farlo usa il meccanismo del VRR ([HDMI Licensing Administrator](https://www.hdmi.org/spec21sub/quickmediaswitching)).

<details markdown="1">
<summary>Per esperti: i numeri dietro i metodi</summary>

- **3:2.** 60 ÷ 24 = 2,5. Le immagini restano a turno 50,0 e 33,3 ms: l'irregolarità si ripete 12 volte al secondo.
- **25 in 60.** 60 ÷ 25 = 2,4. Lo schema 3, 2, 3, 2, 2 dura 200 ms, quindi una piccola scossa torna cinque volte al secondo. Un chip può riconoscere anche questo schema, ma nessuna delle TV confrontate da RTINGS ha eliminato del tutto il judder.
- **24 in 50.** 50 − 2 × 24 = 2. Due volte al secondo un'immagine resta 60 ms invece di 40. L'altra via d'uscita è la velocità: 24 riprodotti a 25 sono il 4,2 % più veloci, e ogni immagine dura 40 ms. ✅ Kodi può farlo con *Sync playback to display*, che però disattiva il passthrough dell'audio ([Kodi](https://kodi.wiki/view/Settings/Player/Videos)).
- **23,976 e 24.** Molti film in streaming vanno a 24.000 ÷ 1.001 immagini al secondo. Se il box manda esattamente 24 Hz, un'immagine viene mostrata due volte ogni 1.001 ÷ 24 = 41,7 secondi. Il nostro [pan-23.976-long](../../assets/test-pack/4-motion/pan-23.976-long.mp4) dura tre minuti, abbastanza per vederlo quattro volte.
- **60 e 50.** Un filmato a 60 mandato in un segnale a 50 Hz perde dieci immagini al secondo. Prima di fidarti di *faults-60*, controlla che alla TV arrivino 60 Hz.
- **La modalità film** confronta le immagini vicine e cerca la traccia regolare delle copie ([brevetto US 8,619,187](https://patents.google.com/patent/US8619187B2/en)). Può perdere il ritmo per un momento, quindi viene dopo il cambio di frequenza.
- **Interpolazione, quanto è inventato.** A 60 Hz solo un'immagine su cinque viene dal film: le posizioni 0, 2, 4… del film cadono sulle posizioni 0, 5, 10… dello schermo. A 120 Hz quelle vere sono ancora una su cinque.
- **Fotogrammi neri e 24.** Con 60 lampi al secondo ogni immagine del film lampeggia due o tre volte. L'occhio segue il movimento e continua a muoversi fra un lampo e l'altro, quindi la stessa immagine cade su due o tre punti della retina: bordi doppi o tripli. 💬 Con un lampo per immagine i bordi sarebbero singoli, ma 24 lampi al secondo sfarfallerebbero in modo insopportabile. ✅ Il guadagno di nitidezza e la perdita di luce sono descritti da [TV Technology](https://www.tvtechnology.com/opinions/hd-monitors). ✅ Sugli OLED di LG e Samsung, con questa funzione accesa, la TV non elimina più il judder, a meno di aggiungere l'interpolazione ([RTINGS](https://www.rtings.com/tv/tests/motion/24p)).
- **Misuralo con un telefono.** Nei filmati *pan* si accende una casella per ogni immagine. Riprendile al rallentatore e conta per quanti fotogrammi del telefono resta accesa ognuna. Oppure scatta una foto con un tempo di posa di un secondo, con il telefono appoggiato: caselle uguali vogliono dire movimento regolare; caselle a turno più chiare e più scure vogliono dire 3:2.

</details>

## Interpolazione ed effetto telenovela

Il motion smoothing immagina fotogrammi che nessuno ha mai girato e li infila tra quelli veri. Il movimento diventa fluido e il film comincia a sembrare una diretta TV. In inglese si chiama *soap opera effect*, in italiano effetto telenovela: le soap opera erano girate in video, a 50 o 60 immagini al secondo 🎬 ([video 07:39](https://youtu.be/CFol4HFxVec?t=459)).

💬 A molti registi non piace. Rian Johnson l'ha paragonato a "diarrea liquida"; Tom Cruise e Christopher McQuarrie ci hanno fatto una campagna pubblica. È per questo che la Filmmaker Mode lo disattiva.

Può anche cancellare una scelta artistica. 🎬 In *Spider-Man - Un nuovo universo*, all'inizio Miles è animato a 12 pose al secondo, per far vedere che è ancora impacciato ([video 14:29](https://youtu.be/CFol4HFxVec?t=869)). Il motion smoothing riempie i vuoti.

**Novità del 2026:** con [Dolby Vision 2 e HDR10+ Advanced](04-hdr.md#i-nuovi-formati-dolby-vision-2-e-hdr10-advanced) è il film stesso a dire quanto motion smoothing usare.

## Angolo dell'otturatore: perché la scia fa parte del "look"

Di solito ogni fotogramma di un film viene esposto per metà del suo tempo: è l'**otturatore a 180°**, ✅ cioè 1/48 di secondo a 24 fps ([video 27:02](https://youtu.be/CFol4HFxVec?t=1622)). Le cose in movimento lasciano una leggera scia, e quella scia aiuta 24 immagini a sembrare un movimento.

🎬 Con esposizioni più brevi l'immagine diventa nitida e nervosa. *Salvate il soldato Ryan* usa un otturatore a 45°, circa 1/192 s, per lo sbarco ([video 28:41](https://youtu.be/CFol4HFxVec?t=1721)); *Il gladiatore* e *I figli degli uomini* hanno fatto qualcosa di simile.

## Perché la TV va a 50 o 60 Hz

<details markdown="1">
<summary>La storia, per i curiosi</summary>

- 🎬 Le prime TV legavano il numero di immagini alla rete elettrica, per evitare strisce visibili sullo schermo ([video 20:58](https://youtu.be/CFol4HFxVec?t=1258)).
- 🎬 Con il colore (1953) la frequenza americana diventò **59,94 Hz**, così i vecchi apparecchi in bianco e nero continuavano a funzionare ([video 22:07](https://youtu.be/CFol4HFxVec?t=1327)). La FCC approvò il sistema il 17 dicembre 1953. Negli Stati Uniti la maggior parte dei programmi passò al colore solo dal 1965, e le TV a colori superarono le altre nelle vendite solo nel 1972 ([Technology Connections](https://youtu.be/InrDRGTPqnE?t=629); per approfondire, [*How Analog Color TV Works*](https://youtu.be/dX649lnKAU0)).
- 🎬 In Europa i film in TV venivano **accelerati del 4 %**, da 24 a 25 fps: *Mamma, ho perso l'aereo* passò da circa 103 a 99 minuti ([video 11:21](https://youtu.be/Ki1QMLMkt0A?t=681)). Le voci diventavano più acute, a meno di correggere l'intonazione ([video 23:41](https://youtu.be/CFol4HFxVec?t=1421)).
- 🎬 *Friends* e *Seinfeld* furono girate su pellicola a 24 fps ([video 24:49](https://youtu.be/CFol4HFxVec?t=1489)). Per questo ne esistono versioni in HD.

</details>

## Perché 24 fps

<details markdown="1">
<summary>La storia, per i curiosi</summary>

- 🎬 I film muti non avevano una velocità fissa: spesso si girava a mano, tra 16 e 20 fps. Il sonoro ne richiedeva una costante ([video 12:24](https://youtu.be/CFol4HFxVec?t=744), [video 16:39](https://youtu.be/CFol4HFxVec?t=999)).
- ✅ A 24 fps, un minuto di pellicola 35 mm è lungo esattamente **90 piedi** (16 fotogrammi per piede) ([video 17:14](https://youtu.be/CFol4HFxVec?t=1034)).
- 🎬 I proiettori mostrano ogni fotogramma due o tre volte: la luce lampeggia 48 o 72 volte al secondo e l'occhio non se ne accorge ([video 12:24](https://youtu.be/CFol4HFxVec?t=744)).
- ⚠️ La "persistenza della visione" è una semplificazione, come ammette il video. Oggi il movimento apparente si spiega con il modo in cui il cervello collega immagini separate (*movimento beta*, *fenomeno phi*) ([video 11:17](https://youtu.be/CFol4HFxVec?t=677)).
- ⚠️ "Le nostre cineprese digitali non hanno il rolling shutter" ([video 28:41](https://youtu.be/CFol4HFxVec?t=1721)) è probabilmente un lapsus: quasi tutte le cineprese digitali ce l'hanno.

</details>

## I film con più fotogrammi al secondo

✅ *Lo Hobbit* (2012) è stato uno dei primi grandi film usciti con più fotogrammi al secondo, 48 fps, e ha diviso il pubblico: secondo alcuni aveva perso l'aspetto del cinema ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence), [video 18:17](https://youtu.be/CFol4HFxVec?t=1097)). I film di Ang Lee a 120 fps e alcune parti di *Avatar - La via dell'acqua* non hanno cambiato lo standard.

💬 Se è il regista ad aver *scelto* più fotogrammi al secondo, guardare il film così vuol dire rispettarlo.
