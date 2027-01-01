# I pannelli delle TV: LCD, Mini-LED, OLED

> Che cosa fa bene il pannello della tua TV, che cosa fa male e quali impostazioni aiutano. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

Cerca il tuo pannello nella prima colonna. Se non sai quale sia, [ecco come scoprirlo](#quale-pannello-ho).

| Il tuo pannello | Che cosa aspettarti | Che cosa impostare |
|---|---|---|
| **LCD senza local dimming** | Di notte i neri sono grigi, soprattutto sui pannelli IPS e ADS | Di sera abbassa la [luminosità del pannello](../settings/settings-explained.md#luminosità-del-pannello) e metti una [luce debole dietro la TV](10-room-and-distance.md#una-luce-dietro-la-tv). Dall'HDR non aspettarti molto |
| **Mini-LED**, o qualsiasi LCD con zone | Neri profondi e molta luce; aloni intorno a sottotitoli e lampade | [Local dimming](../settings/settings-explained.md#local-dimming) al livello più alto, uno in meno se gli aloni ti disturbano. Siediti di fronte alla TV |
| **Mini-LED RGB**, venduto anche come Micro RGB o True RGB | Come sopra, con colori più intensi; gli aloni possono essere colorati | Come sopra. Lascia lo spazio colore su *Auto* e tieni i sottotitoli bianchi |
| **WOLED** (la maggior parte degli OLED LG, Philips e Panasonic) | Nero perfetto al buio, buono con un po' di luce. Nelle panoramiche i film possono sembrare a scatti | Il local dimming non c'è, quindi niente da regolare. Se le panoramiche ti disturbano, il livello più basso di [de-judder](../settings/settings-explained.md#motion-smoothing-fluidità-artificiale) |
| **QD-OLED** (molti OLED Samsung e alcuni Sony) | Al buio come il WOLED, con colori più intensi. Con la luce accesa i neri diventano grigi | Come per il WOLED, e tieni la luce lontana dallo schermo |
| **Qualsiasi OLED** | Si consuma lentamente dove un'immagine luminosa resta ferma per migliaia di ore | Varia quello che guardi, lascia attive le funzioni di cura del pannello, usa solo la [luminosità](../settings/settings-explained.md#luminosità-del-pannello) che ti serve |
| **Proiettore o laser TV** | Un'immagine enorme, ma il nero è scuro solo quanto la stanza | Prima il buio, poi le impostazioni |

In HDR lascia la luminosità del pannello al massimo, con qualsiasi tipo di TV, e scegli piuttosto il [tone mapping](../settings/settings-explained.md#tone-mapping-hdr), cioè il modo in cui la TV adatta le luci del film alle proprie. Conta soprattutto sulle TV meno luminose.

**Devi scegliere una TV per i film?** 💬 In una stanza buia, qualsiasi buon OLED. In una stanza luminosa, un Mini-LED con molte zone o un WOLED con un buono schermo antiriflesso. Se qualcuno siede molto di lato, un OLED. Più sotto trovi la [risposta completa](#quale-scegliere-per-i-film).

## Due modi di creare un'immagine

Un **LCD** ha una lampada dietro lo schermo, sempre al lavoro. Ogni pixel è una piccola persiana che lascia passare la luce o la blocca. Nessuna persiana chiude del tutto, quindi il nero è un grigio molto scuro.

Un **OLED** non ha lampade. Ogni pixel produce la propria luce, e un pixel nero è semplicemente spento.

![Schema del percorso della luce in quattro pannelli. Negli LCD e nei Mini-LED RGB una zona di LED illumina polarizzatori, cristalli liquidi e filtri colore, e l'ultimo polarizzatore ferma la luce di un pixel nero, tranne una piccola parte che sfugge. Nei WOLED e nei QD-OLED ogni pixel produce la propria luce e un pixel nero è spento. Il QD-OLED non ha il polarizzatore](../assets/charts/panel-layers.svg)

Disegno nostro, semplificato e non in scala, basato su [Huang e altri, 2020](https://doi.org/10.1038/s41377-020-0341-9), [RTINGS](https://www.rtings.com/tv/learn/panel-overview) e lo [smontaggio di un QD-OLED](https://displaydaily.com/palomaki-lights-up-in-blue-white-and-uv-the-qd-oled-structure/).

"TV LED" e "QLED" sono entrambi LCD. LED è la lampada; QLED di solito indica uno strato che migliora i colori ([RTINGS](https://www.rtings.com/tv/learn/panel-overview)). ❌ "Il QLED è un tipo di OLED" è un errore comune.

## In breve

| | LCD senza zone | Mini-LED | Mini-LED RGB | WOLED | QD-OLED |
|---|---|---|---|---|---|
| Nero al buio | Grigio | Profondo, con aloni | Profondo, con aloni | Perfetto | Perfetto |
| Nero con la luce accesa | Dipende dalla finitura dello schermo | Dipende dalla finitura dello schermo | Dipende dalla finitura dello schermo | Buono, il migliore tra gli OLED | Diventa grigio |
| Piccole alte luci | Deboli | Molto luminose | Molto luminose | Luminose | Luminose |
| Schermo tutto chiaro | Medio | Luminoso | Il più luminoso | Il più debole | Il più debole |
| Colori intensi e luminosi | Dipende dalla retroilluminazione | Buoni | Molto buoni | Buoni, più pallidi quando sono molto luminosi | Molto buoni |
| Visto di lato | VA male, IPS e ADS bene | VA male, IPS e ADS bene | VA male, IPS e ADS bene | Molto bene | Il migliore |
| Movimento | Un po' di scia | Un po' di scia | Un po' di scia | Nitido, i 24 fps sembrano più a scatti | Nitido, i 24 fps sembrano più a scatti |
| Burn-in | Mai visto nelle prove | Mai visto nelle prove | Non previsto, prove ancora in corso | Possibile | Possibile |
| Prezzo | Il più basso | Da basso ad alto | Da medio ad alto | Da medio ad alto | Da medio ad alto |

È il nostro riassunto delle misure e delle recensioni citate nelle sezioni che seguono. Un singolo modello può fare eccezione, quindi leggi la recensione della TV precisa che ti interessa.

## Nero, contrasto e aloni

### VA o IPS

Esistono due famiglie di LCD. I pannelli **VA** bloccano meglio la luce. I pannelli **IPS**, e gli **ADS** che gli somigliano, mantengono l'immagine anche visti di lato, ma il nero è più grigio ([RTINGS](https://www.rtings.com/tv/learn/ips-led-vs-va-lcd)).

Il **contrasto** dice quante volte il bianco è più luminoso del nero. Un tipico pannello VA arriva a circa 5.000:1, uno di tipo IPS a circa 2.000:1 ([Huang e altri, 2020](https://doi.org/10.1038/s41377-020-0341-9)). ✅ Tre TV VA del 2026, con il local dimming disattivato, hanno misurato 2.917:1, 4.540:1 e 4.894:1 (FlatpanelsHD: [Sony Bravia 9 II](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146), [Hisense UR9S](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1794468664), [TCL C8L](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1788246667)).

### Dove stanno le lampade

- **Edge LED:** una fila di LED lungo un bordo. Schermo sottile, luce poco uniforme e la [durata più breve](#quanto-durano).
- **Direct LED:** LED dietro tutto lo schermo, che lavorano tutti insieme.
- **Local dimming (full array):** LED dietro lo schermo, divisi in zone che abbassano la luce ognuna per conto proprio. Il **Mini-LED** è la stessa idea con tanti LED piccoli, quindi le zone possono essere migliaia.

⚠️ La scritta "Mini-LED" sulla scatola non garantisce nulla. RTINGS ha trovato una TV venduta come Mini-LED, con i LED sul bordo, il cui local dimming "non fa quasi niente" ([RTINGS](https://www.rtings.com/tv/learn/panel-overview)).

### Perché le cose luminose hanno un alone

Uno schermo 4K ha 8,3 milioni di pixel. Un buon Mini-LED ha una o duemila zone, quindi una sola zona serve migliaia di pixel. Per mostrare una stella si deve accendere tutta la zona, e i pixel neri intorno alla stella lasciano passare un po' di quella luce. È l'**alone**, in inglese **blooming**.

![Grafico del bagliore calcolato intorno a un punto di 5 millimetri a 1.000 nit su un LCD da 65 pollici. Con 72 zone si allarga di più di 15 centimetri per lato, con 1.530 zone di circa 4, con 20.736 zone di circa 1. Accanto al punto il bagliore è di circa 0,2 nit in tutti e tre i casi. Su un OLED è zero](../assets/charts/panel-halo.svg)

Calcolo nostro, con un modello basato su [Tan e altri, 2018](https://doi.org/10.1364/OE.26.016572). Il numero di zone è quello di TV reali; i 65 pollici e il contrasto di 5.000:1 sono uguali per tutte e tre.

- **Più zone** rendono l'alone più piccolo.
- **Un pannello con più contrasto** lo rende più debole.
- **Una buona elaborazione** conta quanto il numero di zone ([RTINGS](https://www.rtings.com/tv/tests/picture-quality/lighting-zones)).
- **Di lato** l'alone si nota di più ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146)).

✅ Anche una TV da 98 pollici con 20.736 zone mostrava aloni intorno a piccoli oggetti luminosi. Ognuna delle sue zone copre 400 pixel ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1781866966)).

<details markdown="1">
<summary>Per esperti: quante zone bastano, e perché i valori di contrasto non concordano</summary>

- **Il modello.** Ogni zona produce una macchia di luce uniforme, sfumata da una gaussiana con sigma pari a 0,4 volte la larghezza della zona. Il nero è la retroilluminazione divisa per il contrasto nativo: 1.000 / 5.000 = 0,2 nit. Le TV reali accendono un po' anche le zone vicine e frenano alcune alte luci, quindi gli aloni veri sono più larghi o più deboli.
- ⚠️ "Bastano 200 zone." Secondo Tan e altri, circa 200 zone rendono l'alone invisibile con un pannello da 5.000:1, ne servono circa 3.000 con 2.000:1, e con 1.000:1 non bastano nemmeno 10.000. Alla prova hanno partecipato 11 persone, con immagini simulate e telefoni tenuti a 25 cm. Per una TV da 65 pollici gli autori convertono il risultato dei 5.000:1 in 364 zone viste da 1,98 m e 858 da 1,29 m. Chi recensisce le TV vede ancora aloni con molte più zone, in scene più difficili.
- **Con il local dimming attivo, il contrasto dipende dall'immagine di prova.** La stessa Bravia 9 II ha dato 10.428:1 su una scacchiera ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146)) e 272.200:1 sull'immagine di RTINGS ([RTINGS](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled)). Confronta solo numeri dello stesso laboratorio.
- **Numero di zone.** 51 × 30 = 1.530 per la Bravia 9 II da 65 pollici, 60 × 34 = 2.040 per la TCL C8L da 65 pollici, 44 × 24 = 1.056 per la Hisense UR9S da 65 pollici (FlatpanelsHD). Le 72 zone sono quelle della Hisense H8G, una TV della prova di durata di RTINGS, contate [quando è stata smontata](https://www.rtings.com/tv/tests/longevity-burn-in-test-updates-and-results).

</details>

## Che cosa fa al nero una stanza illuminata

Al buio tutti gli OLED hanno lo stesso nero perfetto. Con le luci accese, lo schermo riflette una parte della luce della stanza, e quella luce si aggiunge al nero.

![Grafico del contrasto in base alla luce della stanza, per un bianco da 200 nit. A 10 lux un WOLED ha circa 57.000 a 1, un QD-OLED 8.200 e un LCD senza local dimming 4.500. A 100 lux hanno 5.700, 820 e 2.600. A 1.000 lux 570, 83 e 510](../assets/charts/panel-room-light.svg)

Calcolo nostro, a partire dai livelli del nero che [RTINGS](https://www.rtings.com/tv/learn/qd-oled-vs-woled) ha misurato a 1.000 lux, più o meno un soggiorno luminoso di giorno. Nelle case sono [più tipici](10-room-and-distance.md#la-luce-nella-stanza) circa 100 lux. ⚠️ La linea dell'LCD è una stima: abbiamo ipotizzato uno schermo che riflette poco quanto quello della LG G5.

✅ A 1.000 lux RTINGS ha misurato questi neri nel 2025:

| TV | Pannello | Nero a 1.000 lux |
|---|---|---|
| LG C5 | WOLED | 0,23 nit |
| LG G5 | WOLED, quattro strati | 0,35 nit |
| Samsung S95F | QD-OLED, opaco | 2,44 nit |

**Perché il QD-OLED è diverso.** Gli schermi WOLED hanno un **polarizzatore**, una pellicola che intrappola la luce in arrivo dalla stanza. I QD-OLED ne fanno a meno, per essere più luminosi. Così il nero diventa grigio, spesso con una sfumatura rosa o viola ([RTINGS](https://www.rtings.com/tv/learn/panel-overview)). La sera, a luci spente, la differenza sparisce.

**Lucido o opaco?** Uno schermo lucido riflette come uno specchio: vedi la lampada, ma il nero accanto resta scuro. Uno schermo opaco sparge il riflesso: la lampada non è nitida, ma il velo grigio è più esteso ([RTINGS](https://www.rtings.com/tv/learn/research/screen-finish-reflection-handling)). Spostare la lampada funziona meglio di entrambi.

<details markdown="1">
<summary>Per esperti: la formula, i riflessi e il polarizzatore</summary>

- **Formula.** Contrasto = (bianco + luce riflessa) / (nero del pannello + luce riflessa), come in [Chen, Tan e Wu, 2017](https://doi.org/10.1364/OE.25.033643). La luce riflessa cresce in proporzione ai lux sullo schermo, come nei grafici di RTINGS ([metodo](https://www.rtings.com/tv/tests/picture-quality/black-level-raise)).
- **Contano i lux sullo schermo, non sul divano.** La stanza di riferimento per il color grading ha circa 10 lux ([ITU-R BT.2035](https://www.itu.int/rec/R-REC-BT.2035)).
- **Riflettanza diffusa.** Se consideriamo lo schermo un diffusore perfetto, 2,44 nit a 1.000 lux corrispondono a circa lo 0,8 % e 0,35 nit a circa lo 0,1 % (π × nit / lux). I riflessi a specchio non sono inclusi: dipendono da ciò che c'è davanti alla TV.
- **Una controprova.** La LG G5 è certificata per un nero sotto 0,24 nit fino a 500 lux ([TechRadar](https://www.techradar.com/televisions/lg-g5-review)). La nostra linea dà 0,18 a 500 lux.
- **Il prezzo del polarizzatore** può arrivare a metà della luce, secondo notizie citate da [RTINGS](https://www.rtings.com/tv/learn/qd-oled-vs-woled). Sulle TV WOLED con uno strato di microlenti (MLA) il nero si alza un po' di più che su quelle senza ([RTINGS](https://www.rtings.com/tv/learn/research/screen-finish-reflection-handling)).
- ⚠️ "In una stanza luminosa il contrasto dell'OLED non serve a niente" è esagerato: i WOLED misurati mantengono più di 500:1 a 1.000 lux, se nello schermo non si specchia una lampada.

</details>

## Luminosità: una piccola lampada o un campo di neve

Ogni TV luminosa ha due valori di luminosità. Una piccola area bianca può essere molto luminosa. Quando tutto lo schermo è bianco, consumo e calore diventano un limite e la TV si abbassa da sola. Sugli OLED questa funzione si chiama **ABL** (*automatic brightness limiter*).

![Grafico della luminosità in HDR di sei TV del 2026, su tutto lo schermo e sul 10 per cento. Hisense UR9S 1.015 e 3.271 nit; Sony Bravia 9 II 933 e 3.974; TCL C8L 674 e 3.764; LG G6 471 e 2.481; Samsung S95H 458 e 2.704; Philips OLED811 271 e 1.570](../assets/charts/panel-brightness.svg)

✅ Misure di FlatpanelsHD nella modalità HDR più accurata di ogni TV: [Hisense UR9S](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1794468664), [Sony Bravia 9 II](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1791437146), [TCL C8L](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1788246667), [LG G6](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1777546841), [Samsung S95H](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1782798971), [Philips OLED811](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1787734361).

**Per i film conta meno di quanto sembri.** Le parti luminose di solito sono piccole, e lì un buon OLED ha luce in abbondanza. La luminosità a tutto schermo aiuta con la neve, lo sport e la luce del giorno.

⚠️ I numeri sulla scatola di solito sono più alti. LG Display ha annunciato 4.000 nit per il suo pannello a quattro strati del 2025 ([TechRadar](https://www.techradar.com/televisions/lg-displays-new-4-000-nit-four-stack-oled-panel-means-brighter-and-better-oled-tvs)); la LG G5, che lo usa, ha misurato 2.268 nit sul 10 % dello schermo in Filmmaker Mode ([TechRadar](https://www.techradar.com/televisions/lg-g5-review)).

## Colore

Oggi tutte le buone TV coprono quasi per intero il [P3](03-color.md#gamut-quali-colori), la gamma di colori usata dai film. Le differenze stanno nei colori molto luminosi e molto intensi.

- **LCD:** il colore dipende dalla retroilluminazione, non dal fatto che il pannello sia VA o IPS. I LED bianchi con fosfori comuni coprono circa il 50 % dell'ampia gamma BT.2020, quelli con un fosforo rosso migliore, il **KSF**, il 70–80 %, e i **punti quantici** l'80–90 % ([Huang e altri, 2020](https://doi.org/10.1038/s41377-020-0341-9)). I punti quantici sono cristalli minuscoli che trasformano la luce blu in rosso e verde puri.
- **WOLED:** i filtri tolgono una parte della luce bianca, quindi un quarto subpixel, bianco, aggiunge luminosità. I colori molto luminosi risultano più pallidi.
- **QD-OLED:** i punti quantici trasformano la luce blu in rosso e verde, senza subpixel bianco. I colori luminosi restano intensi.

✅ RTINGS confronta ogni TV con una TV ideale da 10.000 nit e gamma BT.2020. Ecco quanta parte ne copre ciascuna:

| TV | Pannello | Quota |
|---|---|---|
| Sony Bravia 9 II (2026) | Mini-LED RGB | [71,8 %](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled) |
| Samsung S95H (2026) | QD-OLED | [67,3 %](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled) |
| Samsung S95F (2025) | QD-OLED | [63,4 %](https://www.rtings.com/tv/learn/qd-oled-vs-woled) |
| LG G5 (2025) | WOLED, quattro strati | [53,4 %](https://www.rtings.com/tv/learn/qd-oled-vs-woled) |
| LG C5 (2025) | WOLED | [40,0 %](https://www.rtings.com/tv/learn/qd-oled-vs-woled) |

RTINGS aggiunge che, su TV calibrate, con i film normali non noterai grandi differenze.

### Mini-LED RGB e "Micro RGB"

Queste TV sostituiscono le lampade blu con lampade rosse, verdi e blu. **Restano LCD**, con zone e aloni. Lo scopo è un colore migliore, non un nero migliore. Sony chiama la sua versione *True RGB* ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)).

- ✅ **Molto luminose.** Nel 2026 anche la meno luminosa tra le Mini-LED RGB provate da RTINGS ha battuto l'OLED più luminoso con lo schermo tutto bianco ([RTINGS](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled)).
- ⚠️ **I colori possono mescolarsi.** Un dettaglio bianco, in una zona illuminata soprattutto di rosso, può diventare rossiccio. RTINGS lo chiama *color crosstalk*, e anche gli aloni possono essere colorati. I sottotitoli colorati peggiorano le cose, quindi tienili bianchi ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)). Quanto si nota dipende dal modello: per FlatpanelsHD sulla Bravia 9 II "non è un grosso problema".
- ❌ "Micro RGB è MicroLED": no. RTINGS dice che è la stessa cosa del Mini-LED RGB con un altro nome.
- **"SQD Mini-LED"** (TCL) è l'idea rivale: lampade blu con punti quantici migliorati. Per FlatpanelsHD la sua copertura del P3 è inferiore solo dell'1–2 % a quella delle TV RGB ([TCL C8L](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1788246667)).

<details markdown="1">
<summary>Per esperti: che cosa c'è dentro ogni pannello</summary>

- **Gli strati del WOLED.** I pannelli più vecchi sovrappongono strati che emettono blu, giallo e blu. I nuovi dividono il giallo in rosso e verde, e gli strati diventano quattro ([LG Display](https://www.lgdisplay.com/eng/technology/tandem-woled), produttore). I nomi: *Primary RGB Tandem*, *four-stack*. La generazione di mezzo usava tre strati più l'**MLA**, un foglio di lenti microscopiche che lascia uscire più luce; ai pannelli a quattro strati non serve più ([TechRadar](https://www.techradar.com/televisions/lg-displays-new-4-000-nit-four-stack-oled-panel-means-brighter-and-better-oled-tvs)).
- **Gli strati del QD-OLED.** Samsung Display dice che i suoi pannelli sono passati da quattro a cinque strati luminosi (*Penta Tandem*), con un'efficienza pari a 1,3 volte quella di prima e una durata doppia ([Guru3D](https://www.guru3d.com/story/samsung-display-brands-fivelayer-qdoled-as-pentatandem-premium-tech/)). ❓ Sono dati del produttore.
- ⚠️ **"Il QD-OLED non ha filtri colore."** Si legge spesso. Lo [smontaggio di una Samsung S95B del 2022](https://displaydaily.com/palomaki-lights-up-in-blue-white-and-uv-the-qd-oled-structure/) ne ha trovato uno sopra i punti quantici. Non è lui a creare i colori: elimina il blu rimasto e impedisce alla luce della stanza di eccitare i punti quantici.
- ⚠️ **Il Mini-LED RGB usa ancora i filtri colore.** Secondo alcuni articoli non servono più. FlatpanelsHD spiega che la zona dà luce colorata, ma il colore finale di ogni pixel lo fanno ancora i filtri.
- **Con l'RGB le zone sono meno.** RTINGS fa l'esempio di un chip che controlla 15.000 LED: sono 15.000 zone bianche, oppure 5.000 RGB.
- **Il crosstalk, misurato.** Una croce bianca aggiunta all'immagine di prova ha ridotto la gamma di colori di una Samsung R95H di circa il 6 %, e quella della più vecchia QN90F quasi per niente ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)).
- **"RGB" più economici.** Alcune TV non hanno LED rossi: la TCL RM7L usa blu, verde e blu, con un fosforo rosso su uno dei blu (RTINGS).

</details>

## Movimento: nitido o fluido

Un pixel OLED cambia quasi all'istante, mentre ai cristalli liquidi servono alcuni millisecondi. Per questo sport e giochi sono più nitidi su un OLED.

Con i film la stessa velocità è uno svantaggio. A 24 fotogrammi al secondo ogni immagine resta ferma per 42 ms, poi salta. Un LCD sfuma un po' il salto, un OLED lo mostra. È lo [stutter](02-frame-rate-and-motion.md#judder-stutter-e-che-cosa-puoi-fare), e ✅ RTINGS lo trova su ogni OLED ([RTINGS](https://www.rtings.com/tv/learn/rgb-mini-led-vs-oled)). Non è un difetto, e si nota di più nelle immagini luminose.

I pannelli VA hanno un problema tutto loro: i toni scuri cambiano lentamente e possono lasciare una scia ([RTINGS](https://www.rtings.com/tv/tests/motion/motion-blur-and-response-time)).

<details markdown="1">
<summary>Per esperti: perché un pixel veloce non elimina tutta la scia</summary>

Ogni TV moderna tiene ferma un'immagine fino alla successiva, mentre il tuo occhio continua a muoversi. Questo sfuma il movimento anche se il pixel è istantaneo. A 60 fotogrammi al secondo, la durata calcolata della scia è di 13,3 ms per un pixel ideale e di 13,5 ms per un LCD che risponde in 2 ms ([Huang e altri, 2020](https://doi.org/10.1038/s41377-020-0341-9)). Gli LCD più lenti fanno peggio.

</details>

## La TV vista di lato

I pannelli VA perdono contrasto e colore man mano che ti sposti di lato. IPS e ADS reggono meglio, gli OLED meglio di tutti, con il QD-OLED appena avanti ([RTINGS sugli angoli](https://www.rtings.com/tv/tests/picture-quality/viewing-angle), [sul QD-OLED](https://www.rtings.com/tv/learn/what-is-qd-oled)). Nessuna impostazione risolve il problema. Con una TV VA, metti i posti per il film di fronte e gira lo schermo verso di te.

## Schermi non uniformi e bande

- **Effetto schermo sporco** (*dirty screen effect*): macchie leggere su un colore uniforme, visibili quando l'inquadratura scorre su un campo da calcio o sul cielo. È più comune sugli LCD. Cambia da un esemplare all'altro e [nessuna impostazione lo corregge](https://www.rtings.com/tv/tests/picture-quality/gray-uniformity-dirty-screen-effect-dse).
- **Righe nel quasi nero** su alcuni OLED: guarda un'immagine grigio molto scuro in una stanza buia, finché puoi ancora restituire la TV.
- **Banding nelle sfumature scure** su alcuni WOLED con il pannello a quattro strati. FlatpanelsHD l'ha trovato sui modelli del 2025, e molto meno sulla [LG G6](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1777546841) con *Gradazione cromatica* (*Smooth Gradation*) al livello più basso. È una delle [eccezioni giustificate](../settings/settings-explained.md#miglioramenti-dellimmagine) alla regola "disattiva tutto".

Gran parte del banding che vedi è già nel film, non nel pannello ([perché](01-image-pipeline.md#il-banding-non-dipende-dal-gamut)).

## Il burn-in, senza panico

Il **burn-in** è un'usura non uniforme. Dove un logo luminoso resta per migliaia di ore, quei pixel invecchiano di più e ne rimane il fantasma.

✅ RTINGS ha tenuto accese 100 TV per quasi tre anni su un canale di notizie, alla luminosità massima. La maggior parte è arrivata a circa 18.000 ore, come dieci anni a cinque ore al giorno.

- **Tutti gli OLED hanno avuto burn-in**, soprattutto dove stavano la fascia delle notizie e il logo ([risultati](https://www.rtings.com/tv/learn/longevity-failures)).
- **Dove le immagini cambiavano, non c'era burn-in visibile** ([RTINGS, 2026](https://www.rtings.com/tv/learn/oled-burn-in-not-improved-as-expected)).
- ⚠️ **Non è chiaro se i modelli più nuovi siano più sicuri.** Dopo 10.500 ore, gli OLED del 2020–2023 non erano messi meglio di uno del 2017. Erano però molto più luminosi, e ognuno lavorava al proprio massimo.
- ❓ **Sui pannelli più recenti la domanda è aperta.** In una nuova prova, una Samsung S95H e una LG G6 mostravano già segni permanenti dopo circa 600 ore dello stesso canale di notizie ([RTINGS, 3 novembre 2026](https://www.rtings.com/tv/learn/longevity-3-0)). Si tratta di un solo esemplare per modello, in una prova volutamente dura.
- ❓ **Anche il sole diretto** potrebbe segnare un OLED, perfino da spento. In una rapida prova di RTINGS, 4,5 ore di luce ultravioletta hanno lasciato un anello, sparito dopo un ciclo di pulizia. Una prova lunga accanto a una finestra è appena cominciata ([RTINGS](https://www.rtings.com/tv/learn/longevity-3-0)). Nel frattempo, chiudi le tende quando il sole batte sullo schermo. 💬

**In pratica:** per film e serie RTINGS considera il burn-in improbabile. Il rischio è reale con le notizie tutto il giorno, il desktop di un computer o un solo gioco con elementi grafici fissi. In questi casi abbassa la luminosità, o scegli un LCD.

Non staccare la corrente a un OLED ogni notte. Il ciclo di pulizia parte in standby: le TV Sony lo avviano solo dopo quattro ore da spente ([RTINGS](https://www.rtings.com/tv/tests/longevity)).

## Quanto durano

✅ Nella stessa prova 20 TV si sono guastate del tutto e 24 in parte ([RTINGS, 2025](https://www.rtings.com/tv/learn/longevity-failures)).

| Tipo | Che cosa è successo |
|---|---|
| OLED | Pochi guasti, a parte il burn-in. RTINGS conclude che sono i più longevi |
| LCD con zone (full array) | Circa il 25 % ha avuto guasti ai LED, spesso in una sola zona |
| LCD senza local dimming, edge o direct | Quasi il 60 % si è guastato, in tutto o in parte |

Dopo 10.000 ore, 7 TV edge LED su 11 avevano macchie visibili, contro 14 degli altri 71 LCD ([RTINGS](https://www.rtings.com/tv/learn/research/thin-lcd-tvs-break-faster-under-prolonged-use)). La causa è il calore concentrato in un bordo sottile. Il prezzo non permetteva di prevedere la durata.

Ricorda i limiti della prova: un solo esemplare per modello, sempre alla luminosità massima. Una luminosità più bassa significa meno calore e meno usura, su qualsiasi TV.

## Consumi

- L'etichetta europea indica **due classi**, una per i video normali e una per l'HDR. In HDR il consumo può raddoppiare ([Commissione europea](https://energy-efficient-products.ec.europa.eu/product-list/electronic-displays_en)).
- La classe confronta il consumo con la **superficie dello schermo**: una TV grande può avere una classe migliore di una piccola e consumare comunque di più. Guarda i kWh.
- La prova si fa con la TV [come esce dalla scatola](../settings/settings-explained.md#risparmio-energetico-e-sensore-di-luce), cioè spesso in una modalità poco luminosa. Una modalità cinema può consumare di più.
- ✅ A parità di dimensioni, gli OLED del 2025–2026 consumano circa il 33 % in meno di quelli del 2020–2021 ([RTINGS](https://www.rtings.com/tv/learn/oled-burn-in-not-improved-as-expected)).

## Proiettori, laser TV e MicroLED

**Proiettori.** Danno un'immagine molto grande. Lo schermo però è bianco: qualsiasi luce della stanza ci finisce sopra e diventa il nero del tuo film. Secondo il nostro calcolo, un proiettore da 2.000 lumen su uno schermo normale da 100 pollici dà circa 230 nit, e bastano 10 lux di luce nella stanza per portare il nero a circa 3 nit. Il contrasto scende a circa 70:1. In una stanza davvero buia un buon proiettore è una gioia; con le luci accese vince una TV.

Una **laser TV** è un proiettore che sta a pochi centimetri dalla parete e usa un laser come lampada. TechRadar ne ha confrontata una di Hisense con una TV Mini-LED da 100 pollici: ha preferito il proiettore per i film scuri con le tende chiuse, la TV con le tende aperte ([TechRadar, 2024](https://www.techradar.com/televisions/home-theater/want-a-big-home-theater-screen-on-a-budget-i-tested-a-100-inch-tv-and-a-100-inch-ultra-short-throw-projector-side-by-side-and-heres-what-i-learned)). 💬 È il giudizio di una sola persona, a occhio.

Il **MicroLED** ha un LED minuscolo per ogni subpixel, oltre 24 milioni su uno schermo 4K. Si spegne pixel per pixel, come un OLED ([RTINGS](https://www.rtings.com/tv/learn/what-is-rgb-mini-led)). È anche carissimo: i modelli Samsung del 2024 partivano da 110.000 dollari ([Engadget](https://www.engadget.com/a-110000-microled-tv-in-this-economy-144340352.html)).

<details markdown="1">
<summary>Per esperti: i conti del proiettore</summary>

Uno schermo 16:9 da 100 pollici misura 2,21 × 1,25 m, cioè 2,76 m². Per uno schermo bianco opaco con guadagno 1, nit = lumen / (π × area): 2.000 / (3,14 × 2,76) ≈ 231. Per la luce della stanza vale nit = lux / π, quindi 10 lux diventano 3,2 nit. Il contrasto è (231 + 3,2) / 3,2 ≈ 74:1, senza contare il nero del proiettore stesso. Gli schermi scuri che respingono la luce laterale fanno meglio; di quanto, non l'abbiamo verificato ❓.

</details>

## Quale pannello ho?

1. **Cerca il modello esatto** in una recensione. Il pannello può cambiare con la dimensione. ✅ La Samsung S95H del 2026 è QD-OLED nelle versioni da 55, 65 e 77 pollici, ma WOLED in quelle da 48 e 83 ([FlatpanelsHD](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1782798971)).
2. **In Europa, inquadra il codice QR** dell'etichetta energetica. La banca dati pubblica che si apre indica anche la tecnologia del pannello ([Commissione europea](https://energy-efficient-products.ec.europa.eu/product-list/electronic-displays_en)).
3. **LCD o OLED?** Mostra un'immagine nera in una stanza buia. Se lo schermo emette un bagliore, è un LCD. Anche un LCD con zone può diventare del tutto scuro: aggiungi un piccolo oggetto bianco e cerca l'alone.
4. **VA o IPS?** Spostati di lato. Se i colori sbiadiscono in fretta, probabilmente è VA.
5. **WOLED o QD-OLED?** Fotografa un'area bianca da molto vicino. Subpixel a triangolo: QD-OLED. Subpixel in fila: WOLED ([RTINGS](https://www.rtings.com/tv/learn/what-is-qd-oled)).

## Quale scegliere per i film

💬 Il nostro consiglio, in base alle misure qui sopra:

| La tua situazione | Cerca | Evita |
|---|---|---|
| Guardi la sera a luci spente | Qualsiasi OLED, WOLED o QD-OLED | LCD senza local dimming |
| La sera tieni accesa qualche lampada | WOLED, o QD-OLED con le lampade lontane dallo schermo | IPS o ADS senza zone |
| Soggiorno luminoso, soprattutto di giorno | Mini-LED con molte zone, o un WOLED luminoso | QD-OLED, se i neri grigi ti disturbano |
| Posti molto di lato | OLED | VA |
| Notizie o computer sullo schermo tutto il giorno | Mini-LED o un altro LCD con zone | OLED |
| Spesa contenuta | Un LCD con vero local dimming (full array) | TV edge LED; "HDR" e "Mini-LED" come semplici scritte |

**Poi controlla quattro misure** in una recensione del modello esatto: contrasto con il local dimming attivo, luminosità sul 10 % e sul 100 % dello schermo, livello del nero in una stanza illuminata, copertura del P3. La [scritta HDR sulla scatola](04-hdr.md#la-scritta-hdr-sulla-scatola) non te ne dice nessuna.

Uno schermo più grande nel posto giusto può contare più del tipo di pannello, e anche il pannello migliore ha bisogno della [modalità immagine giusta](../settings/settings-explained.md#modalità-immagine).
