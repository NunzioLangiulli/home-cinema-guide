# I formati audio, uno per uno

> Dolby Digital, Dolby Digital Plus, TrueHD, Atmos, DTS, DTS-HD, DTS:X e gli altri: storia, metodo, punti forti e deboli, e come sapere se arrivano intatti. La pagina sull'[audio](06-audio.md) parla di diffusori, impostazioni e dialoghi. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

1. **Altoparlanti della TV o stereo:** niente. La TV decodifica quello che può e riproduce due canali.
2. **Soundbar o sintoamplificatore:** imposta la TV o il box su *passthrough*, *bitstream* o *automatico*, poi apri i [file di prova audio](16-test-files.md#file-audio). Il display della soundbar dovrebbe scrivere il nome del formato.
3. **Un film è muto?** Il formato è probabilmente DTS o TrueHD, e qualcosa nella catena non lo accetta. Scegli un'altra traccia audio, o fai decodificare al lettore in PCM.
4. **Non scegliere un film per il logo dell'audio.** Missaggio, stanza e diffusori contano di più. 💬

## Decodificare o inoltrare

L'audio codificato va decodificato una volta, da qualche parte. Ci sono due strade:

![Due strade per l'audio. Decodifica: il box o la TV decodifica e manda PCM, e la soundbar mostra PCM. Passthrough: il box manda l'originale, e la soundbar lo decodifica e ne mostra il nome](../assets/charts/sound-paths.svg)

| | Decodifica nel lettore | Passthrough (bitstream) |
|---|---|---|
| Chi decodifica | TV o box | Soundbar o sintoamplificatore |
| Che cosa mostra la soundbar | PCM, o *Multichannel* | Il nome del formato |
| Posizioni di Atmos e DTS:X | Di solito si perdono | Restano |
| Suoni dei menu e di altre app | Si possono mescolare | Muti durante il film |
| Funziona con | Qualsiasi amplificatore | Solo se l'amplificatore conosce il formato |

✅ **Per i canali normali la qualità è la stessa.** TrueHD, DTS-HD Master Audio e FLAC sono senza perdita, quindi la decodifica dà gli stessi numeri ovunque avvenga. Il vantaggio del passthrough sono Atmos e DTS:X.

⚠️ **La terza possibilità: la conversione.** Alcune TV e alcuni box decodificano l'audio e lo codificano di nuovo in Dolby Digital. Senti il 5.1, la soundbar mostra *Dolby Digital*, e hai perso un po' di qualità e i dati dell'Atmos. In Kodi si chiama *Dolby Digital transcoding* ([Kodi](https://kodi.wiki/view/Settings/System/Audio)).

## Tutti i formati a colpo d'occhio

| Formato | Anno | Perdita | Canali | Bitrate massimo | Via ARC | Via eARC |
|---|---|---|---|---|---|---|
| **PCM** | 1982 (CD) | Nessuna: non è compresso | Fino a 7.1 | 36,9 Mbps | Solo 2.0 | Sì |
| **Dolby Digital** | 1992 | Con perdita | 5.1 | 640 kbps | Sì | Sì |
| **DTS** | 1993 | Con perdita | 5.1 | 1,5 Mbps | Se la TV lo permette | Se la TV lo permette |
| **Dolby Digital Plus** | 2004 | Con perdita | 7.1, Atmos | 6,1 Mbps sulla carta | Sì, quasi tutte le TV | Sì |
| **Dolby TrueHD** | 2006 | Nessuna | 7.1, Atmos | 18 Mbps | No | Sì |
| **DTS-HD Master Audio** | 2006 | Nessuna | 7.1, DTS:X | 24,5 Mbps | No | Se la TV lo permette |
| **AAC** | 1997 | Con perdita | 5.1 e oltre | Variabile | Decodificato in PCM | Decodificato in PCM |
| **FLAC** | 2001 | Nessuna | Fino a 8 | Variabile | Decodificato in PCM | Decodificato in PCM |
| **Dolby AC-4** | 2014 | Con perdita | Atmos | Variabile | Raramente | Raramente |

Gli anni sono quelli del primo uso pubblico o dello standard; le fonti sono nelle sezioni qui sotto. **Atmos** (2012) e **DTS:X** (2015) non sono nell'elenco perché viaggiano dentro altri formati.

## Dolby Digital (AC-3)

**Storia.** ✅ Nacque per la pellicola cinematografica, con i dati scritti tra un foro e l'altro del bordo; il primo film fu *Batman - Il ritorno* nel 1992 ([Dolby](https://professional.dolby.com/siteassets/cinema/cie-innovation-tech/cie-innovation-tech-dolby.pdf)). Lo standard della TV americana A/52 fu approvato nel novembre 1994 ([Library of Congress](https://www.loc.gov/preservation/digital/formats/fdd/fdd000209.shtml)). Poi arrivò il DVD. L'ultimo brevetto è scaduto a marzo 2017 ([Gigazine](https://gigazine.net/gsc_news/en/20170321-ac-3-patent-expired)), quindi oggi chiunque può scrivere un programma che lo codifica.

**Metodo.** Divide il suono in bande di frequenza e toglie quello che i suoni vicini più forti coprono.

| Punti forti | Punti deboli |
|---|---|
| Funziona ovunque, cavo ottico compreso | Al massimo 5.1 |
| ✅ A 448 kbps gli ascoltatori dell'EBU lo hanno giudicato "eccellente" ([EBU Tech 3324](https://tech.ebu.ch/docs/tech/tech3324.pdf)) | Meno efficiente dei formati più recenti |
| Contiene il livello dei dialoghi, usato dalla modalità notte | Niente Atmos |

## Dolby Digital Plus (E-AC-3)

**Storia.** Dolby lo presentò nell'ottobre 2004 come estensione del Dolby Digital ([documento AES](https://professional.dolby.com/globalassets/dolby-digital-plus/aes-convention-paper-intro-to-dolby-digital-plus.pdf)), e fu aggiunto allo stesso standard. Era obbligatorio su HD DVD e facoltativo su Blu-ray ([Audioholics](https://www.audioholics.com/news/trade-show-coverage/2006-cedia-expo/dolby-digital-plus-overview)), poi è diventato il suono dello streaming. ✅ L'ultimo brevetto noto è scaduto il 30 gennaio 2026, secondo [Phoronix](https://www.phoronix.com/news/Dolby-Digital-Plus-E-AC3-2026), che precisa di non essere uno studio legale.

**Metodo.** Strumenti migliori quando i dati sono pochi, più canali, e spazio per dati aggiuntivi. È lì che vive l'Atmos dello streaming: una traccia 5.1 più le istruzioni per ricostruire gli oggetti ([JOC](06-audio.md#canali-e-oggetti)).

| Punti forti | Punti deboli |
|---|---|
| L'Atmos in meno di 800 kbps | Con perdita |
| Passa dal normale ARC | Non passa dal cavo ottico |
| Un apparecchio senza Atmos riproduce la parte 5.1 | Le soundbar più vecchie conoscono solo il Dolby Digital |
| Facile da convertire in Dolby Digital | |

## Dolby TrueHD

**Storia.** Si basa sull'MLP, il metodo senza perdita che Meridian aveva creato per il DVD-Audio ([Sound & Vision](https://www.soundandvision.com/content/surround-revisited)). Arrivò con HD DVD e Blu-ray nel 2006. Sui lettori Blu-ray è facoltativo, e per questo ogni disco con il TrueHD ha anche una traccia Dolby Digital ([High-Def Digest](https://www.highdefdigest.com/news/show/High-Def_FAQ_Blu-ray_and_HD_DVD_Audio_Explained/1064)).

**Metodo.** Prevede ogni campione da quelli precedenti e scrive solo l'errore. Quello che esce è identico alla versione dello studio, in circa metà dello spazio del PCM ([Dolby](https://professional.dolby.com/tv/dolby-truehd/)).

| Punti forti | Punti deboli |
|---|---|
| Identico al master | Serve l'eARC o un collegamento HDMI diretto |
| Porta l'Atmos con più elementi dello streaming | Molte TV non lo leggono dai file |
| Fino a 7.1 a 96 kHz, 5.1 a 192 kHz | Nessun nucleo con perdita: un sintoamplificatore senza TrueHD non riceve niente |

## Dolby Atmos

**Storia.** Nei cinema dal 2012 con *Ribelle - The Brave*. ✅ In casa dal 2014: il primo disco fu *Transformers 4 - L'era dell'estinzione*, uscito il 30 settembre ([High-Def Digest](https://www.highdefdigest.com/news/show/first-dolby-atmos-bluray-announced/17688)).

**Metodo.** I suoni hanno una posizione invece di un canale. Il sintoamplificatore o la soundbar calcola quali diffusori usare ([canali e oggetti](06-audio.md#canali-e-oggetti)).

| Come viaggia | Dove | Perdita |
|---|---|---|
| Dentro il TrueHD | Blu-ray | Nessuna |
| Dentro il Dolby Digital Plus | Streaming | Con perdita |
| Dentro l'AC-4 | Alcune trasmissioni e telefoni | Con perdita |
| Come PCM più le posizioni (*Dolby MAT*) | Apple TV 4K, console, alcuni lettori | Dipende dall'origine |

| Punti forti | Punti deboli |
|---|---|
| Si adatta a 2 come a 20 diffusori | Per fare davvero la differenza servono diffusori in alto |
| È di gran lunga il formato immersivo più diffuso | Sulle soundbar semplici è soprattutto un logo 💬 |
| Ripiega sul surround normale | Per inoltrarlo devono andare d'accordo tutti gli apparecchi della catena |

## DTS

**Storia.** ✅ Nacque per il cinema con *Jurassic Park*, l'11 giugno 1993 ([Xperi](https://xperi.com/blog/dts-celebrates-30-years-of-audio-innovation/), l'attuale proprietaria). Il suono era su dischi separati, tenuti a tempo da un codice sulla pellicola. La versione per la casa, *Coherent Acoustics*, è un codec diverso, introdotto nel 1996 ([documento tecnico DTS](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)).

| Punti forti | Punti deboli |
|---|---|
| Bitrate alto: 1,5 Mbps | ✅ A parità di giudizio richiede circa il triplo dei dati del Dolby Digital ([EBU](https://tech.ebu.ch/docs/tech/tech3324.pdf)) |
| Su quasi tutti i sintoamplificatori surround, anche vecchi | Manca su tutte le TV Samsung recenti e su molte LG ([dettagli](06-audio.md#hdmi-arc-earc-o-cavo-ottico)) |
| Passa dal cavo ottico | Raro nello streaming |

⚠️ "Il DTS suona meglio perché ha un bitrate più alto" confronta due metodi diversi. E sui DVD il DTS aveva spesso solo 768 kbps ([documento tecnico](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)).

## DTS-HD High Resolution e Master Audio

**Storia.** Creati a metà degli anni 2000 per HD DVD e Blu-ray. Il Master Audio è diventato il formato senza perdita più comune sui Blu-ray. 💬

**Metodo.** ✅ Una normale traccia DTS, il *nucleo* (core), più un'estensione ([documento tecnico DTS](https://www.fast-and-wide.com/images/stories/White_papers/dts_hd_whitepaper.pdf)):

| Versione | L'estensione contiene | Bitrate massimo su Blu-ray | Perdita |
|---|---|---|---|
| **High Resolution (HRA)** | Più dettaglio e più canali | 6 Mbps | Con perdita |
| **Master Audio (MA)** | La differenza esatta dall'originale | 24,5 Mbps | Nessuna |

| Punti forti | Punti deboli |
|---|---|
| I vecchi sintoamplificatori leggono il nucleo, quindi il suono c'è sempre | Più grande del TrueHD, per via del nucleo 💬 |
| Fino a 7.1, 192 kHz | Molte TV e molti box inoltrano solo il nucleo |
| | Le TV senza DTS lo rifiutano del tutto |

**Guarda il display.** Se c'è scritto *DTS* e non *DTS-HD MA*, stai ascoltando il nucleo: 1,5 Mbps, con perdita. Tra i nostri [file audio](16-test-files.md#file-audio) ce n'è uno in DTS-HD MA.

## DTS:X

**Storia.** ✅ DTS lo presentò il 9 aprile 2015 come risposta all'Atmos ([DTS](https://dts.com/insights/welcome-to-dtsx-open-immersive-and-flexible-object-based-audio-coming-to-cinema-and-home/)). Disney+ lo usa da maggio 2024 per i suoi film IMAX Enhanced, sugli apparecchi compatibili ([ecoustics](https://www.ecoustics.com/news/dtsx-imax-enhanced-disney-plus)).

**Metodo.** Su disco è un'altra estensione dentro il DTS-HD Master Audio. Un sintoamplificatore più vecchio riproduce il normale Master Audio.

| Punti forti | Punti deboli |
|---|---|
| Nessuna disposizione fissa dei diffusori | Molti meno film dell'Atmos |
| Tre gradini di compatibilità: DTS, DTS-HD MA, DTS:X | Le TV senza DTS non possono inoltrarlo |
| Può farti alzare solo i dialoghi, se il film lo permette | La versione per lo streaming è diversa e richiede apparecchi più recenti |

## PCM, AAC, FLAC, AC-4 e gli altri

| Formato | In breve | Punto forte | Punto debole |
|---|---|---|---|
| **PCM** | Il suono scritto come semplici numeri | Niente da decodificare, niente di perso | Grande; con più canali servono eARC o HDMI |
| **AAC** | Il suono dei video sul web, dei telefoni e di molti canali TV | Buono con pochi dati | Quasi mai inoltrato: lo decodifica il lettore |
| **FLAC** | Formato libero senza perdita, standard di Internet dal 2024 ([RFC 9639](https://www.rfc-editor.org/rfc/rfc9639.html)) | Identico all'originale, nessuna licenza | È per la musica; i sintoamplificatori non lo accettano via HDMI |
| **AC-4** | Il successore Dolby del Dolby Digital Plus; usato nelle trasmissioni americane ATSC 3.0 | Fino a metà dei dati, dice [Dolby](https://professional.dolby.com/technologies/ac-4/) | Pochi apparecchi; per ora nessun ruolo nei film |
| **MPEG-H Audio** | Rivale dell'AC-4, di Fraunhofer | Ti lascia cambiare il livello delle voci | Pochi paesi |
| **Opus** | Il suono di YouTube | Ottimo con pochi dati, gratuito | Lo decodifica sempre il lettore |
| **Eclipsa Audio** | Rivale aperto dell'Atmos, di Google e Samsung | Gratuito | [Pochissimi contenuti](06-audio.md#i-formati) |

## Qual è il migliore

| Confronto | Che cosa possiamo dire |
|---|---|
| **TrueHD o DTS-HD MA** | ✅ Uguali. Sono tutti e due senza perdita. Le differenze vengono dal missaggio o dal volume |
| **Senza perdita o Dolby Digital Plus** | ❓ Non abbiamo trovato prove alla cieca pubblicate. A bitrate alti la differenza è piccola, se si sente ([dettagli](06-audio.md#streaming-o-disco)) |
| **Dolby Digital o DTS** | ✅ Il Dolby Digital a 448 kbps e il DTS a 1,5 Mbps hanno ricevuto più o meno lo stesso giudizio |
| **Atmos o DTS:X** | 💬 Troppo pochi film hanno entrambi per giudicare. L'Atmos vince per numero di titoli |
| **Atmos da disco o in streaming** | Quasi sempre lo stesso missaggio; il disco è senza perdita e può usare più elementi |

In ordine di importanza: il missaggio, i diffusori e la loro posizione, la stanza, le impostazioni e solo alla fine il formato. 💬

## Quando il formato non arriva

| Che cosa vedi | Causa probabile | Prova |
|---|---|---|
| Nessun suono | La TV o la soundbar non conosce il formato | Un'altra traccia audio; decodifica in PCM |
| *PCM* al posto del formato | Decodifica il lettore | Attiva il passthrough; su una TV imposta *Uscita audio digitale* (Digital sound output) su *Pass through* o *Auto* |
| *Dolby Digital* invece di *Atmos* | Conversione, o ARC in modalità compatibile | Attiva l'eARC sulla TV **e** sulla soundbar; scegli *Dolby Digital Plus* |
| *DTS* invece di *DTS-HD MA* | Viene inoltrato solo il nucleo | Un lettore che supporta il DTS-HD; HDMI diretto al sintoamplificatore |
| *TrueHD* senza *Atmos* | Il sintoamplificatore non ha l'Atmos, o è impostato per soli 5 diffusori | Controlla la disposizione dei diffusori |
| Il suono si interrompe | Il cavo, o il box che riavvia l'audio | Cavo *High speed*; per prova, spegni l'adattamento della frequenza dei fotogrammi |

**In Kodi** gli interruttori sono in *Impostazioni › Sistema › Audio › Consenti passaggio senza conversione* (Settings › System › Audio › Allow passthrough), uno per formato. ✅ Non hanno effetto se *Sync playback to display* è attivo ([Kodi](https://kodi.wiki/view/Settings/System/Audio)). FLAC e AAC non vengono mai inoltrati.

**Quali box inoltrano tutto?** ✅ NVIDIA dichiara il passthrough di TrueHD, DTS-HD e DTS:X per la sua [Shield TV Pro](https://www.nvidia.com/en-us/shield/shield-tv-pro/). Sugli altri box Android dipende dal produttore e dal firmware. ❓ I racconti nei forum si contraddicono, quindi prova il tuo.

<details markdown="1">
<summary>Per esperti: che cosa viaggia nel cavo</summary>

- L'audio codificato è impacchettato negli stessi blocchi del PCM (standard IEC 61937). Il sintoamplificatore trova un'intestazione e decodifica. Se non la capisce ottieni silenzio oppure, con apparecchi vecchi, rumore a tutto volume: **tieni il volume basso quando provi un formato nuovo**.
- **Ottico e ARC** hanno spazio per due canali di PCM. Ci stanno Dolby Digital, DTS e, via ARC, Dolby Digital Plus. TrueHD e DTS-HD MA hanno bisogno della modalità *high bit rate*, che hanno solo l'HDMI dalla versione 1.3 in poi e l'eARC. ✅ Quella modalità comincia sopra i 6,1 Mbps ([sviluppatori di FFmpeg](https://lists.ffmpeg.org/pipermail/ffmpeg-devel/2010-December/084195.html)).
- **Dolby MAT** è l'involucro che porta il TrueHD sull'HDMI; la versione più recente porta anche il PCM con le posizioni dell'Atmos. È così che un'Apple TV o una console manda l'Atmos dopo averlo decodificato, e ci mescola i propri suoni.
- **Android** offre alle app due modi: inoltrare il suono già impacchettato (lo fa Kodi) o consegnarlo grezzo e lasciare che lo impacchetti il sistema. Alcuni box accettano solo uno dei due: ecco perché Kodi ha due opzioni e i racconti si contraddicono.
- **Dialnorm.** Le tracce Dolby suonano spesso qualche dB più piano di quelle DTS, perché il decoder segue il [livello dei dialoghi](06-audio.md#loudness-perché-il-volume-sale-e-scende). Pareggia i volumi prima di confrontare.
- **Il costo del senza perdita.** TrueHD e DTS-HD MA hanno un bitrate variabile. Il massimo si raggiunge di rado; per i film sono tipici da 2 a 6 Mbps. 💬

</details>
