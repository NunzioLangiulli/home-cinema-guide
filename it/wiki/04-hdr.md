# HDR

> Che cosa cambia con l'HDR, perché può sembrare scuro e che cosa vogliono dire i nomi dei formati. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

1. Usa la **Filmmaker Mode** o la modalità **Cinema**. La TV tiene impostazioni separate per l'HDR, quindi regolale mentre va un film in HDR. All'avvio del film compare per un attimo una scritta (*HDR*, *HDR10+* o *Dolby Vision*).
2. Lascia **luminosità del pannello e contrasto ai valori HDR di fabbrica**, di solito il massimo. In HDR è il film a dire quanto deve essere luminoso ogni punto.
3. Se il film ti sembra troppo scuro, per prima cosa abbassa le luci della stanza. Poi prova l'impostazione del [tone mapping](../settings/settings-explained.md#tone-mapping-hdr): con *On*, *Active* o *Dinamico* (Dynamic) l'immagine è più luminosa, ma meno fedele al film.
4. Non compare nessuna scritta? Di solito dipende [dall'abbonamento, dalla porta o dal lettore](../settings/players.md#perché-il-film-è-in-sdr-in-hd-o-in-stereo).
5. Non scegliere una TV per il logo HDR sulla scatola. Guarda le [misure](#la-scritta-hdr-sulla-scatola).

💬 Una buona immagine normale (SDR) batte un HDR scadente. Su una TV che non è molto luminosa e non ha il [local dimming](../settings/settings-explained.md#local-dimming), l'HDR aggiunge poco.

## Che cosa aggiunge l'HDR

HDR vuol dire *high dynamic range*, gamma dinamica ampia: c'è più distanza tra il punto più scuro e il più luminoso. Il video normale si chiama SDR. La luminosità si misura in **nit**: una pagina bianca su una TV, di sera, ne ha circa 100.

- **Alte luci più luminose:** riflessi, lampade, il sole.
- **Più colori:** i film possono usare il gamut [P3](03-color.md#gamut-quali-colori), più ampio.
- **Gradini più fini:** 10 bit per colore invece di 8, quindi nei cieli si vede meno [banding](01-image-pipeline.md#il-banding-non-dipende-dal-gamut).

**HDR non vuol dire "tutto più luminoso".** ✅ In uno studio sui primi film in HDR, i volti negli interni avevano in media 17 nit nella versione HDR e 15 in quella SDR ([ITU-R BT.2408](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2408-7-2023-PDF-E.pdf), allegato 1). La luce in più va alle alte luci. Per un foglio di carta bianco l'ITU suggerisce circa **203 nit**; tutto quello che sta sopra è per le cose che brillano.

## Le curve

Il video normale è **relativo**: 100 % vuol dire "il bianco più luminoso che hai". L'HDR dei film usa una curva chiamata **PQ**, che è **assoluta**: ogni valore indica un numero preciso di nit, fino a 10.000.

![Grafico della curva PQ. 100 nit corrispondono al 51 per cento del segnale, 203 nit al 58 per cento, 1.000 nit al 75 per cento, 4.000 nit al 90 per cento](../assets/charts/pq-curve.svg)

✅ Metà del segnale descrive i primi 100 nit, perché è lì che l'occhio vede le piccole differenze ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100); le percentuali sono un nostro calcolo).

| Curva | Tipo | Dove si usa |
|---|---|---|
| Gamma 2.4 ([BT.1886](03-color.md#gamma-perché-il-nero-conta-più-del-bianco)) | Relativa | Video normale (SDR) |
| **PQ** (SMPTE ST 2084, BT.2100) | Assoluta, fino a 10.000 nit | HDR10, HDR10+, Dolby Vision |
| **HLG** (BT.2100) | Relativa; la leggono anche gli schermi SDR | TV in diretta, alcuni video dei telefoni |

Una curva assoluta ha un punto debole: non può conoscere la tua stanza né la tua TV. Un film fatto per una stanza buia sembra scuro in una luminosa, e un valore che la tua TV non raggiunge va cambiato. Di questo si occupa il tone mapping.

<details markdown="1">
<summary>Per esperti: quanto sono luminosi i film veri</summary>

- 🎬 Netflix chiede monitor di mastering da almeno 1.000 nit. Molti titoli sono fatti a 1.000 nit, altri a 4.000 ([video 31:32](https://youtu.be/6hAVA6_Sczs?t=1892)).
- 💬 Un colorist dice che "nessuno usa tutti i 1.000 nit" come livello medio. Lo studio dell'ITU citato sopra va nella stessa direzione.
- ⚠️ Quello studio riguardava i primi film in HDR. Gli autori si aspettavano che i livelli salissero in seguito.
- ✅ Dal 2026 esistono TV che superano i 10.000 nit: HDTVTest ne ha misurati circa 10.900 sulla TCL X11L (lo riportano [Notebookcheck](https://www.notebookcheck.net/TCL-X11L-SQD-peaks-at-almost-11-000-nits-surpassing-HDR10-standards.1296017.0.html) e [TechRadar](https://www.techradar.com/televisions/tcl-launches-next-gen-sqd-mini-led-tv-at-ces-the-best-tv-in-the-market-for-2026)). ⚠️ È un picco, non la modalità per i film: per FlatpanelsHD la stessa TV arriva a circa 4.500 nit senza il potenziamento della luminosità, che in Filmmaker Mode è disattivato, e tocca i 10.000 solo "in sequenze brevissime" ([recensione](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1781866966)). Pochissimi contenuti usano picchi così alti.
- 🎬 Una scena reale, come un tramonto con le rocce in ombra, può coprire da 16 a 20 stop (raddoppi di luce), molto più di quanto mostri l'SDR ([video 04:54](https://youtu.be/6hAVA6_Sczs?t=294)).
- ⚠️ Cifre come "l'occhio vede 24 stop, 14 con un solo sguardo" o "l'SDR ha sei stop" ([video 07:03](https://youtu.be/6hAVA6_Sczs?t=423)) dipendono da come si misura. Da 0,1 a 100 nit ci sono circa 10 stop.

</details>

## Tone mapping

Nel film c'è un riflesso da 4.000 nit e la tua TV arriva a 800. A qualcosa bisogna rinunciare. Il *tone mapping* è il modo in cui la TV adatta il film alla luce che riesce a dare:

![Grafico di tre metodi di tone mapping per un film da 4.000 nit su una TV da 800 nit: tagliare, ridurre tutto in scala, comprimere le alte luci. Un volto a 100 nit resta a 100, tranne con la riduzione in scala, dove scende a 20. Una lampada a 800 nit diventa 800, 160 o circa 630](../assets/charts/tone-mapping.svg)

| Metodo | Un volto a 100 nit diventa | Una lampada a 800 nit diventa | Risultato |
|---|---|---|---|
| **Taglio** | 100 | 800 | Esatto fino al limite; i dettagli più luminosi diventano bianco piatto |
| **Tutto in scala** | 20 | 160 | Tutto il dettaglio, ma un film scurissimo |
| **Curva** (roll-off) | 100 | circa 630 | Esatto all'inizio, poi comprime le alte luci |

✅ Nostro calcolo; la curva è quella descritta in [ITU-R BT.2408](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2408-7-2023-PDF-E.pdf), allegato 5. Le TV vere usano versioni proprie del terzo metodo e **nessuno standard ne impone uno**. Ecco perché lo stesso film cambia aspetto da una TV all'altra.

**Statico o dinamico?** Con il tone mapping *statico* una sola curva vale per tutto il film. Con quello *dinamico* la TV cambia la curva scena per scena. Di solito l'immagine è più luminosa, ma così la TV fa scelte che il colorist non ha fatto ([come regolarlo](../settings/settings-explained.md#tone-mapping-hdr)).

<details markdown="1">
<summary>Per esperti: esempi misurati e metadati</summary>

- ✅ HDTVTest ha confrontato tre TV OLED del 2017 ([video 10:50](https://youtu.be/Lt6IflKAmWg?t=650)). Una seguiva la PQ alla lettera e tagliava sopra gli 800 nit circa. Una conservava il dettaglio fino a 4.000 nit abbassando tutta la curva. Una seguiva la PQ fino a 100–200 nit, poi comprimeva. I modelli sono vecchi, le tre strategie no. Questo spiega anche perché una TV con un picco misurato più basso può sembrare più luminosa.
- ❓ I file HDR10 possono contenere informazioni fisse: lo schermo usato per il master (SMPTE ST 2086), il pixel più luminoso (**MaxCLL**) e il fotogramma più luminoso in media (**MaxFALL**). Una TV può usarle per scegliere la curva; si dice che molte le ignorino o ne usino solo una parte.
- 🎬 Basta un pixel molto luminoso per ingannare questo sistema: *Mad Max: Fury Road* ne ha uno sopra i 9.000 nit ([video 27:15](https://youtu.be/6hAVA6_Sczs?t=1635)). ⚠️ Secondo il video, questo rende troppo scuro tutto il film. Succederebbe solo su una TV che riduce tutto in scala in base al MaxCLL.

</details>

## HDR10, HDR10+, Dolby Vision

Per i film usano tutti la PQ. A cambiare sono le informazioni in più (**metadati**) che aiutano la TV nel tone mapping.

| | HDR10 | HDR10+ | Dolby Vision |
|---|---|---|---|
| Metadati | Una sola serie per tutto il film | Cambiano a ogni scena | Cambiano a ogni scena o inquadratura, più le correzioni fatte dal colorist per gli schermi meno luminosi |
| Licenza | Aperto e gratuito | Senza royalty | A pagamento (Dolby) |
| Bit | 10 | 10 | Fino a 12 |
| TV | Tutte le TV HDR | Samsung, Panasonic, Philips, TCL, Hisense… | LG, Sony, Panasonic, Philips, TCL, Hisense…; non Samsung |

**Che cosa fare:** con le app della TV, niente. La TV e il servizio si accordano sul formato migliore che supportano entrambi. Su un lettore di dischi, su una NVIDIA Shield o nell'app di Netflix, controlla che Dolby Vision o HDR sia attivo ([Lettori](../settings/players.md)). Tieni la modalità immagine giusta in ogni formato: la TV le memorizza separatamente.

**Per saperne di più:** la storia, i punti forti e deboli e un confronto completo, HLG compreso, sono in [I formati HDR, uno per uno](12-hdr-formats.md). I [file di prova HDR](16-test-files.md#file-hdr) mostrano quali formati usa davvero la tua TV.

**In Europa Disney+ è un caso a parte:** nel 2026 ha perso il Dolby Vision, e su molti apparecchi anche il 4K e l'HDR, in undici paesi, Italia compresa ([dettagli](../settings/players.md#quale-piano-dà-4k-hdr-e-atmos)).

<details markdown="1">
<summary>Per esperti: compatibilità e opinioni</summary>

- ⚠️ "Sulle altre TV il Dolby Vision ripiega sull'HDR10" è vero per i dischi (profilo 7) e per il profilo 8.1, **non** per il profilo 5, che non contiene uno strato HDR10 ([Emby](https://emby.media/learn/articles/video/hdr/formats/dolby-vision/profiles-and-compatibility/Dolby-Vision-Profile-5.html)). I servizi di streaming scelgono una versione adatta alla tua TV, quindi il problema riguarda soprattutto i file e i lettori multimediali.
- 💬 Per film e serie, un colorist definisce il Dolby Vision "l'unica opzione seria" ([video 30:27](https://youtu.be/6hAVA6_Sczs?t=1827)). È l'esperienza di un professionista, non un dato di mercato.
- 💬 Lo stesso video paragona l'HDR10 all'sRGB (semplice e aperto) e il Dolby Vision a un sistema gestito e a pagamento ([video 29:54](https://youtu.be/6hAVA6_Sczs?t=1794)). È un'immagine, non storia.

</details>

## I nuovi formati: Dolby Vision 2 e HDR10+ Advanced

Tutti e due sono arrivati sulle prime TV ad **agosto 2026**. E tutti e due aggiungono due cose: immagini più luminose per le stanze luminose, e il controllo del **motion smoothing** da parte del film.

| | Dolby Vision 2 | HDR10+ Advanced |
|---|---|---|
| Prime TV | Hisense UX, UR9, UR8 e U7 del 2026, con un aggiornamento ([Dolby](https://news.dolby.com/en-WW/268998-dolby-vision-2-arrives-bringing-dolby-s-most-advanced-picture-experience-yet-to-hisense-tvs/)) | Alcune TV Samsung del 2026 ([ecoustics](https://www.ecoustics.com/news/prime-video-hdr10-plus-advanced-samsung-tvs/)) |
| Servizi | Canal+, iQIYI e Peacock si sono impegnati ad adottarlo | Prime Video |
| Luce della stanza | *Light Sense*, *Precision Black* | *Adaptive*, *HDR10+ Bright* |
| Movimento | *Authentic Motion*, deciso inquadratura per inquadratura, per i titoli nuovi; nella versione *Max* | *Intelligent Motion Smoothing*, da zero al massimo |

✅ Sono le descrizioni date dalle aziende stesse ([Dolby](https://news.dolby.com/en-WW/253671-dolby-unveils-dolby-vision-2-a-new-era-for-tv-picture-quality/), [HDR10+](https://hdr10plus.org/hdr10-advanced-faq)). ❓ Non abbiamo ancora trovato misure indipendenti dell'immagine.

**Una cosa da sapere:** chi ha creato l'HDR10+ dice che Prime Video applica di norma un po' di motion smoothing a **film e serie drammatiche**, a differenza della Filmmaker Mode, che non ne applica affatto ([FAQ](https://hdr10plus.org/hdr10-advanced-faq)). Secondo [ecoustics](https://www.ecoustics.com/news/prime-video-hdr10-plus-advanced-samsung-tvs/), Samsung conferma che l'HDR10+ Advanced non funziona in Filmmaker Mode. Se vuoi i film senza [effetto telenovela](02-frame-rate-and-motion.md#interpolazione-ed-effetto-telenovela), la Filmmaker Mode continua a mostrarteli così.

💬 Oggi non compreremmo una TV per nessuno dei due formati.

## La scritta "HDR" sulla scatola

Su una TV, "HDR" di solito vuol dire soltanto che la TV **accetta** il segnale. Non promette nessuna luminosità.

Guarda invece le misure indipendenti: luminosità di picco su una piccola zona, luminosità a schermo intero, contrasto e local dimming, copertura del P3. La pagina sui [pannelli delle TV](09-tv-panels.md#luminosità-una-piccola-lampada-o-un-campo-di-neve) riporta i valori tipici.

<details markdown="1">
<summary>Per esperti: le certificazioni che fissano dei limiti</summary>

- **Ultra HD Premium** (UHD Alliance, 2016): più di 1.000 nit con il nero sotto 0,05, **oppure** più di 540 nit con il nero sotto 0,0005; almeno il 90 % del P3; 10 bit ([What Hi-Fi](https://www.whathifi.com/advice/ultra-hd-premium-what-are-specs-which-tvs-support-it)).
- **VESA DisplayHDR 400, 600, 1000** è per i **monitor da PC**. Lì il numero è il picco minimo.
- ❌ Luogo comune: "con 400 nit puoi scrivere HDR sulla scatola" ([video 26:09](https://youtu.be/6hAVA6_Sczs?t=1569)). Confonde le due cose: per le TV una soglia così non esiste.

</details>

## Il "finto HDR" nello streaming

Alcune versioni HDR sono appena più luminose dell'SDR. Più che finte sono **prudenti**: portano comunque 10 bit e più colori.

⚠️ Un video dice che i film originali di *Star Wars* su Disney+ sono SDR stirato, perché "non arrivano a 10.000 nit" ([video 24:30](https://youtu.be/6hAVA6_Sczs?t=1470)). Questa prova non dimostra niente, perché i film non sono fatti per arrivare a quel livello. ❓ Il video rimanda a un'analisi di HDTVTest che non siamo riusciti a trovare.

## Foto, telefoni e web

<details markdown="1">
<summary>Un approfondimento che non cambia le impostazioni della TV</summary>

- Un video dedica la prima metà alle **foto** in HDR ([video 08:12](https://youtu.be/6hAVA6_Sczs?t=492)): le informazioni sul colore eliminate da Instagram ([Engadget](https://www.engadget.com/apps/instagram-says-a-bug-turned-your-photos-black-and-white-061802389.html)), l'sRGB come standard di base del web, il ColorSync di Apple (1993). Spiega bene perché la gestione del colore è difficile.
- ⚠️ "L'sRGB è nato per fare il dito medio ad Apple" ([video 16:49](https://youtu.be/6hAVA6_Sczs?t=1009)) è una battuta, non storia. L'sRGB (HP e Microsoft, 1996) doveva dare agli apparecchi semplici un punto di partenza sensato.

</details>
