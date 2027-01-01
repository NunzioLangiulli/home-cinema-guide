# Il percorso dell'immagine, dal set al salotto

> Come arriva un film sulla tua TV, che cosa si perde per strada e come scegliere la versione migliore. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

**Scegli una versione in due minuti:**

1. **Cerca il film su [4KFilmDb](https://4kfilmdb.com/uhd-reference/)**, un archivio gratuito dei dischi 4K, in inglese. Contano tre cose: il voto (da 9 in su è "eccellente" nella sua scala), la riga *Master* e le eventuali note *AI*, cioè sull'intelligenza artificiale. Se il film non c'è, cerca sul web il titolo originale con "4K Blu-ray review".
2. **Scegli con questa tabella.**
3. **Vuoi comprare il disco? Apri una o due delle recensioni collegate.** Cerca le parole *noise reduction* (riduzione del rumore), *grain* (grana) e *compression* (compressione).

| Il tuo caso | La scelta migliore |
|---|---|
| Ami il film e il disco 4K ha buone recensioni | **Blu-ray 4K.** Contiene [da 3 a 6 volte i dati dell'immagine](#la-compressione-il-vero-collo-di-bottiglia) di uno streaming 4K |
| Il disco 4K è "upscaled from a 2K master", cioè ingrandito da un master 2K | Spesso resta la versione migliore, grazie all'HDR e ai dati in più. Aspettati colori e contrasto migliori e solo un po' di dettaglio in più |
| Le recensioni criticano volti di cera, grana sparita o ritocchi con l'IA | Prima di pagare, confronta il disco 4K con il vecchio Blu-ray HD. [Più nuovo non vuol dire sempre migliore](#rimasterizzazioni-grana-e-ia) |
| Il disco 4K non esiste | Blu-ray HD o streaming 4K. Se lo streaming è in HDR, scegli quello 💬 |
| Lo guarderai una volta sola | Streaming, con [l'abbonamento che comprende il 4K](../settings/players.md#quale-piano-dà-4k-hdr-e-atmos). Il divano e la [modalità immagine](../settings/settings-explained.md#modalità-immagine) contano più del servizio 💬 |

Per un disco 4K serve un [lettore Blu-ray 4K](../settings/players.md#lettori-blu-ray-4k): quelli normali non lo leggono. I dischi 4K non hanno blocchi regionali, quindi vanno bene anche se li compri all'estero ([High-Def Digest](https://bluray.highdefdigest.com/news/show/everything-we-know-about-ultra-hd-bluray/26595)). Il Blu-ray HD nella stessa confezione invece può averne uno.

**Tre parole sulla confezione che non dicono abbastanza.** "4K" è la dimensione dell'immagine sul disco, qualunque fosse quella del film finito. "Rimasterizzato" dice che qualcuno ci ha lavorato, non che ha lavorato bene. "HDR" non dice [quanto diventa luminosa l'immagine](04-hdr.md#la-scritta-hdr-sulla-scatola).

## Il viaggio di un film

| Tappa | Che cosa succede | Che cosa cambia |
|---|---|---|
| 1. **Riprese** | Negativo su pellicola o file della cinepresa digitale | Obiettivi, pellicola e messa a fuoco decidono quanto dettaglio esiste |
| 2. **Finitura** | Montaggio, effetti visivi, color grading | Nasce il **master**. La sua risoluzione, 2K o 4K, si decide qui |
| 3. **Cinema** | Un file compresso, il *DCP* | Pochissimo |
| 4. **Versione per la casa** | Un nuovo color grading per le TV, in HDR e in SDR | Colori e luminosità si adattano a una TV |
| 5. **Disco o streaming** | Compressione forte | Si perdono prima la grana e i particolari più fini, poi le sfumature morbide |

![Barre in scala con i dati dell'immagine di un film 4K al secondo. Il film non compresso richiede 7.644 megabit al secondo, il file per il cinema fino a 250, un Blu-ray 4K fino a 100, uno streaming 4K da 12 a 26](../assets/charts/film-path.svg)

✅ La prima barra è un nostro calcolo: 4096 × 2160 pixel, tre valori da 12 bit ciascuno, 24 volte al secondo. Il limite del cinema è nella [specifica DCI](https://documents.dcimovies.com/DCSS/release/1.5.1/), quello del disco in una [guida Dolby](https://professional.dolby.com/siteassets/pdfs/dolby_vision_uhd_bluray_authoring_workflow.pdf) che cita la specifica del Blu-ray. I valori dello streaming sono [mediane misurate](#la-compressione-il-vero-collo-di-bottiglia).

Uno streaming conserva meno dell'1 % di quei dati, un disco circa l'1 %. Questo non significa l'1 % della qualità. La compressione butta via per primo ciò che l'occhio nota meno, e lo fa molto bene. Le differenze si vedono nelle scene difficili: grana, fumo, pioggia, cieli scuri.

### Prima dei computer: pellicola dall'inizio alla fine

Per gran parte del secolo scorso i computer non c'entravano. Il montatore tagliava una copia economica, la *copia lavoro*. Poi il laboratorio tagliava il negativo originale allo stesso modo. Il colore di ogni scena si regolava in stampa, dosando la luce rossa, verde e blu. Nelle sale arrivavano copie di copie ([il processo, passo per passo](https://www.dehancer.com/learn/articles/the-classic-color-film-production-process)).

Oggi è una buona notizia. Il negativo originale contiene [più dettaglio delle copie](#quanta-risoluzione-ha-la-pellicola) viste dal pubblico. Una nuova scansione di un vecchio film può quindi apparire più nitida a casa tua che in molti cinema dell'epoca. 💬

### Il Digital Intermediate

Intorno al 2000 la finitura è passata ai computer. Il negativo viene scansionato, poi il film si monta, si colora e si conserva in file: è il **Digital Intermediate**, o DI. Di solito tutto ciò che compri o guardi in streaming parte da lì.

A rendere famoso il metodo è stato *Fratello, dove sei?* (*O Brother, Where Art Thou?*, 2000). Roger Deakins passò circa dieci settimane a trasformare il verde del Mississippi in un giallo secco, partendo da una scansione di circa 2K ([*American Cinematographer*, 2000](https://theasc.com/article/o-brother-cinematography-deakins/)). ⚠️ Spesso lo si definisce il primo film fatto così. Lo stesso articolo dice però che *Pleasantville* (1998) era già stato digitalizzato dall'inizio alla fine.

<details markdown="1">
<summary>Per esperti: risoluzioni, date e dimensioni dei file</summary>

- ✅ I file per il cinema sono in 2K (2048 × 1080) o in 4K (4096 × 2160), a 12 bit e senza sottocampionamento del colore ([specifica DCI](https://documents.dcimovies.com/DCSS/release/1.5.1/)). Un film panoramico in 2K usa circa 2048 × 858 pixel, 1,8 milioni. Lo stesso film su un disco 4K occupa circa 3840 × 1600 pixel, 6,1 milioni.
- ✅ All'inizio del 2006 la maggior parte dei DI era ancora in 2K. EFILM, uno dei laboratori principali, aveva finito in 4K due film nel 2004 (*Spider-Man 2* e *Ocean's Twelve*) e sei nel 2005 ([TVBEurope](https://www.tvbeurope.com/production-post/4k-digital-efilm-leads-feature-charge)). 🎬 Secondo un video, *Spider-Man 2* fu il primo film scansionato e masterizzato in 4K, con gli effetti visivi calcolati in 2K ([video 11:57](https://youtu.be/yN0H_WfWOp4?t=717)). Per gli effetti in 2K non abbiamo trovato una seconda fonte leggibile.
- ✅ I master sono enormi. I file 4K di *Jarhead* (2005) occupavano quasi 10 TB (stesso articolo). Due ore a 7.644 Mbps fanno 6,9 TB, secondo i nostri conti. ⚠️ Un video stima 1,7 TB per *Blade Runner 2049* ([video 16:19](https://youtu.be/yN0H_WfWOp4?t=979)), ma presuppone un file ProRes, cioè compresso.
- ✅ La specifica DCI stessa fa un esempio: 377 GB per un film di tre ore al bitrate massimo del cinema, audio compreso.
- ❌ "I film di Christopher Nolan non hanno un Digital Intermediate" ([video 28:23](https://youtu.be/yN0H_WfWOp4?t=1703)). È vero per le copie su pellicola di *Oppenheimer* (2023), fatte solo con la chimica. Le versioni per il cinema digitale nascono da scansioni in 8K, con un color grading a parte ([note tecniche](https://in70mm.com/presents/1970_imax/2023_oppenheimer/format/index.htm), [8K Association](https://8kassociation.com/oppenheimer-scanned-in-8k/)).

</details>

## 4K nativo o 2K ingrandito?

Se il master è in 2K, una versione "4K" è un **upscaling**: un computer ingrandisce l'immagine e non compare nessun nuovo dettaglio. Per averne di più c'è un solo modo: tornare al negativo, scansionarlo di nuovo e ricostruire il film. Se il film è stato girato in digitale, lo studio deve ricostruirlo dai file della cinepresa, sempre che contengano più di 2K.

**Un film ingrandito può comunque essere la versione da comprare.** Rispetto al Blu-ray HD, il disco 4K aggiunge l'HDR, sfumature di luminosità più fini e molti più dati. Prendi *Mad Max: Fury Road* e *The Social Network*, tutti e due ingranditi. I recensori hanno trovato poco dettaglio in più ("trascurabile" nel secondo) e progressi evidenti nel colore e nel contrasto ([AreaDVD](https://www.areadvd.de/reviews/mad-max-fury-road-ultra-hd-blu-ray/), in tedesco; [Home Theater Forum](https://www.hometheaterforum.com/the-social-network-columbia-classics-vol-2-uhd-review/)).

Sei dischi molto noti, controllati in due posti:

| Film | Master secondo 4KFilmDb | Voto | Seconda fonte |
|---|---|---|---|
| [*Blade Runner 2049*](https://4kfilmdb.com/uhd-reference/disc/blade-runner-2049-2017.html) | 4K nativo | 9,6 | Girato in 3,4K, finito in 4K ([What Hi-Fi?](https://www.whathifi.com/features/blade-runner-2049-4k-ultra-hd-blu-ray-review)) |
| [*The Fellowship of the Ring*](https://4kfilmdb.com/uhd-reference/disc/the-lord-of-the-rings-the-fellowship-of-the-ring-2001.html) (La Compagnia dell'Anello) | 2K ingrandito | 9,0 | ⚠️ **Non concorda:** negativo scansionato di nuovo in 4K, ingrandite solo le inquadrature con effetti digitali ([No Film School](https://nofilmschool.com/lord-of-the-rings-4k), [The FPS Review](https://www.thefpsreview.com/2020/11/29/the-lord-of-the-rings-trilogy-4k-set-gets-positive-reviews/)) |
| [*The Social Network*](https://4kfilmdb.com/uhd-reference/disc/the-social-network-2010.html) | 2K ingrandito | 8,4 | Concorda ([Home Theater Forum](https://www.hometheaterforum.com/the-social-network-columbia-classics-vol-2-uhd-review/)) |
| [*Prometheus*](https://4kfilmdb.com/uhd-reference/disc/prometheus-2012.html) | 2K ingrandito | 8,1 | Concorda ([High-Def Digest](https://ultrahd.highdefdigest.com/45774/prometheusultrahdbluray.html)) |
| [*Mad Max: Fury Road*](https://4kfilmdb.com/uhd-reference/disc/mad-max-fury-road-2015.html) | 2K ingrandito | 8,0 | Concorda ([High-Def Digest](https://ultrahd.highdefdigest.com/30655/madmaxfuryroadultrahdbluray.html), [AreaDVD](https://www.areadvd.de/reviews/mad-max-fury-road-ultra-hd-blu-ray/)) |
| *Big Fish* | Non in elenco | – | Nuova scansione 4K del negativo; il DI originale era in 2K ([Home Theater Forum](https://www.hometheaterforum.com/big-fish-uhd-review/)) |

Controllato il 30 dicembre 2026.

❌ Secondo un'affermazione diffusa, *Il Signore degli Anelli* in 4K è solo un master 2K ingrandito ([video 26:15](https://youtu.be/yN0H_WfWOp4?t=1575)). Non corrisponde a quanto si leggeva all'uscita dei dischi. ⚠️ Quegli articoli potrebbero avere un'unica origine, il sito *The Digital Bits*, e non abbiamo trovato dichiarazioni dello studio. Descrivono un misto: nuove scansioni 4K per gran parte delle immagini, 2K ingrandito per molte inquadrature con effetti.

<details markdown="1">
<summary>Per esperti: quanto fidarsi di 4KFilmDb</summary>

- **Che cos'è.** Un sito indipendente gestito da una sola persona, che si presenta come calibratore di schermi certificato ISF. Elenca 1.388 dischi. Offre anche un [connettore](https://4kfilmdb.com/connect/) gratuito, in sola lettura, con cui i chatbot possono cercare un disco.
- **Il voto è una media di opinioni**, non una misura. Per ogni disco raccoglie i voti che da due a sette siti di recensioni danno al video, e li riporta su una scala da 10. I dischi confermati come 4K nativi ricevono 0,2 punti in più.
- **La media può nascondere un disaccordo.** Per *The Social Network* i voti vanno da 4 a 10. Guarda i singoli voti nella pagina del disco.
- **La riga *Master* non indica la fonte**, e almeno in un caso qui sopra altri articoli la smentiscono. Se il tuo acquisto dipende da quella riga, controlla una recensione.
- **Le note sull'IA** citano una fonte per ogni disco e distinguono ciò che ha confermato lo studio da ciò che ha riferito un recensore.
- **I dati sullo streaming** li misura la stessa persona, con apparecchi di consumo. Il metodo non è descritto nei dettagli e una parte dei dati è riservata agli abbonati.
- ⚠️ Per lo stesso scopo si consiglia spesso il sito *Real or Fake 4K*, ma non è più al suo indirizzo: il 30 dicembre 2026 portava a un sito che non c'entra nulla.

</details>

### Quanta risoluzione ha la pellicola?

Circa 4K per un buon negativo 35 mm, molto meno per le copie proiettate nei cinema.

✅ Nelle prove pubblicate, un negativo 35 mm a grana fine registrava dettagli fino a 0,006 mm. Sono circa **4150 × 3110 "pixel"** su un fotogramma Super 35, 2060 × 1240 sul Super 16 e 8750 × 3840 sulla pellicola 65 mm ([Kiening, *4K+ Systems Theory Basics*](https://s3-eu-west-1.amazonaws.com/s3-euw1-ap-pe-ws4-cws-documents.ri-prod/9781138542204/VES-CompanionWebsite-Chp6-024kSystemsTheoryBasicsforMotionPictureImaging-REVISED-9June.pdf)). Una versione 4K di un film girato in 35 mm ha quindi senso. Per un film in Super 16 aggiunge poco, a parte una grana resa meglio. 💬

⚠️ È il caso migliore: pellicola poco sensibile, obiettivo nitido, fuoco perfetto. Le pellicole sensibili per le scene notturne, i vecchi obiettivi e gli effetti ottici contengono meno dettaglio.

<details markdown="1">
<summary>Per esperti: perché si scansiona oltre il 4K e che cosa perdono le copie</summary>

- **Conviene scansionare a una risoluzione più alta di quella finale.** Lo stesso studio mostra che una scansione 4K di un negativo 35 mm mantiene un contrasto utile solo fino a circa 3K, perché lo scanner stesso ammorbidisce i dettagli più fini. Consiglia di scansionare in 6K e ridurre a 4K. Una "scansione 8K" sulla confezione può quindi servire anche per un disco 4K.
- **A ogni copia i dettagli fini perdono contrasto.** Nell'esempio dello studio, un dettaglio da 50 coppie di linee per millimetro scende dal 33 % di contrasto sul negativo all'11 % sulla copia per le sale. L'autore precisa che è un calcolo ideale: le copie vere fanno peggio.
- ❓ Un articolo della SMPTE ha misurato tutta la catena fino allo schermo ([Baroncini, Mahler e Sintas, 2004](https://journal.smpte.org/periodicals/SMPTE%20Motion%20Imaging%20Journal/113/2-3/10/)). Abbiamo potuto leggere solo il riassunto, che non riporta cifre.
- ⚠️ "I film si masterizzano in 2K perché dalla maggior parte dei posti in sala il 2K e il 4K sono indistinguibili" ([video 14:07](https://youtu.be/yN0H_WfWOp4?t=847)). Per uno schermo di 12 m lo stesso studio calcola il contrario: più di metà del pubblico vede i dettagli fino al limite di un proiettore 4K. ❓ Di solito la scelta del 2K si spiega con i costi e con gli effetti visivi in 2K, ma non abbiamo trovato studi.
- Le prove sono state fatte con cineprese, scanner e registratori ARRI. A chi produce scanner per pellicola questa conclusione fa comodo.

</details>

### IMAX 70 mm

Un negativo IMAX ha circa **dieci volte** l'area di un classico fotogramma 35 mm e tre volte quella della normale pellicola 65 mm ([disegnati in scala](05-aspect-ratios.md#breve-storia-dei-formati)). Più area vuol dire più dettaglio e grana più fine.

A casa lo vedi scansionato e ridotto a 4K, come tutto il resto. Restano un'immagine molto pulita, con poca grana, e a volte scene che [riempiono tutto lo schermo](05-aspect-ratios.md#imax-e-i-film-che-cambiano-formato). 💬

<details markdown="1">
<summary>Affermazioni sull'IMAX, controllate</summary>

- ❌ "L'IMAX è quattro volte il 35 mm" ([video 28:23](https://youtu.be/yN0H_WfWOp4?t=1703)). È circa dieci volte il fotogramma Academy, oppure otto volte il Super 35, che è più grande. A quattro si avvicina il 70 mm più piccolo, con cinque perforazioni per fotogramma: da 2,6 a 3,4 volte.
- ❌ "Solo quattro cinema al mondo proiettano la pellicola IMAX" (stesso video, [28:55](https://youtu.be/yN0H_WfWOp4?t=1735)). *Oppenheimer* è stato proiettato così in **30** cinema ([CNBC](https://www.cnbc.com/2023/07/19/where-to-watch-oppenheimer-in-70mm-imax-.html)).

</details>

## Quando il 4K si vede davvero

Dipende dalla grandezza dello schermo e da dove ti siedi. Su una TV da 65" il 4K comincia a mostrare più dettaglio dell'HD a una distanza tra **4,0 e 2,6 m**. Più ti avvicini, più la differenza cresce. Da più lontano restano gli altri vantaggi di una versione 4K: l'HDR e i dati in più.

La tabella per tutte le misure, la formula e gli studi sono in [Stanza, distanza e luce](10-room-and-distance.md#quando-il-4k-si-vede-davvero).

## Rimasterizzazioni, grana e IA

**La grana fa parte dell'immagine.** La pellicola è fatta di cristalli minuscoli, diversi in ogni fotogramma. Quella trama viva porta con sé i dettagli più fini. Se la togli, i volti diventano di cera.

Una nuova versione può migliorare la vecchia oppure rovinarla. Ecco le parole da riconoscere, anche in inglese:

| Parola | Che cosa significa | Buon segno | Cattivo segno |
|---|---|---|---|
| **Restauro, nuova scansione** | Il negativo è stato scansionato e riparato | "4K scan of the original camera negative" (scansione 4K del negativo originale) | "From an existing master" (da un master già esistente) |
| **Nuovo color grading** (*regrade*) | Colori e contrasto sono stati rifatti, spesso per l'HDR | Approvato dal regista o dal direttore della fotografia | Tinte strane, assenti in tutte le versioni precedenti |
| **Riduzione del rumore** (DNR) | Un software ha lisciato la grana | "Grain intact" (grana intatta), "filmic" (da pellicola) | "Waxy" (ceroso), "smeared" (impastato), "soft faces" (volti poco nitidi) |
| **Upscaling o ritocco con l'IA** | Un software ha inventato dettagli che nell'originale non c'erano | Usato su poche inquadrature rovinate | Volti strani sullo sfondo, capelli come fili di ferro |

Qualche caso per allenare l'occhio:

- ⚠️ ***Terminator 2*** (disco 4K, 2017): grana ridotta al minimo, con immagini spesso troppo lisce ([Home Theater Forum](https://www.hometheaterforum.com/terminator-2-judgement-day-uhd-review/)). Sullo stesso sito, l'esperto di restauro Robert Harris ha risposto: "Cambiare il Blu-ray con questo? No" ([recensione](https://www.hometheaterforum.com/words-terminator-2-4k-uhd-blu-ray/)). 💬
- ⚠️ ***Aliens*, *True Lies*, *The Abyss*** (2024): elaborati con software di apprendimento automatico. Nei primi due si vedono errori su alcuni volti dello sfondo ([/Film](https://www.slashfilm.com/1735529/how-spot-ai-movies/)). Medie su 4KFilmDb: 7,6, 7,5 e 8,9.
- ***Titanic*** (2023): nuove scansioni 4K rifinite con lo stesso tipo di software, secondo l'elenco indicato più sotto. Media sullo stesso sito: 9,6, tra le migliori.
- ***The Terminator*** (2024): un master 2K ingrandito con l'IA, con la supervisione di James Cameron. Il recensore l'ha trovato comunque molto migliore dei dischi precedenti ([Home Theater Forum](https://www.hometheaterforum.com/the-terminator-uhd-review/)).
- ***Se7en*** (2025): David Fincher ha usato l'IA per rendere più nitide alcune inquadrature fuori fuoco, non tutto il film ([TheWrap](https://www.thewrap.com/david-fincher-uses-ai-to-enhance-se7en-4k-remaster/)).

L'IA è quindi uno strumento, e il risultato dipende da come la si usa. 4KFilmDb tiene un [elenco dei dischi elaborati](https://4kfilmdb.com/uhd-reference/ai-processed.html): 8 alla fine del 2026, ognuno con la sua fonte. ⚠️ Se un film manca dall'elenco, non è detto che sia intatto: forse nessuno l'ha segnalato.

**Sulla tua TV** disattiva la [riduzione del rumore](../settings/settings-explained.md#miglioramenti-dellimmagine), altrimenti sarà la TV a fare lo stesso danno.

<details markdown="1">
<summary>Per esperti: la grana nello streaming</summary>

- La grana è casuale, quindi è la cosa più difficile da comprimere. ✅ Per questo Netflix la toglie prima della compressione e lascia che la tua TV ne aggiunga una artificiale, simile all'originale (*film grain synthesis*, con il codec AV1). Nelle sue prove su circa 300 titoli ha risparmiato il 36 % dei dati a 1080p e oltre ([Netflix, 2025](https://netflixtechblog.com/av1-scale-film-grain-synthesis-the-awakening-ee09cfdff40b)). Sono cifre dell'azienda stessa.
- In questo tipo di streaming la grana ha l'aspetto di quella originale, ma non lo stesso disegno. 💬 È meglio dei blocchi impastati di uno streaming scadente, ma è più lontana dal film rispetto a un buon disco.
- A volte ridurre il rumore è una scelta degli autori. Un recensore l'ha notato in *Il Signore degli Anelli*, rimasterizzato con la supervisione di Peter Jackson ([High Def Disc News](https://highdefdiscnews.com/2020/12/02/the-lord-of-the-rings-the-motion-picture-trilogy-4k-uhd-blu-ray-review/)).

</details>

## La compressione, il vero collo di bottiglia

Il **bitrate** è la quantità di dati al secondo, in megabit (Mbps). A parità di tipo di compressione, più dati vogliono dire particolari più fini e meno errori.

![Grafico dei dati dell'immagine al secondo. Mediane dello streaming 4K: Paramount+ 12, Disney+ 15, Netflix 16, Prime Video 19, HBO Max 21, Apple TV+ 26 megabit al secondo. Undici versioni in Blu-ray HD vanno da 17 a 39, con mediana 35; tredici versioni in Blu-ray 4K da 46 a 92, con mediana 78](../assets/charts/bitrates.svg)

Streaming: mediane pubblicate da [4KFilmDb](https://4kfilmdb.com/streaming-reference/). Dischi: valori riportati in dieci recensioni di DVDBeaver ([una di queste](https://www.dvdbeaver.com/film11/4K_UHD_review_08/lone_star_4K_UHD.htm)), un campione piccolo e non casuale. Dati letti il 30 dicembre 2026.

| Versione | Dati dell'immagine al secondo | Due ore occupano circa |
|---|---|---|
| File per il cinema (DCP) | fino a 250 Mbps ✅ | 225 GB |
| Blu-ray 4K | fino a 100 Mbps; disco tipico del nostro campione 78 | 70 GB |
| Kaleidescape (film da scaricare, serve il suo lettore) | 80 in media, [dice l'azienda](https://www.kaleidescape.com/compare/) | 72 GB |
| Sony Pictures Core, *Pure Stream* | da 30 a 80, [dice Sony](https://experience.sony-asia.com/my/tvhomecinema/exploredetail/210) | da 27 a 72 GB |
| Blu-ray HD | disco tipico del nostro campione 35 | 32 GB |
| Streaming 4K | da 12 a 26 a seconda del servizio | da 11 a 23 GB |

✅ Le dimensioni sono calcolate da noi, solo per l'immagine.

**Che cosa ne segue:**

- **Tra un servizio e l'altro le differenze ci sono, ma sono più piccole** di quella tra un servizio qualsiasi e un disco. Se un film è su due servizi, scegli quello con il valore più alto nel grafico. 💬
- **Una linea internet più veloce non serve**, una volta che ne hai abbastanza. Netflix chiede [15 Mbps per il 4K](https://help.netflix.com/en/node/306): la qualità la decide il servizio, non la tua linea.
- **Tra Blu-ray HD e streaming 4K la sfida è equilibrata.** Il disco ha più dati per un quarto dei pixel, ma usa una compressione più vecchia e meno efficiente, 8 bit e niente HDR.

<details markdown="1">
<summary>Per esperti: perché i megabit non si confrontano direttamente, e i numeri dietro la tabella</summary>

- **I codec sono diversi.** ✅ In prove formali con spettatori, l'HEVC (dischi 4K e quasi tutti gli streaming 4K) ha richiesto in media il 59 % di dati in meno dell'AVC (la maggior parte dei Blu-ray HD) a parità di qualità ([Tan e altri](https://ieee-cas.org/media/video-quality-evaluation-methodology-and-verification-testing-hevc-compression-performance), riassunto). Il JPEG 2000 dei cinema comprime ogni fotogramma da solo e ha bisogno di molti più dati.
- **I film sono diversi.** ✅ Nel 2020 Netflix è passata da valori fissi (8, 10, 12 e 16 Mbps) a valori scelti titolo per titolo. La migliore versione 4K usa in media 8 Mbps, da 1,8 per un cartone animato semplice a 17,2 per un film d'azione ([Netflix](https://netflixtechblog.com/optimized-shot-based-encodes-for-4k-now-streaming-47b516b10bbb)). Questo valeva per l'SDR. Per l'HDR il passaggio si è concluso nel 2023, e i film difficili possono superare i 16 Mbps ([Netflix](https://netflixtechblog.com/all-of-netflixs-hdr-video-streaming-is-now-dynamically-optimized-e9e0cb15f2ba)). Un numero basso può quindi indicare solo un film semplice.
- **Una seconda misura per Apple.** ✅ Sul forum di FlatpanelsHD, nel 2019, due titoli di Apple TV+ hanno dato medie di 26 e 29 Mbps, con picchi di 41 ([discussione](https://www.flatpanelshd.com/flatforums/viewtopic.php?t=12779)). La guida di Apple per gli sviluppatori suggerisce circa 12-17 Mbps per il 4K in SDR e 14-20 in HDR, a 30 fps ([specifica HLS](https://developer.apple.com/documentation/http-live-streaming/hls-authoring-specification-for-apple-devices)). Il suo servizio va quindi oltre.
- **Per lo stesso disco circolano limiti diversi.** La sola immagine può usare fino a 100 Mbps. La guida Dolby citata sopra indica anche un limite più basso, 50, senza dire quando vale. La Blu-ray Disc Association pubblicizza [108 Mbps sui dischi da 66 GB e 128 su quelli da 100 GB](https://us.blu-raydisc.com/ultrahd-benefits/). ❓ Wikipedia riporta velocità di lettura del disco di 92, 123 o 144 Mbps. ⚠️ Un video usa 144 come bitrate del film ([video 25:41](https://youtu.be/yN0H_WfWOp4?t=1541)), ma l'immagine non può superare 100.
- **Porte di rete.** ⚠️ "Lo streaming è frenato dalle porte di rete da 100 Mbps delle TV" ([video 19:37](https://youtu.be/yN0H_WfWOp4?t=1177)). Con 12-26 Mbps non è un limite. La porta conta invece per il servizio di Sony, che per la qualità massima chiede una linea da 115 Mbps e consiglia di usare il Wi-Fi.
- **Dati per pixel**, un nostro calcolo: Blu-ray HD 0,71 bit, Blu-ray 4K 0,39, uno streaming a 16 Mbps 0,08. Con il risparmio del 59 % dell'HEVC, il disco HD vale circa 0,29: ancora più del triplo dello streaming, *per pixel*. Lo streaming però ha quattro volte i pixel.

</details>

## Sottocampionamento del colore: 4:4:4, 4:2:2, 4:2:0

L'occhio vede i dettagli fini molto meglio nella luminosità che nel colore. Il video ne approfitta: registra la luminosità di ogni pixel, ma il colore solo per piccoli gruppi di pixel.

![Otto pixel per otto con una forma rossa su fondo blu, in tre versioni. Il 4:4:4 conserva un colore per ogni pixel, il 4:2:2 uno ogni due, il 4:2:0 uno ogni quattro. La luminosità resta nitida in tutte e tre, mentre il colore del bordo si mescola](../assets/charts/chroma.svg)

| Nome | Un campione di colore ogni | Dati | Dove si usa |
|---|---|---|---|
| **4:4:4** | pixel | 100 % | File per il cinema, computer, giochi |
| **4:2:2** | 2 pixel affiancati | 67 % | Videocamere, produzione TV |
| **4:2:0** | blocco di 4 pixel | 50 % | **Tutti i dischi e gli streaming per la casa** |

✅ Disegno nostro; i tre schemi sono definiti nella [ITU-R BT.2020](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2020-2-201510-I!!PDF-E.pdf).

**Che cosa fare: niente.** Quasi tutti i film ti arrivano in 4:2:0 e nessuna impostazione può riportare indietro i campioni mancanti. Su un disco 4K il colore ha comunque la risoluzione dell'HD. Se scegli 4:4:4 o 4:2:2 nel menu di un lettore o di un box, decidi solo quale apparecchio riempie i vuoti. Lascia *Auto*, oppure segui la pagina sui [lettori](../settings/players.md#perché-il-lettore-conta). La scelta conta per il testo sullo schermo di un computer.

<details markdown="1">
<summary>Per esperti: nomi, prove e un'avvertenza</summary>

- I numeri descrivono un blocco largo 4 pixel e alto 2: 4 campioni di luminosità per riga, poi i campioni di colore della prima riga e quelli della seconda.
- Il Blu-ray 4K è in 4:2:0 a 10 bit; il Blu-ray HD ha 8 bit ([High-Def Digest](https://bluray.highdefdigest.com/news/show/everything-we-know-about-ultra-hd-bluray/26595)). ✅ Nei cinema il sottocampionamento è vietato ([specifica DCI](https://documents.dcimovies.com/DCSS/release/1.5.1/)).
- Si vede? In una prova del 2019 con 22 persone e due scene HDR, gli spettatori non distinguevano in modo affidabile il 4:2:0 dal 4:4:4 in movimento. La differenza emergeva solo nei fermi immagine ingranditi ([sintesi](https://daejeonchronicles.com/2023/09/04/420-indistinguishable-from-444/)). ⚠️ Abbiamo letto una sintesi, non lo studio, e nella prova non c'erano volti né paesaggi.
- Il disegno fa la media del colore di ogni blocco. I codificatori veri usano filtri migliori, quindi i bordi reali sono un po' più morbidi e meno a blocchi.

</details>

## Il banding non dipende dal gamut

Il **banding** è quello che vedi quando un cielo uniforme si spezza in strisce. Le cause sono due:

1. **Troppo pochi livelli.** Il numero di livelli di luminosità dipende dalla **profondità di bit**.
2. **Troppa compressione.** Per risparmiare dati, il codificatore riduce una sfumatura morbida a poche zone di colore piatto.

![Una sfumatura scura larga quanto lo schermo, registrata a 8 e a 10 bit. A 8 bit ha 12 tonalità, larghe circa 350 pixel ciascuna su uno schermo 4K; a 10 bit ne ha 45, larghe circa 90 pixel](../assets/charts/bit-depth.svg)

✅ Calcolo nostro con i livelli video della [ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf).

| | 8 bit | 10 bit |
|---|---|---|
| Passi dal nero al bianco | 219 | 876 |
| Dove si usano | Blu-ray HD, video normale | HDR, Blu-ray 4K, quasi tutti gli streaming 4K |

**Che cosa fare:** scegli la versione HDR o 4K, su disco se puoi. Se le strisce ti danno ancora fastidio, metti la [riduzione del banding](../settings/settings-explained.md#miglioramenti-dellimmagine) della TV al livello più basso.

❌ Un video attribuisce le strisce nelle scene arancioni di *Blade Runner 2049* allo spazio colore Rec.709: gli arancioni intermedi "non esistono" ([video 18:31](https://youtu.be/yN0H_WfWOp4?t=1111)). Il [gamut](03-color.md#gamut-quali-colori) decide *quali* colori sono possibili; i bit e la compressione decidono *quanti livelli* ci sono tra due colori.

<details markdown="1">
<summary>Per esperti: livelli, prove e altre due correzioni</summary>

- Il video non usa tutti i codici. I "256 livelli" diventano 220 (da 16 a 235) a 8 bit, e i "1024" diventano 877 (da 64 a 940) a 10.
- Le scene scure sono il caso peggiore. Al 5 % del segnale, un passo a 8 bit vale il 23 % di luce in più, un passo a 10 bit il 6 % (calcolo nostro, gamma 2.4).
- L'HDR distribuisce i suoi codici su un intervallo di luce molto più ampio, quindi dei 10 bit ha *bisogno*. Non è automaticamente quattro volte più sfumato dell'SDR.
- ✅ Il banding sfugge alle solite misure di qualità. In uno studio di Netflix, gli spettatori hanno visto strisce fastidiose in video che ottenevano buoni punteggi con le metriche standard. Un leggero rumore aggiunto apposta (*dithering*) le nasconde ([Tandon e altri, 2021](https://arxiv.org/abs/2102.00079)).
- ⚠️ Lo stesso video dice che il Rec.709 copre il 35 % dei colori visibili e il DCI-P3 il 53 %. Sono cifre ripetute spesso, ma le aree sul consueto diagramma CIE 1931 ne danno altre: noi calcoliamo 33,5 % e 45,5 %, e 63,4 % per il Rec.2020. Il metodo è in [Colore](03-color.md#gamut-quali-colori). Il video chiama inoltre il P3 uno standard di compressione, mentre è un insieme di colori.
- 🎬 Un film masterizzato in P3 e registrato in un file Rec.2020 non guadagna colori ([video 24:34](https://youtu.be/yN0H_WfWOp4?t=1474)). Lo stesso video dice che *Spider-Man: Into the Spider-Verse* (Spider-Man - Un nuovo universo) usa davvero colori oltre il P3 ([video 25:07](https://youtu.be/yN0H_WfWOp4?t=1507)).

</details>
