# I formati HDR, uno per uno

> HDR10, HDR10+, HLG e Dolby Vision: da dove viene ognuno, come funziona, che cosa fa meglio e peggio degli altri. L'HDR in sé è spiegato nella pagina [HDR](04-hdr.md). Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

1. **Con le app della TV, niente.** App e TV scelgono il formato migliore che supportano entrambe.
2. **Con un box o con file tuoi,** apri i [file di prova HDR](16-test-files.md#file-hdr). Mostrano quali formati funzionano davvero, non solo quale logo compare.
3. **Non scegliere una TV per i suoi formati.** Luminosità, nero e local dimming contano di più. 💬
4. Se di un film esistono due versioni, prendi quella che la tua TV supporta. Tra l'HDR10 e un formato *dinamico*, su una TV di fascia media, prendi quello dinamico.

## Tutti i formati a colpo d'occhio

| | HDR10 | HDR10+ | Dolby Vision | HLG |
|---|---|---|---|---|
| Chi l'ha creato | Un gruppo di aziende, 2015 | Samsung, Panasonic, 20th Century Fox, 2017–2018 | Dolby, 2014 | BBC e NHK, 2015 |
| Curva | PQ, assoluta | PQ, assoluta | PQ, assoluta | HLG, relativa |
| Istruzioni per la TV | Un'etichetta per tutto il film | Nuove a ogni scena | Nuove a ogni scena, più le correzioni del colorist | Non servono |
| Bit nel file | 10 | 10 o più | 10; fino a 12 con due strati | 10 |
| Costo per chi lo usa nei prodotti | Nessuno | Quota annua, nessuna royalty per apparecchio | Licenza di Dolby | Nessuno |
| Su una TV che non lo ha | Ce l'hanno tutte le TV HDR | Si vede come HDR10 | Dipende dal [profilo](#i-profili) | Una TV SDR mostra un'immagine accettabile, con dei limiti |
| Dove lo trovi | Ovunque | Prime Video, Netflix, alcuni dischi | Netflix, Apple TV, molti dischi | TV in diretta, telefoni, videocamere |
| TV | Tutte le TV HDR | Non LG, non Sony | Non Samsung | Quasi tutte le TV HDR |

✅ Le fonti di ogni riga sono nelle sezioni qui sotto. Per TV e servizi vedi anche [HDR10, HDR10+, Dolby Vision](04-hdr.md#hdr10-hdr10-dolby-vision).

![Linea del tempo di codec video, formati HDR e formati audio dal 1990 al 2026](../assets/charts/formats-timeline.svg)

## Metadati statici e dinamici

Il film è stato finito su un monitor da studio molto luminoso. La tua TV di solito lo è meno, quindi deve comprimere le parti più chiare: è il [tone mapping](04-hdr.md#tone-mapping). I **metadati** sono appunti che viaggiano insieme all'immagine e aiutano la TV a farlo.

- **Statici:** un solo appunto per tutto il film, per esempio "il punto più luminoso è 4.000 nit". Una scena buia e un campo di neve ricevono lo stesso trattamento.
- **Dinamici:** un appunto nuovo per ogni scena. Una scena buia, che non ha bisogno di essere compressa, può restare com'è.

Il vantaggio dipende dalla TV. ⚠️ Più la TV si avvicina alla luminosità del film, meno c'è da comprimere, e più la differenza si riduce. Lo dice anche un'azienda che produce materiale in HDR10+ ([FF Pictures](https://ff.de/hdr10plus-metadata-test/)).

❓ Non abbiamo trovato prove alla cieca pubblicate che mostrino lo stesso film sulla stessa TV in HDR10, HDR10+ e Dolby Vision. Gli articoli di confronto usano TV diverse, o master diversi, quindi non possono dire quanto valga il formato in sé.

## HDR10

**In breve:** il terreno comune. Ce l'hanno tutte le TV HDR, tutti i dischi 4K e tutti i servizi.

**Storia.** Nell'agosto 2015 l'associazione americana del settore, la CEA (oggi CTA), stabilì che cosa deve avere una TV per dirsi "compatibile HDR" e chiamò il segnale *HDR10 Media Profile* ([Sports Video Group](https://www.sportsvideo.org/2015/08/28/cea-defines-hdr-as-it-applies-to-uhd-sets/)). Dal 2016 l'Ultra HD Blu-ray lo rende obbligatorio.

**Come funziona.** Curva PQ, 10 bit, colori BT.2020, 4:2:0. Due etichette facoltative descrivono il film: il monitor dello studio (SMPTE ST 2086) e il pixel e il fotogramma più luminosi (MaxCLL e MaxFALL).

| Punti forti | Punti deboli |
|---|---|
| Funziona ovunque | Una sola etichetta per tutto il film |
| Libero e aperto | Due TV possono mostrare lo stesso film in modo molto diverso |
| È lo strato di base di quasi tutti gli altri formati | Le etichette possono mancare o essere sbagliate, e una TV può ignorarle |

**Prova tu:** i due file *hdr10-says* del nostro [pacchetto di prova](16-test-files.md#file-hdr) contengono la stessa immagine con etichette diverse.

## HDR10+

**In breve:** l'HDR10 con appunti per ogni scena. Senza royalty, ma assente sulle TV LG e Sony.

**Storia.** ✅ Annunciato nell'aprile 2017 come estensione dell'HDR10. Da giugno 2018 una società dei fondatori, HDR10+ Technologies, gestisce la licenza e le prove ([documento sull'ecosistema HDR10+](https://hdr10plus.org/wp-content/uploads/2025/12/HDR10_Ecosystem_updated_Dec2025.pdf), 2025). Prime Video lo usa da dicembre 2017. Netflix lo ha aggiunto a marzo 2025, solo in AV1 ([Netflix](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80), [FAQ HDR10+](https://hdr10plus.org/faq-category/hdr10/)).

**Come funziona.** ✅ Ogni scena porta con sé un piccolo riassunto della sua luce: il massimo di ogni colore, la media e come è distribuita la luminosità. Può contenere anche una *curva guidata*, cioè un suggerimento per il tone mapping di uno schermo di una certa luminosità ([documento tecnico](https://hdr10plus.org/wp-content/uploads/2023/11/HDR10_WhitePaper.pdf), [SMPTE ST 2094-40](https://pub.smpte.org/latest/st2094-40/st2094-40-2020.pdf)). Gli apparecchi che non conoscono questi appunti li saltano e mostrano l'HDR10.

| Punti forti | Punti deboli |
|---|---|
| Scena per scena, come il Dolby Vision | Meno film del Dolby Vision, soprattutto su disco 💬 |
| Ripiega sempre sull'HDR10 | Nessuna TV LG o Sony |
| Nessuna royalty per apparecchio | Gli appunti di solito li calcola un programma, senza la mano del colorist 💬 |
| Una certificazione controlla il risultato | |

<details markdown="1">
<summary>Per esperti: profili A e B</summary>

- I file si descrivono come **profilo A** (solo le statistiche della scena) o **profilo B** (statistiche più la curva di Bézier). Lo strumento libero [hdr10plus_tool](https://github.com/quietvoid/hdr10plus_tool) lo verifica. ❓ I documenti pubblici descrivono tutti e due i tipi di dati, ma non usano le due lettere.
- La curva ha un tratto dritto fino a un *punto di ginocchio*, poi una curva di Bézier con al massimo 15 ancore secondo lo standard. Il nostro file di prova ne usa nove.
- Gli appunti viaggiano come messaggio dentro il video (SEI nell'HEVC, unità di metadati nell'AV1, ITU-T T.35 in tutti e due). Un programma che riscrive il file può perderli senza avvisare.
- **HDR10+ Advanced** (2026) aggiunge dati sulla luce della stanza e sul motion smoothing: vedi [i nuovi formati](04-hdr.md#i-nuovi-formati-dolby-vision-2-e-hdr10-advanced).

</details>

## Dolby Vision

**In breve:** il sistema più completo per i film, e il più complicato. Assente sulle TV Samsung.

**Storia.** ✅ Dolby lo presentò al CES di gennaio 2014, con Amazon, Vudu e Microsoft come primi partner e prototipi di Sharp e TCL ([High-Def Digest](https://www.highdefdigest.com/news/show/_Dolby_Announces_Dolby_Vision_with_Partners_Sharp_Amazon_VUDU_TCL__Microsoft/13502)). Le prime TV in vendita le mostrò Vizio nell'aprile 2015 ([What Hi-Fi](https://www.whathifi.com/news/first-dolby-vision-tvs-revealed-vizio)). Il primo disco 4K fu *Cattivissimo me*, nel 2017 ([What Hi-Fi](https://www.whathifi.com/news/despicable-me-first-4k-blu-ray-disc-dolby-vision)). È quindi più vecchio dell'HDR10, anche se sembra il suo successore "di lusso".

**Come funziona.** Un programma misura ogni inquadratura. Poi il colorist controlla il film su uno schermo meno luminoso e corregge quello che non va; queste correzioni (*trim*) viaggiano con il film. La TV usa le misure, i trim e una descrizione del proprio pannello per adattare l'immagine.

| Punti forti | Punti deboli |
|---|---|
| Appunti per ogni inquadratura, controllati da una persona | Licenza a pagamento |
| Dolby mette a punto la TV insieme al produttore | Diversi [profili](#i-profili) incompatibili tra loro |
| La scelta più ampia di film e serie | Colori sbagliati se il lettore ignora il profilo 5 |
| I dischi e il profilo 8.1 funzionano anche come HDR10 | Alcune TV limitano quello che puoi cambiare in questa modalità |

### I profili

Un profilo dice come è memorizzata l'immagine. Nello streaming non lo vedi mai. Con i file tuoi decide se il film parte oppure no.

| Profilo | Dove lo trovi | Senza Dolby Vision appare |
|---|---|---|
| **5** | Streaming | ❌ Con i colori sbagliati: viola e verde |
| **7** | Dischi 4K: un'immagine di base più uno strato di miglioramento | HDR10 |
| **8.1** | File convertiti, alcuni flussi in streaming | HDR10 |
| **8.4** | Video dell'iPhone | HLG |
| **10** | Flussi in AV1 | Dipende dalla versione |

✅ Fonte: [Dolby, profili e livelli](https://ott.dolby.com/OnDelKits/Dolby_Vision_Online_Delivery_Kit/v1/Documentation/Specs/Visio_Profiles/help_files/topics/c_dovi_profiles_public.html). Sul profilo 5: [Emby](https://emby.media/learn/articles/video/hdr/formats/dolby-vision/profiles-and-compatibility/Dolby-Vision-Profile-5.html).

<details markdown="1">
<summary>Per esperti: MEL, FEL, 12 bit e trim</summary>

- **Il profilo 7 ha due tipi di strato di miglioramento.** ✅ Nel **MEL** (minimo) lo strato non contiene immagini, solo gli appunti. Nel **FEL** (completo) contiene una correzione che si somma all'immagine di base ([Emby](https://emby.media/learn/articles/video/hdr/formats/dolby-vision/metadata-and-layers/Dolby-Vision-MEL-FEL.html)). Molti lettori multimediali scartano il FEL, e allora vedi l'immagine di base con gli appunti del Dolby Vision. 💬 Spesso si perde poco, perché l'immagine di base e quella finale si somigliano.
- **"12 bit."** ⚠️ Tutti i profili per la casa contengono immagini a 10 bit ([Dolby](https://ott.dolby.com/OnDelKits/Dolby_Vision_Online_Delivery_Kit/v1/Documentation/Specs/Visio_Profiles/help_files/topics/c_dovi_profiles_public.html)). Solo i due strati di un disco FEL, insieme, possono ricostruirne 12 (il metodo è descritto in [ETSI GS CCM 001](https://www.etsi.org/deliver/etsi_gs/CCM/001_099/001/01.01.01_60/gs_CCM001v010101p.pdf)). Lo streaming è a 10 bit.
- **Il profilo 5** non usa i soliti segnali di luminosità e colore. Contiene IPT-PQ-C2 (SMPTE ST 2128), che separa meglio la luminosità dal colore. Per questo un lettore che lo ignora mostra colori sbagliati: i grigi neutri si salvano, i colori no.
- **I livelli degli appunti:** il livello 1 contiene minimo, media e massimo di ogni inquadratura; il livello 2 i trim per un certo schermo; il livello 6 le stesse etichette statiche dell'HDR10. I master più recenti (*content mapping* 4) usano il livello 8 per i trim.
- **Il lavoro può farlo la TV o il lettore.** La TV può ricevere il segnale originale (*TV-led*) oppure un'immagine già adattata dal lettore (*player-led*). Il risultato dovrebbe essere simile. 💬

</details>

## HLG

**In breve:** fatto per la TV in diretta. Niente da regolare, niente da leggere.

**Storia.** ✅ Lo inventarono la BBC e la televisione giapponese NHK. I programmi in diretta non possono contenere appunti scritti dopo, e lo stesso segnale doveva funzionare anche sulle TV normali ([BBC R&D](https://www.bbc.co.uk/rd/projects/high-dynamic-range)). Diventò lo standard giapponese ARIB STD-B67 nel luglio 2015 e parte della [ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100) nel 2016.

**Come funziona.** La metà bassa del segnale segue una curva vicina a quella del video normale; la metà alta è logaritmica e contiene le alte luci. È relativo: 100 % è il massimo che la tua TV può fare, e la TV adatta l'immagine al proprio picco cambiando il gamma.

| Punti forti | Punti deboli |
|---|---|
| Un solo segnale per TV HDR e SDR | Meno preciso della PQ per i film fatti in una stanza buia |
| Nessun metadato che si possa perdere | La versione SDR è un compromesso |
| Si adatta alla TV e, se il produttore vuole, alla stanza | Quasi nessun film |

<details markdown="1">
<summary>Per esperti: il gamma di sistema e i limiti sulle TV SDR</summary>

- ✅ Il gamma di riferimento è 1,2 per uno schermo da 1.000 nit e cambia con il picco: 1,2 + 0,42 × log10(picco / 1.000) ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100)). Su una TV da 800 nit fa 1,16. NHK e BBC avevano trovato 1,29 e 1,18 in prove separate, con picchi diversi ([ITU-R BT.2390](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2390-9-2021-PDF-E.pdf)).
- ⚠️ "L'HLG funziona su tutte le TV SDR" è troppo generico. La BT.2390 lo promette solo per gli schermi SDR che capiscono i colori BT.2020, e avverte che le tinte possono cambiare. Su una TV HD più vecchia i colori sembrano sbiaditi.
- Nell'HLG un foglio di carta bianca sta al 75 % del segnale ([ITU-R BT.2408](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2408-7-2023-PDF-E.pdf)). Su uno schermo da 1.000 nit sono 203 nit, come nella PQ.

</details>

## Qual è il migliore

| Se… | Scelta migliore | Perché |
|---|---|---|
| guardi film su una TV LG, Sony, TCL, Hisense, Philips o Panasonic | Dolby Vision | Più titoli, controllati dal colorist |
| hai una TV Samsung | HDR10+, altrimenti HDR10 | Samsung non ha il Dolby Vision |
| hai una TV molto luminosa | Uno qualsiasi | C'è poco o niente da comprimere |
| hai una TV di fascia media, da 300 a 600 nit | Un formato dinamico | C'è più da comprimere, quindi gli appunti contano di più |
| guardi sport o TV in diretta | HLG | È quello che trasmettono le emittenti |

💬 L'ordine di importanza resta lo stesso: prima il master del film, poi la TV, poi la modalità immagine e solo alla fine il formato.

## Errori comuni

- ❌ "L'HDR10 ha 10 nit / l'HDR10+ arriva a 4.000 e l'HDR10 solo a 1.000." Il 10 indica i bit. Tutti e tre i formati PQ possono descrivere fino a 10.000 nit.
- ⚠️ "Il Dolby Vision mostra più colori." Usano tutti lo stesso contenitore di colori, e i film sono fatti in P3. Le differenze vengono dal master e dalla TV.
- ❌ "Per l'HDR10+ o il Dolby Vision serve l'HDMI 2.1." Tutti e due sono arrivati su TV e dischi con l'HDMI 2.0.
- ⚠️ "Se compare il logo, funziona." Il logo prova che la TV ha riconosciuto l'etichetta. Le [scritte nascoste](16-test-files.md#le-scritte-che-danno-la-risposta) nei nostri file di prova compaiono solo se il formato viene decodificato davvero.
