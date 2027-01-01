# Colore: punto di bianco, gamma, gamut

> Che cosa fa ogni impostazione del colore e perché i film richiedono certi valori. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

| Impostazione | Per i film | Perché |
|---|---|---|
| [Temperatura colore](../settings/settings-explained.md#temperatura-colore) | L'opzione neutra più calda: *Caldo 2* (Warm 2), *Caldo 40* o *50* (LG), *Esperto 1* (Sony) | I film sono fatti per un bianco chiamato [D65](#bianco-perché-d65), che accanto a una TV esposta in negozio sembra giallino |
| [Gamma](../settings/settings-explained.md#gamma) | BT.1886 o 2.4 in una stanza buia, 2.2 con le luci accese | Decide [quanto sono luminose le ombre](#gamma-perché-il-nero-conta-più-del-bianco) |
| [Spazio colore](../settings/settings-explained.md#miglioramenti-dellimmagine), detto anche gamut | Auto | Così la TV usa [i colori](#gamut-quali-colori) con cui il film è stato fatto |

Poi guarda qualche minuto di film prima di giudicare: all'inizio l'immagine ti sembrerà troppo calda, ma gli occhi si adattano.

## Tre regole che lo schermo deve rispettare

Un film è una lista di numeri. Per ritrasformarli nell'immagine approvata dal regista, la TV deve usare le stesse tre regole dello studio:

1. **quale bianco**: D65, per tutti i video destinati alla casa;
2. **quali rosso, verde e blu**: il [gamut](#gamut-quali-colori), per esempio Rec.709 o P3;
3. **quale curva** tra il segnale e la luce: il [gamma](#gamma-perché-il-nero-conta-più-del-bianco) per il video normale (SDR), [PQ o HLG](04-hdr.md#le-curve) per l'HDR.

## Bianco: perché D65

La luce del giorno cambia con l'ora, la stagione e il luogo. Per questo l'industria ha scelto una "luce diurna media" uguale per tutti: il **D65**, circa 6500 K. (*K*, kelvin, è l'unità che descrive la tinta del bianco: un numero basso è giallino, uno alto tende al blu.) ✅ È il bianco del video HD ([ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf)), del 4K ([ITU-R BT.2020](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2020-2-201510-I!!PDF-E.pdf)) e dell'HDR ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100)).

In modalità *Vivid* o Standard le TV usano un bianco molto più blu. In negozio sembra più luminoso, ma tinge ogni scena.

<details markdown="1">
<summary>Per esperti: altri bianchi, di ieri e di oggi</summary>

- ✅ Il primo sistema americano a colori (NTSC) era definito con un bianco diverso, l'illuminante C. Nel 1998 i monitor degli studi americani usavano ormai il D65, mentre quelli giapponesi erano regolati a **9300 K**, un bianco molto più blu ([ITU-R BT.470-6](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.470-6-199811-S!!PDF-E.pdf)).
- ❓ Un video divulgativo dice che le emittenti giapponesi "facevano contenuti più caldi per compensare" ([video 08:42](https://youtu.be/Ki1QMLMkt0A?t=522)). Non abbiamo trovato nessuna fonte che lo confermi.
- ❓ Lo stesso video dice che le TV preferivano il blu perché era il colore più facile da rendere luminoso con i vecchi tubi. La spiegazione più comune è un'altra: i bianchi freddi sembrano semplicemente più luminosi.
- ⚠️ Il cinema digitale usa un bianco un po' diverso, intorno a 6300 K. Le versioni per la casa vengono convertite a D65.

</details>

## Perché l'occhio non sa giudicare il bianco

Un foglio sembra bianco sotto una lampada calda e anche alla luce del giorno, eppure riflette luci molto diverse. La vista regola di continuo la sua idea di bianco sulla luce che hai intorno. Si chiama **adattamento cromatico**.

✅ È veloce. In un esperimento l'adattamento era completo al 90 % circa dopo **60 secondi** ([Fairchild e Reniff, 1995](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-12-5-824)). Quindi l'impressione di giallo che dà un bianco corretto dovrebbe sparire in pochi minuti. Per cambiare un'abitudine può volerci di più. 💬

Ne seguono tre consigli:

1. **Non regolare il bilanciamento del bianco a occhio.** I tuoi occhi accettano quasi tutto. Anche una misura approssimativa, come quella di un'[app per il telefono](08-calibration.md), è meglio.
2. **Aspetta prima di giudicare** una nuova temperatura colore.
3. **La luce della stanza cambia l'immagine.** Una lampada calda fa sembrare lo schermo più blu.

🎬 Un video divulgativo mostra l'effetto dal vivo: cambia pian piano il proprio bianco, e chi guarda non se ne accorge ([video 09:14](https://youtu.be/Ki1QMLMkt0A?t=554)).

## Perché due TV identiche in Filmmaker Mode non sono uguali

La Filmmaker Mode *punta* al D65, ma ogni pannello esce dalla fabbrica un po' diverso dagli altri 🎬 ([video 14:34](https://youtu.be/Ki1QMLMkt0A?t=874)). Colmare quest'ultima distanza è il compito della [calibrazione](08-calibration.md). È anche il motivo per non copiare i numeri del bilanciamento del bianco da un'altra TV, nemmeno dello stesso modello.

L'errore si misura in **ΔE** ("delta E"): la distanza tra il colore che dovresti vedere e quello che vedi. ✅ La versione dell'ITU è costruita in modo che **1 sia la più piccola differenza che può essere visibile** in condizioni critiche ([ITU-R BT.2124](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2124-0-201901-I!!PDF-E.pdf)). 💬 Chi recensisce le TV usa quasi sempre una formula più vecchia, ΔE 2000, e considera buona una media sotto 3. [Che cosa significano i numeri](08-calibration.md#quanto-errore-riesci-a-vedere).

<details markdown="1">
<summary>Per esperti: due affermazioni su queste differenze</summary>

- ⚠️ Un video attribuisce le differenze ai "LED e ai cristalli in cui crescono i pannelli LCD". La spiegazione è approssimativa. Le differenze esistono, ma nascono dalle variazioni di LED, quantum dot, materiali OLED e filtri.
- ⚠️ Lo stesso video fa corrispondere "ΔE 2" a "circa 6200 K". ✅ Secondo i nostri calcoli un bianco a 6200 K dista dal D65 2,8 in ΔE 2000, o 3,0 in ΔE ITP; ΔE 2 corrisponde a circa 6290 K ([tabella](08-calibration.md#quanto-errore-riesci-a-vedere)). Probabilmente il video confonde un errore medio con quello di un singolo punto.

</details>

## Gamut: quali colori

Uno schermo ottiene ogni colore mescolando un rosso, un verde e un blu. Più questi tre sono puri, più colori può mostrare. L'insieme di quei colori è il **gamut**. Attenzione ai menu in italiano: sulle TV LG il gamut si chiama *Gamma colore*, ma non ha niente a che fare con il [gamma](#gamma-perché-il-nero-conta-più-del-bianco).

![Grafico di tre gamut dentro l'insieme dei colori visibili. Rec.709 copre il 34 per cento del diagramma, P3 il 45 per cento, Rec.2020 il 63 per cento](../assets/charts/gamut.svg)

| Gamut | Quota del diagramma | Dove si usa |
|---|---|---|
| Rec.709 (stessi colori dell'sRGB) | 34 % | HD, video normale, web |
| P3 | 45 % | Cinema digitale e quasi tutti i film HDR, dentro un segnale Rec.2020 |
| Rec.2020 | 63 % | Il "contenitore" di 4K e HDR; che noi sappiamo, nessuna TV lo copre tutto |

✅ Le quote sono un nostro calcolo, fatto con i primari indicati negli standard e con i [dati della CIE](https://doi.org/10.25039/CIE.DS.mifmy4x4). ⚠️ Confrontano aree su una mappa che allarga i verdi, quindi non vogliono dire "il 34 % dei colori che vedi".

**Sulla tua TV:** lascia lo spazio colore su *Auto*. Con *Native*, *Wide* o *Extended* il video normale viene stirato su tutto quello che il pannello sa fare: pelle arancione e prati fosforescenti.

<details markdown="1">
<summary>Per esperti: fonti e date</summary>

- Primari: [BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf), [BT.2020](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2020-2-201510-I!!PDF-E.pdf), e Display P3 in [CSS Color 4](https://www.w3.org/TR/css-color-4/). Sul diagramma CIE 1976, più uniforme, le quote diventano 33, 42 e 57 %.
- 🎬 Il Rec.709 descrive quello che gli schermi sapevano fare quando fu scritto ([video 12:27](https://youtu.be/6hAVA6_Sczs?t=747)). ⚠️ La prima versione è del 1990; il video indica un anno successivo.

</details>

## Gamma: perché il nero conta più del bianco

L'occhio nota le piccole differenze nei toni scuri molto più che in quelli chiari. Per questo il video non distribuisce la luce in modo uniforme: riserva più valori alle ombre. La TV poi applica la curva opposta, il **gamma**, per trasformare di nuovo il segnale in luce.

Un gamma **più alto** dà ombre e toni medi **più scuri**. Il nero e il bianco restano dove sono.

![Grafico della luce in funzione del segnale, per il 30 per cento più scuro del segnale. Il gamma 2.2 sta sempre sopra il gamma 2.4: con il segnale al 20 per cento, 2,9 nit contro 2,1](../assets/charts/gamma.svg)

| Segnale | Gamma 2.4 | Gamma 2.2 | Differenza |
|---|---|---|---|
| 10 % | 0,40 nit | 0,63 nit | +58 % |
| 20 % | 2,1 nit | 2,9 nit | +38 % |
| 50 % | 19 nit | 22 nit | +15 % |

✅ Nostro calcolo, per uno schermo con il bianco a 100 nit. (Il *nit* è l'unità che misura la luminosità di uno schermo.)

### 2.4 o 2.2?

- **2.4, o BT.1886, per una stanza buia.** ✅ 2.4 è l'esponente della curva di riferimento per i monitor da studio ([ITU-R BT.1886](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1886-0-201103-I!!PDF-E.pdf)).
- **2.2 per una stanza con le luci accese.** La luce della stanza nasconde i dettagli scuri e 2.2 ne recupera una parte. I colorist del cinema hanno approvato una [correzione dello stesso tipo](#perché-la-filmmaker-mode-sembra-scura) per l'HDR.

<details markdown="1">
<summary>Per esperti: che cosa dicono gli standard, e il BT.1886 sulle TV LCD</summary>

- **BT.709** definisce la curva della *telecamera*, non quella dello schermo. Per anni nessuno standard ha detto come doveva rispondere una TV. Lo ha fatto **BT.1886** nel 2011, copiando il comportamento dei tubi catodici.
- **BT.1886 non è sempre 2.4.** ✅ La sua formula tiene conto del livello del nero dello schermo. Con un nero perfetto è esattamente 2.4. Quando il nero è un po' luminoso, come su molte TV LCD, alza la parte bassa della curva per non far sparire le ombre. Per questo è la scelta più sicura in una stanza buia con un LCD a basso contrasto.
- **sRGB** (HP e Microsoft, 1996) usa una curva vicina a 2.2, pensata per uffici illuminati.
- ✅ Anche chi lavora in televisione ha osservato l'effetto della luce nella stanza: nelle prove della BBC, più l'ambiente era luminoso, più basso era il gamma preferito ([ITU-R BT.2390](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2390-9-2021-PDF-E.pdf), sezione 6.2). Le prove riguardavano un sistema HDR: confermano la direzione, non il valore esatto di 2.2.
- ❌ Luogo comune: "il Rec.709 ha introdotto la famosa curva 2.2 poi copiata dall'sRGB" ([video 15:12](https://youtu.be/6hAVA6_Sczs?t=912)). Vedi il primo punto.
- ❌ Luogo comune: "bianco all'1 % = 63/255" ([video 14:37](https://youtu.be/6hAVA6_Sczs?t=877)). Con gamma 2.2 è circa 31, con 2.4 circa 37. L'idea, cioè più gradini per le ombre, è giusta.
- ⚠️ I video contano spesso da 0 a 255. Di norma il segnale video usa i valori **da 16 a 235** ([Limited range](../settings/settings-explained.md#livello-del-nero-hdmi-range)).

</details>

## L'ambiente di visione di riferimento

I film vengono approvati in una stanza poco illuminata e controllata. ✅ L'ITU ne descrive una in [BT.2035](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2035-0-201307-I!!PDF-E.pdf):

| Elemento | In studio | A casa |
|---|---|---|
| Luce nella stanza | 10 lux (il *lux* misura la luce che cade su una superficie; in uno studio su 50 case la media era [108](10-room-and-distance.md#la-luce-nella-stanza)) | Luci spente o molto basse, nessun riflesso sullo schermo |
| Bianco dello schermo | 100 nit | [Luminosità del pannello](../settings/settings-explained.md#luminosità-del-pannello) abbastanza bassa da non dare fastidio al buio |
| Parete dietro lo schermo | D65; in BT.2035 (2013) ha il 10 % della luminosità del bianco, 5 nit fissi nel più recente [SMPTE ST 2080-3](https://pub.smpte.org/doc/st2080-3/20170413-pub/st2080-3-2017.pdf) (2017) | Una [luce neutra e molto debole](10-room-and-distance.md#una-luce-dietro-la-tv) dietro la TV, circa 5 nit |
| Distanza di visione (HD) | 3,2 volte l'altezza dell'immagine, un angolo di 31° | Circa 2,6 m per una TV da 65"; [da 2,0 a 2,7 m](10-room-and-distance.md#che-cosa-fare) va bene |

**Una luce dietro la TV** rende meno visibili i neri grigi e dà all'occhio un riferimento neutro. Sceglila vicina a 6500 K e tienila molto bassa. [Come sceglierla e regolarla](10-room-and-distance.md#una-luce-dietro-la-tv).

<details markdown="1">
<summary>Per esperti: i limiti di queste prove</summary>

- BT.2035 riguarda i monitor professionali. Dice che gli schermi per il pubblico non vanno usati per valutazioni professionali: a casa ci si può solo avvicinare.
- SMPTE ST 2080-3 (2017) prevede dietro lo schermo 5 nit invece del 10 % del bianco, e spiega perché ([Stanza](10-room-and-distance.md#una-luce-dietro-la-tv)).
- ❓ Queste luci vengono spesso vendute come rimedio per gli occhi stanchi. I tre studi che abbiamo trovato sono piccoli e non concordano ([Occhi stanchi](10-room-and-distance.md#occhi-stanchi)).
- 🎬 Gli studi vanno oltre: la sala di un colorist ha le pareti dipinte con una speciale vernice neutra ([video 03:12](https://youtu.be/Ki1QMLMkt0A?t=192)).

</details>

## Perché la Filmmaker Mode sembra scura

Perché mostra il film come è stato approvato, cioè in una stanza quasi buia. Con le luci accese gli occhi si adattano a un ambiente più luminoso e i dettagli scuri scendono sotto la soglia di ciò che riesci a vedere. ✅ Il gruppo che ha creato la Filmmaker Mode la indica come la **principale causa di lamentele** ([UHD Alliance, ottobre 2025](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf)).

Che cosa aiuta, in quest'ordine:

1. abbassa le luci della stanza;
2. alza la [luminosità del pannello](../settings/settings-explained.md#luminosità-del-pannello) (SDR);
3. passa dal gamma 2.4 al 2.2.

Alzare la saturazione o attivare il contrasto dinamico non compensa la luce della stanza: cambia il film.

<details markdown="1">
<summary>Per esperti: la correzione integrata in alcune TV dal 2025 in poi</summary>

✅ La Filmmaker Mode 1.1 può correggere da sola l'effetto della luce nella stanza. Dallo stesso documento:

- lavora sul segnale HDR, **dopo** il tone mapping;
- applica un esponente di gamma inferiore a 1 tra il nero e il bianco dello schermo: nero, alte luci, punto di bianco e colori restano uguali, si schiariscono solo i toni scuri e medi;
- i valori li hanno scelti dei colorist di Hollywood in una prova di confronto visivo, e li hanno verificati 31 membri di due associazioni professionali (ASC e Colorist Society).

| Luce intorno alla TV (nit) | 5 | 10 | 20 | 40 | 80 | 160 | 320 | 500 |
|---|---|---|---|---|---|---|---|---|
| Esponente | 1,0 | 0,980 | 0,954 | 0,913 | 0,859 | 0,794 | 0,715 | 0,668 |

Quindi per le stanze luminose i professionisti hanno approvato una correzione **del solo gamma**. Passare da 2.4 a 2.2 su una TV senza questa funzione segue lo stesso principio, anche se il documento non prova questo passaggio.

</details>

## Come vediamo i colori, in un paragrafo

🎬 L'occhio ha tre tipi di coni, con sensibilità che si sovrappongono. Ogni colore che vediamo è un rapporto tra le loro risposte. Per questo miscele di luce diverse possono sembrare identiche, e per questo bastano tre primari ([Captain Disillusion, *CD / Color*, 2020](https://youtu.be/FTKP0Y9MVus?t=64)). Anche nei file dei film il colore ha una risoluzione più bassa della luminosità (4:2:0), perché i dettagli di colore li vediamo meno nitidi. ⚠️ Di quanto, è ancora discusso: in un [esperimento del 1985](https://pmc.ncbi.nlm.nih.gov/articles/PMC1193381) il dettaglio di colore spariva a 11-12 cicli per grado, circa 23 pixel per grado; uno [del 2025](10-room-and-distance.md#quando-il-4k-si-vede-davvero) ha misurato 89 pixel per grado per rosso e verde, 53 per giallo e viola e 94 per bianco e nero. ⚠️ Secondo Captain Disillusion il motivo è che i bastoncelli sono più numerosi dei coni, ma alla luce del giorno i bastoncelli non lavorano quasi.

## Perché i film recenti "sembrano spenti"

Un'immagine poco satura in Filmmaker Mode può essere **voluta**. Prima di "aggiustarla" con la saturazione, guarda la stessa scena in un'altra versione, oppure leggi che cosa ha detto il direttore della fotografia.

<details markdown="1">
<summary>Affermazioni sui film recenti, verificate</summary>

- 💬 Un video dà la colpa a una post-produzione troppo breve e alle troppe versioni da preparare ([video 30:49](https://youtu.be/Ki1QMLMkt0A?t=1849)).
- ✅ Le versioni sono davvero più di una: Netflix chiede prima il color grading in HDR, poi una versione SDR ricavata da quello ([Netflix](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360000599948-Dolby-Vision-HDR-Mastering-Guidelines)).
- ✅ Due casi citati dal video sono documentati: le correzioni al teaser di *Harry Potter* di HBO ([Collider](https://collider.com/hbo-harry-potter-series-footage-change/)) e i commenti del regista sui colori di *Wicked* ([Variety](https://variety.com/2024/film/news/wicked-color-grading-desaturated-director-jon-m-chu-1236222065/)).
- 💬 Che Hollywood tolga colore ai film "per non sembrare una pubblicità di TV" è un'ipotesi del video.

</details>
