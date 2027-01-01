# I codec video, uno per uno

> Un codec rimpicciolisce il film perché entri in un disco o passi dalla tua connessione. Questa pagina parla di MPEG-2, H.264, HEVC, VP9, AV1, VVC e AV2: storia, metodo, punti forti e deboli. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

1. **Guardi streaming o dischi: niente.** Il servizio manda il codec che la tua TV sa leggere.
2. **Compri oggi una TV o un box:** deve leggere HEVC a 10 bit e AV1 a 10 bit, in 4K a 60 immagini al secondo. Il VVC per ora non serve.
3. **Guardi file tuoi:** con i [file di prova dei codec](16-test-files.md#file-dei-codec) scopri che cosa il tuo apparecchio riproduce senza scatti.
4. **Non giudicare la qualità dal nome del codec.** Un disco in H.264 con molti dati si vede meglio di uno streaming in AV1 con pochi.

## Perché serve la compressione

✅ Un film in 4K a 24 immagini al secondo, 10 bit e 4:2:0 occupa circa 3 Gbps (3840 × 2160 × 1,5 valori × 10 bit × 24). Un buono streaming ne usa 16 Mbps, quasi 190 volte meno. Il codec ci riesce con tre trucchi:

- **Prevedere da altre immagini.** Se la cinepresa si sposta, il codec scrive "stesso blocco, 12 pixel più a sinistra" invece del blocco.
- **Prevedere dentro l'immagine.** Un muro si descrive con il suo bordo e una direzione.
- **Buttare quello che non noterai,** soprattutto le trame fini. È la parte con perdita, e qui soffrono per prime la [grana](01-image-pipeline.md#rimasterizzazioni-grana-e-ia) e le sfumature scure.

Ogni generazione usa blocchi più grandi e flessibili e più modi di prevedere. Risparmia dati e chiede più potenza di calcolo: per questo le TV hanno un chip dedicato e **non possono imparare un codec nuovo con un aggiornamento**.

## Tutti i codec a colpo d'occhio

| Codec | Anno | Dove lo trovi | Bit | HDR | Chi lo legge |
|---|---|---|---|---|---|
| **MPEG-2** | 1995 | DVD, canali TV più vecchi | 8 | No | Tutto |
| **H.264 / AVC** | 2003 | Blu-ray HD, streaming HD, quasi tutti i video sul web | 8 (di solito) | Raro | Tutto |
| **HEVC / H.265** | 2013 | Blu-ray 4K, streaming 4K, canali TV in 4K | 8 o 10 | Sì | Praticamente tutte le TV 4K |
| **VP9** | 2013 | YouTube | 8 o 10 | Sì | Quasi tutte le TV 4K |
| **AV1** | 2018 | Netflix, YouTube, Prime Video | 8 o 10 | Sì | Quasi tutte le TV e i box dal 2021 circa in poi |
| **VVC / H.266** | 2020 | Le nuove trasmissioni in Brasile | 8 o 10 | Sì | Poche TV e pochi box recenti |
| **AV2** | 2026 | Ancora da nessuna parte | 8 o 10 | Sì | Nessuna TV, che noi sappiamo ❓ |

✅ Gli anni sono quelli della prima edizione di ogni standard: [H.262](https://www.itu.int/rec/T-REC-H.262/en) (luglio 1995), [H.264](https://www.itu.int/rec/T-REC-H.264/en) (maggio 2003), [H.265](https://www.itu.int/rec/T-REC-H.265/en) (aprile 2013), [VP9](https://www.webmproject.org/vp9/) (giugno 2013), [AV1](https://aomedia.org/press%20releases/the-alliance-for-open-media-kickstarts-video-innovation-era-with-av1-release/) (marzo 2018), [H.266](https://www.itu.int/rec/T-REC-H.266/en) (agosto 2020), [AV2](https://www.techspot.com/news/112690-av2-promises-30-better-compression-than-av1-costs.html) (giugno 2026).

## Quanto fa risparmiare ognuno

![Dati necessari a pari qualità in 4K, con H.264 uguale a 100: HEVC circa 41, AV1 circa 34, VVC circa 24](../assets/charts/codec-savings.svg)

⚠️ Prendilo come ordine di grandezza. Mette insieme due prove diverse:

- ✅ **HEVC contro H.264:** in media il 59 % di dati in meno, in prove formali con spettatori ([Tan e altri](https://ieee-cas.org/media/video-quality-evaluation-methodology-and-verification-testing-hevc-compression-performance)). Una prova di Microsoft e BBC ha trovato il 64 % in 4K, il 62 % in 1080p e il 52 % in 480p ([riassunto](https://www.microsoft.com/en-us/research/?p=798841)). Il guadagno cresce quindi con la risoluzione.
- ✅ **AV1 e VVC contro HEVC:** il 18 % e il 42 % di dati in meno in 4K, misurati da un programma e non da spettatori ([ITU Journal](https://www.itu.int/dms_pub/itu-s/opb/journal/S-JOURNAL-ICTS.V3I1-2020-9-PDF-E.pdf), 2020). I programmi di codifica più recenti fanno meglio, soprattutto per l'AV1.
- ✅ **Nell'uso reale:** Netflix dice che i suoi flussi AV1 usano un terzo di dati in meno di quelli AVC *e* HEVC, con un punteggio di qualità leggermente più alto ([Netflix](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80), dicembre 2025). È un'azienda che parla del proprio servizio, e fa parte del gruppo che ha creato l'AV1.

## MPEG-2

**Storia.** Approvato nel 1994–1995 da ISO e ITU insieme. Ha reso possibili la TV digitale e il DVD.

| Punti forti | Punti deboli |
|---|---|
| Si legge su tutto, anche su apparecchi molto vecchi | Richiede diverse volte i dati dei codec moderni |
| Robusto e semplice | 8 bit, niente HDR |
| | Quadretti e "zanzare" intorno alle lettere quando i dati sono pochi |

**Oggi:** DVD, qualche canale TV e alcuni dei primi Blu-ray HD.

## H.264 (AVC)

**Storia.** Pubblicato nel maggio 2003. ✅ Nel 2005 si aggiunsero i profili *High* ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000081.shtml)), che diventarono lo standard dei Blu-ray HD. È ancora il codec più usato da Netflix ([Netflix](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80)).

| Punti forti | Punti deboli |
|---|---|
| L'unico codec moderno che si legge ovunque | In 4K richiede più del doppio dei dati dell'HEVC |
| Qualità ottima quando i dati abbondano, come su un Blu-ray | Le TV leggono solo la versione a 8 bit |
| Leggero da codificare e decodificare | In 4K molte TV si fermano a 30 immagini al secondo |

⚠️ Esistono file H.264 a 10 bit ("Hi10P", comuni per gli anime), ma di solito i chip delle TV non li leggono.

## HEVC (H.265)

**Storia.** Pubblicato nell'aprile 2013, pensando al 4K. ✅ Il profilo *Main 10*, a 10 bit, c'era fin dalla prima versione ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000530.shtml)); senza, non avremmo l'HDR in casa. È il codec dell'Ultra HD Blu-ray e delle trasmissioni in 4K.

**Il problema fu il prezzo.** ✅ Invece di una licenza ce n'erano diverse, di gruppi diversi, e nel 2015 uno di questi chiese perfino una parte dei ricavi dei servizi ([Streaming Media](https://www.streamingmedia.com/articles/editorial/featured-articles/decoding-the-landscape-recent-developments-in-video-codec-licensing-163913.aspx)). I browser lo tennero fuori per anni, e le grandi aziende del web avviarono l'AV1.

| Punti forti | Punti deboli |
|---|---|
| Oggi la scelta più sicura per il 4K HDR | Licenze complicate |
| Decodifica hardware in praticamente tutte le TV 4K | Supporto irregolare nei browser |
| Porta HDR10, HDR10+, Dolby Vision e HLG | Se i dati scarseggiano, liscia la grana |

## VP9

**Storia.** La risposta di Google all'HEVC, gratuita, pronta nel giugno 2013. YouTube la usa per il 4K.

| Punti forti | Punti deboli |
|---|---|
| Gratuito, e letto dai browser attuali | Quasi mai usato fuori da YouTube |
| Risparmio simile all'HEVC 💬 | Niente HDR sulle TV più vecchie, che hanno solo la versione a 8 bit |

**Oggi** l'AV1 sta prendendo il suo posto.

## AV1

**Storia.** ✅ Nel settembre 2015 Google, Netflix, Amazon, Microsoft, Mozilla, Intel e Cisco [fondarono l'Alliance for Open Media](https://aomedia.org/press%20releases/alliance-to-deliver-next-generation-open-media-formats/). L'AV1 uscì nel marzo 2018, costruito sul VP9 ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000541.shtml)). Secondo la stampa, Google lo richiede sui nuovi apparecchi Android TV dal 31 marzo 2021 ([9to5Google](https://9to5google.com/2021/01/16/google-android-tv-av1-codec-requirement/)).

| Punti forti | Punti deboli |
|---|---|
| Meno dati dell'HEVC a pari qualità | Serve un chip: nessun aggiornamento può aggiungerlo a una TV più vecchia |
| Nessun costo di licenza chiesto dai suoi autori | Non c'è su nessun disco |
| 10 bit già nel profilo di base, quindi l'HDR è sempre possibile | Lento da codificare bene |
| **Sintesi della grana** | Il Dolby Vision in AV1 è ancora raro 💬 |

**La sintesi della grana** è il suo strumento più interessante per i film. Il servizio toglie la grana, ne manda una descrizione, e la TV ne disegna una simile. ✅ Netflix parla di un grande risparmio sui film con molta grana ([dettagli](01-image-pipeline.md#rimasterizzazioni-grana-e-ia)). ⚠️ La grana che vedi è quindi *simile* a quella del film, non la stessa. **Controllala:** nel nostro [file della grana](16-test-files.md#file-dei-codec) due parole compaiono solo se il lettore la disegna.

⚠️ **"Senza royalty" è una definizione contestata.** I membri concedono gratis i loro brevetti, ma altre aziende dicono di possedere brevetti usati dall'AV1, e ne vendono le licenze ([Streaming Media](https://www.streamingmedia.com/articles/editorial/featured-articles/decoding-the-landscape-recent-developments-in-video-codec-licensing-163913.aspx)). Per te che guardi non cambia niente.

## VVC (H.266)

**Storia.** Pubblicato nell'agosto 2020 dagli stessi gruppi dell'HEVC. ✅ Il primo uso su larga scala è la TV 3.0, il nuovo sistema via antenna del Brasile, in onda nel 2026 a Rio de Janeiro, San Paolo e Brasilia ([Sports Video Group](https://www.sportsvideo.org/2026/11/20/brazils-tv-3-0-rollout-shows-vvc-moving-from-standards-work-to-commercial-deployment/)).

| Punti forti | Punti deboli |
|---|---|
| La compressione migliore della sua generazione | Quasi nessun contenuto fuori dal Brasile |
| Pensato anche per 8K, video a 360° e schermate del computer | Licenze complicate come quelle dell'HEVC |
| | Pochi chip, per esempio l'[Amlogic S905X5](https://www.homatics.com/blogs/smart-home-guides/the-next-step-in-home-entertainment-amlogic-s905x5-and-homatics-vision) di alcuni box |

💬 Comodo da avere, non un motivo per comprare. Se il nostro file di prova non parte sulla tua TV, oggi non perdi niente.

## AV2

✅ La specifica definitiva è uscita nel giugno 2026. I suoi autori parlano di circa il 30 % di dati in meno dell'AV1 ([TechSpot](https://www.techspot.com/news/112690-av2-promises-30-better-compression-than-av1-costs.html)). ❓ Non conosciamo confronti indipendenti, e nessuna TV lo decodifica in hardware. Passeranno anni prima che conti qualcosa.

## Codec, contenitore, formato

Tre cose che si confondono spesso:

| | Che cos'è | Esempi |
|---|---|---|
| **Codec** | Il modo in cui immagini o suono sono compressi | HEVC, AV1, Dolby Digital |
| **Contenitore** | La scatola che tiene insieme immagini, suono e sottotitoli | MP4, MKV, TS, WebM |
| **Formato HDR** | Che cosa vogliono dire i numeri dell'immagine | HDR10, Dolby Vision |

"Un file MKV" non dice quindi niente sulla qualità. E una TV che legge un MKV in H.264 può rifiutarne un altro, per il codec che c'è dentro o solo per la traccia audio.

| Contenitore | Adatto a | Problema tipico |
|---|---|---|
| **MP4** | Si legge ovunque, porta bene il Dolby Vision | TrueHD e DTS spesso non accettati |
| **MKV** | Accetta qualsiasi codec, molte tracce e sottotitoli | Alcune TV perdono il Dolby Vision o rifiutano il DTS |
| **TS / M2TS** | Registrazioni TV, dischi | Più grande, lento da scorrere |
| **WebM** | Web: VP9 e AV1 | Poche TV lo aprono da una chiavetta |

✅ Matroska (MKV) è aperto ed è uno standard di Internet da ottobre 2024 ([RFC 9559](https://datatracker.ietf.org/doc/rfc9559/), tramite la [Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000342.shtml)). Le altre osservazioni vengono dalla pratica. 💬

## Decodifica hardware o software

- **Hardware:** il lavoro lo fa una parte dedicata del chip. Immagine fluida, poca energia, HDR trasmesso correttamente.
- **Software:** lo fa il processore. Su una TV o su un piccolo box il 4K va a scatti, e spesso HDR o Dolby Vision si perdono.

**Come riconoscerla:** l'immagine va a scatti, suono e immagine si separano, oppure il logo HDR non compare. In Kodi premi *O* su una tastiera: se il nome del decoder contiene "(HW)" è hardware. ❓ I nomi cambiano con la versione.

<details markdown="1">
<summary>Per esperti: profili, livelli e che cosa nasconde la frase "supporta l'HEVC"</summary>

- **Profilo** = quali strumenti si possono usare (Main = 8 bit, Main 10 = 10 bit). **Livello** = quanti pixel al secondo (5.1 è il 4K a 60 per l'HEVC; per l'H.264 è il 4K a circa 30).
- Un box che pubblicizza "4K HEVC" può comunque non farcela con il 4K a 60 immagini a 10 bit. Per questo il pacchetto di prova ha file separati.
- HEVC *Main 4:4:4* e *Main 12* sono per gli studi. Le TV non li leggono.
- **Il video interlacciato** (1080i) si trova nelle trasmissioni in MPEG-2 e H.264. La TV deve ricostruire le immagini intere; HEVC e AV1 hanno abbandonato quegli strumenti. 💬

</details>
