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
