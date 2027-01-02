# 0 · Impostazioni in dieci passi

> Tieni aperta questa pagina mentre guardi i video della cartella `0-start-here`, dal primo all'ultimo. Ogni video ha il suo numero in alto a sinistra: cerca lo stesso numero qui, oppure inquadra il codice QR sullo schermo. Le etichette sono spiegate nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. Scegli la **modalità immagine che usi per i film**, e abbassa le luci.
2. Apri i file **in ordine**: ogni passo si appoggia ai precedenti. Calcola circa mezz'ora.
3. Leggi lo schermo, che è in inglese: *LOOK* dice dove guardare, *GOOD* che cosa dovresti vedere, *IF NOT* che cosa cambiare per primo.
4. Cambia **una cosa alla volta**, poi riguarda. Per le impostazioni della TV usa il telecomando della TV: il menu si apre sopra il video.
5. Con un box per lo streaming, fai tutti e dieci i passi attraverso il box: così provi insieme box, cavo e TV. [TV o box](../../settings/tv-or-box.md) dice dove si trova ogni impostazione.

| Passo | Prova | La domanda |
|---|---|---|
| 1 | [0.1](#t0-1) | Un video normale resta normale? |
| 2 | [0.2](#t0-2) | L'HDR viene mostrato come HDR? |
| 3 | [0.3](#t0-3) | Ogni pixel arriva sullo schermo? |
| 4 | [0.4](#t0-4) | Il nero è nero, e le ombre si vedono ancora? |
| 5 | [0.5](#t0-5) | Perdi dettaglio nel bianco? |
| 6 | [0.6a](#t0-6a) · [0.6b](#t0-6b) | Film e serie si muovono in modo regolare? |
| 7 | [0.7](#t0-7) | La TV cancella la grana della pellicola? |
| 8 | [0.8](#t0-8) | La TV cambia l'immagine da sola? |
| 9 | [0.9](#t0-9) | Il local dimming è al livello giusto? |
| 10 | [0.10a](#t0-10a) · [0.10b](#t0-10b) | Il surround arriva, e con tutta la sua dinamica? |

<a id="t0-1"></a>

## 0.1 · Video normale (SDR)

**File:** [01-sdr-no-badge](../../../assets/test-pack/0-start-here/01-sdr-no-badge.mp4) · 1 minuto e 30 secondi · riguarda il box

![Riquadri colorati, una scala di grigi e la parola SDR](../../../assets/test-stills/0-1.webp)

**La domanda.** Quasi tutti i film, le serie e i canali sono video normali, detti [SDR](../00-glossary.md). Il box li manda così come sono?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Nessun logo** quando parte questo video, ma **uno quando parte 0.2** | Giusto. La TV usa le impostazioni per i video normali |
| **Un logo HDR o Dolby Vision** qui | Il box trasforma tutto in HDR. **Sul box:** attiva *Adatta ai contenuti* per l'intervallo dinamico, oppure scegli SDR come uscita normale |
| **Nessun logo**, né qui né in 0.2 | La TV mostra il logo solo quando il segnale cambia. Un box che manda sempre HDR l'ha fatto comparire quando l'hai acceso: stesso rimedio di sopra. Se 0.2 dice *NOT HDR*, risolvi prima quello |
| Un logo solo con il lettore interno della TV | La TV imita l'HDR. **Sulla TV:** spegni *da SDR a HDR*, *effetto HDR* o un nome simile |

**Un secondo indizio:** il menu dell'immagine della TV. Per l'HDR propone modalità immagine diverse da quelle dei video normali. Sulle TV LG del 2020, per esempio, le due modalità *Esperto* esistono solo per i video normali.

**Perché conta.** Quando un box converte l'SDR in HDR, decide a occhio quanto debba essere luminosa ogni cosa. Il bianco può sembrare spento o troppo forte, e la TV usa il gruppo sbagliato di impostazioni: quello che regoli per i film non vale più. I dettagli: [Adattamento di frequenza e intervallo dinamico](../../settings/settings-explained.md#adattamento-di-frequenza-e-intervallo-dinamico).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

H.264, 8 bit, 1080p, BT.709, con le etichette di un video normale e nessun dato HDR. Niente nel file può far passare una TV all'HDR: se compare un logo, l'ha aggiunto il box o la TV. I riquadri e i grigi non servono alla risposta: mostrano solo che il video sta andando.

</details>

<a id="t0-2"></a>

## 0.2 · HDR, acceso o spento

**File:** [02-hdr-on](../../../assets/test-pack/0-start-here/02-hdr-on.mp4) · 1 minuto e 30 secondi · riguarda box, cavo e TV

![Sopra, l'HDR funziona: leggi HDR ON in lettere scure su un riquadro grigio. Sotto, non funziona: leggi NOT HDR in lettere chiare](../../../assets/test-stills/0-2.webp)

**La domanda.** Questo file è in HDR10, la forma base dell'HDR. La tua TV lo mostra come HDR o lo scambia per un video normale?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **HDR ON**, e la TV ha mostrato il logo HDR | Giusto. L'HDR10 funziona |
| **NOT HDR**, e tutto sembra grigio e pallido | La TV riceve il film in HDR, ma lo legge con le regole dei video normali. **Sulla TV:** attiva il [formato HDMI avanzato](../../settings/settings-explained.md#formato-hdmi-avanzato) per quella porta (*HDMI Ultra HD Deep Colour* su LG), poi riavvia il box. **Sul box:** permetti l'HDR. **Nel lettore:** prova Just Player o Kodi |
| **HDR ON**, ma **nessun logo** | Forse ti è sfuggito, o la TV era già in HDR: vedi [0.1](#t0-1). Altrimenti il box o il lettore ha trasformato l'HDR in un video normale. I colori sono giusti, ma le alte luci non sono più forti che in un altro film. **Sulla TV:** attiva il [formato HDMI avanzato](../../settings/settings-explained.md#formato-hdmi-avanzato), altrimenti il box può non proporre affatto l'HDR. **Sul box:** permetti i formati HDR. **Nel lettore:** provane un altro |
| **Tutte e due le scritte**, o non si capisce | Stesso caso: qualcosa converte il segnale lungo la strada. Per esserne sicuro guarda il logo |
| Una traccia debole dell'altra scritta | Normale. Conta solo la scritta che leggi facilmente |

**HDR o HDR10?** Qui sono la stessa cosa. *HDR* è il nome della famiglia, e l'HDR10 è il suo formato base: quando una TV scrive solo *HDR*, è quasi sempre HDR10. Per questo nessuna prova può distinguerli. Il numero 10 indica i 10 bit del segnale, che sono un'altra domanda: [2.2](2-hdr.md#t2-2). Tutti i nomi: [HDR o HDR10](2-hdr.md#hdr-o-hdr10).

**Perché conta.** Un film in HDR usa una [curva](../04-hdr.md#le-curve) diversa fra segnale e luce. Letto con la curva vecchia, appare slavato e scuro: è uno dei difetti più comuni con un box nuovo.

**Per migliorare,** prova prima la TV da sola: apri il file da una chiavetta USB. Se lì dice *HDR ON* e attraverso il box *NOT HDR*, il difetto è nel box, nel cavo o nella porta HDMI. Il percorso, passo per passo: [Film in SDR, HD o stereo](../../settings/players.md#film-in-sdr-hd-o-stereo-le-cause).

<details markdown="1">
<summary>Per esperti: come funzionano le due scritte</summary>

- Il riquadro grigio è una scacchiera di nero e 100 nit, in quadretti da 2 pixel. Dal divano l'occhio vede la luce media: 50 nit.
- **NOT HDR** è scritta in un grigio uniforme da 50 nit. Se la TV usa la curva PQ dell'HDR, lettere e scacchiera danno la stessa luce, e la scritta sparisce. Con la curva dei video normali (gamma 2.4) le lettere sono più luminose della scacchiera del 42 %, e le leggi.
- **HDR ON** fa il contrario. Il suo grigio è uguale alla scacchiera con la curva dei video normali (entro il 3 % da gamma 2.2 a 2.4), e con la PQ ha solo metà della sua luce.
- Un lettore che converte l'HDR in SDR conserva i valori PQ dei toni scuri e medi, quindi *HDR ON* resta. Secondo i nostri calcoli, due conversioni comuni la rendono dal 35 al 40 % più scura del riquadro, con *NOT HDR* dal 13 al 19 % più chiara: per questo possono vedersi tutte e due.
- Il video è HEVC a 10 bit, salvato senza perdita: la compressione sfocherebbe la scacchiera.
- Da vicino vedi i singoli quadretti, e l'occhio non ne fa più la media. Per questo lo schermo dice *from your sofa*, dal divano.

</details>

<a id="t0-3"></a>

## 0.3 · Ogni pixel del 4K

**File:** [03-pixel-exact-2160p](../../../assets/test-pack/0-start-here/03-pixel-exact-2160p.mp4) · 2 minuti · riguarda box e TV

![Sopra, l'immagine è esatta: leggi 4K OK. Sotto, è stata ridimensionata: leggi NOT 4K](../../../assets/test-stills/0-3.webp)

**La domanda.** Un'immagine in 4K ha 3.840 × 2.160 pixel, come la tua TV. Ognuno arriva al suo posto, o qualcosa ridisegna l'immagine lungo la strada?

| Che cosa vedi, dal divano | Che cosa vuol dire, e che cosa fare |
|---|---|
| **4K OK** | Giusto. Niente viene ridimensionato, tagliato o reso più nitido |
| **NOT 4K** | Qualcosa ridisegna l'immagine. **Sul box:** risoluzione a 2160p (4K). **Sulla TV:** formato su *Adatta allo schermo* (LG, *Just Scan*), *16:9 standard* (Samsung) o *Originale* ([overscan](../../settings/settings-explained.md#overscan-e-formato)), poi abbassa la [Nitidezza](../../settings/settings-explained.md#nitidezza) |
| **Onde o strisce** nel riquadro grigio | L'immagine è un po' ingrandita, per nascondere i bordi: di nuovo *Adatta allo schermo* |
| Una traccia debole dell'altra scritta | Normale. Giudica dal divano, non da vicino |
| Una TV Full HD | Dirà sempre *NOT 4K*. Salta il passo |

**Perché conta.** Ogni volta che viene ridisegnata, l'immagine si ammorbidisce un po', e la *Nitidezza* aggiunge contorni che nessuno ha filmato. Su un film è una perdita piccola, su menu e sottotitoli si vede bene. Se il 4K si noti davvero dipende dalla [distanza](../10-room-and-distance.md#distanza-e-4k).

**Per migliorare,** cambia una cosa e riguarda: prima la risoluzione del box, poi il formato, poi la *Nitidezza*. Se non serve, apri il file con il lettore interno della TV. Alcuni box disegnano le app in 1080p e solo il film in 4K: conta questo video, non i menu.

<details markdown="1">
<summary>Per esperti: come funzionano le due scritte</summary>

- Il riquadro è una scacchiera di pixel singoli, al 20 % e al 75 % del segnale. L'occhio fa la media della loro *luce*.
- **NOT 4K** è scritta nell'unico grigio che dà la stessa luce media (con gamma 2.3, fra i soliti 2.2 e 2.4): su un'immagine esatta sparisce.
- Il ridimensionamento fa la media del *segnale* invece che della luce. La scacchiera diventa un grigio uniforme al 47,5 %, più scuro di un terzo. Ora *NOT 4K* è più chiara del riquadro di circa il 50 %, e *4K OK*, scritta proprio in quel grigio al 47,5 %, sparisce.
- H.264, 8 bit, quasi senza perdita. Prova solo la luminanza: il colore ha metà risoluzione in tutti i film ([perché](../01-image-pipeline.md#sottocampionamento-del-colore-444-422-420)).

</details>

<a id="t0-4"></a>

## 0.4 · Livello del nero

**File:** [04-black-words](../../../assets/test-pack/0-start-here/04-black-words.mp4) · 3 minuti · riguarda box e TV

![Sopra, un livello del nero giusto: 2 e 4 per cento si leggono appena. Sotto, è troppo alto: il nero è grigio e compare BLACK TOO HIGH. Disegnato più chiaro che su una TV](../../../assets/test-stills/0-4.webp)

*Disegnato più chiaro che su una TV, perché qui le scritte si vedano.*

**La domanda.** Il nero è scuro quanto la tua TV permette, e le prime ombre si vedono ancora?

| Che cosa vedi, al buio | Che cosa vuol dire, e che cosa fare |
|---|---|
| **4 %**, magari anche **2 %**, e sotto niente | Giusto |
| **Manca il 4 %** | Neri chiusi: le scene scure perdono dettaglio. **Sulla TV:** alza il livello del nero finché compare *4 %* |
| **BLACK TOO HIGH** (nero troppo alto) | Il nero è grigio, e tutta l'immagine perde profondità. **Sulla TV:** abbassa il livello del nero finché la scritta si spegne |
| **Mancano tutte**, o l'immagine è slavata | Box e TV non usano lo stesso intervallo di livelli (*range*). **Sulla TV:** prima metti il [livello del nero HDMI](../../settings/settings-explained.md#livello-del-nero-hdmi-range) su *Auto*. **Sul box:** formato colore su automatico |

**Quale comando.** Il livello del nero ha nomi diversi: *Luminosità* sulle TV più vecchie e su Hisense, *Livello del nero* o *Intensità del nero* sulle LG, Sony, Panasonic, Philips e TCL recenti, *Dettagli ombre* su Samsung. Non è mai la luce del pannello ([nomi per marca](../../settings/names-by-brand.md)). Sulle LG del 2020 la voce *Livello nero* è quella dell'HDMI, e il livello del nero è *Luminosità*.

**Perché conta.** I film passano molto tempo in questi primi gradini. Se il livello è troppo basso, i volti al buio spariscono. Se è troppo alto, il nero diventa grigio e l'immagine piatta. Come funziona: [Luminosità](../../settings/settings-explained.md#luminosità-livello-del-nero).

- **BLACK TOO HIGH non compare mai, qualunque cosa fai?** Alcuni box tagliano il segnale sotto il nero. Abbassa il livello del nero finché *2 %* sparisce, poi torna indietro di uno scatto.
- **Su una TV LCD** al buio il nero sembra sempre un po' grigio. Dipende dal pannello, non da un'impostazione ([perché](../09-tv-panels.md#nero-contrasto-e-aloni)).
- **Vuoi essere più preciso?** [1.1](1-basics.md#t1-1) ha una barra per ogni punto percentuale.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Nel video il nero è il codice 16 e il bianco il 235. Le scritte *2 %* e *4 %* hanno i codici 20 e 25. *BLACK TOO HIGH* ha il codice 5, cioè *sotto* il nero: una TV ben regolata la mostra scura esattamente come ciò che la circonda. L'idea è quella del segnale PLUGE degli studi ([ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf)). H.264, 8 bit, quasi senza perdita.

</details>

<a id="t0-5"></a>

## 0.5 · Livello del bianco

**File:** [05-white-words](../../../assets/test-pack/0-start-here/05-white-words.mp4) · 3 minuti · riguarda box e TV

![Sopra, nel bianco si leggono tutte e tre le scritte, 92, 95 e 98 per cento. Sotto, resta solo 92 per cento. Disegnato con più contrasto che su una TV](../../../assets/test-stills/0-5.webp)

*Disegnato con più contrasto che su una TV: lì le scritte sono più deboli.*

**La domanda.** Vedi ancora differenze nelle parti più chiare, come nuvole, neve e una camicia bianca?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **92 %, 95 % e 98 %** | Giusto. *98 %* è sempre debole |
| **Manca il 98 %** | La TV taglia l'ultimo gradino prima del bianco. **Sulla TV:** abbassa un po' il [Contrasto](../../settings/settings-explained.md#contrasto) finché torna |
| **Ne mancano due o tre** | L'intervallo di livelli del segnale (*range*) è sbagliato: prima il [livello del nero HDMI](../../settings/settings-explained.md#livello-del-nero-hdmi-range) su *Auto*, **sulla TV**. Poi il *Contrasto* |
| Tornano solo con un *Contrasto* bassissimo | È attivo un miglioramento dell'immagine: spegni il *Contrasto dinamico* ([0.8](#t0-8)) e riprova |

**Perché conta.** Il dettaglio che si scioglie nel bianco è perso: nessun'altra impostazione lo riporta. Ma non scendere più del necessario, perché il *Contrasto* decide anche quanto è luminosa l'immagine.

**Per migliorare,** abbassa il *Contrasto* a piccoli passi e fermati appena la scritta compare. Poi riguarda [0.4](#t0-4): su alcune TV i due comandi si influenzano.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Il bianco è il codice 235. Le scritte hanno i codici 217, 224 e 231, cioè il 92, il 95 e il 98 % del segnale. H.264, 8 bit, quasi senza perdita. I codici sopra il 235 qui non vengono provati: i film li usano di rado, e una TV che li taglia perde poco. 💬

</details>

<a id="t0-6a"></a>

## 0.6a · Movimento dei film, 24 fotogrammi al secondo

**File:** [06a-pan-24](../../../assets/test-pack/0-start-here/06a-pan-24.mp4) · 3 minuti · riguarda box, lettore e TV

![Una strada al tramonto con dei lampioni, che scorre lenta verso sinistra](../../../assets/test-stills/0-6a.webp)

**La domanda.** I film hanno 24 fotogrammi al secondo. Ognuno resta sullo schermo per lo stesso tempo?

| Che cosa vedi, seguendo un lampione | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Piccoli passi, tutti uguali** | Giusto. I passi fanno parte del cinema: 24 fotogrammi al secondo sono pochi |
| **Passi diversi**, come se l'immagine zoppicasse | Il box manda 60 Hz e ripete i fotogrammi 3 e 2 volte, a turno. **Sul box:** *Adatta alla frequenza fotogrammi dei contenuti* su *Sempre*. **Nel lettore:** *Corrispondenza automatica della frequenza dei fotogrammi* (Just Player), *Verifica frequenza di aggiornamento schermo* (VLC), *Regola la frequenza di aggiornamento dello schermo* (Kodi). **Sulla TV:** *Real Cinema* (*Cinema reale* sulle LG del 2020) o *Modalità Film* attiva |
| **Fluido come una diretta TV** | La TV inventa fotogrammi intermedi. **Sulla TV:** spegni il [motion smoothing](../../settings/settings-explained.md#motion-smoothing) |
| **Due piccoli scatti al secondo** | Il box manda 50 Hz. Anche qui attiva l'adattamento della frequenza, **sul box** e **nel lettore** |
| **Un salto improvviso** ogni tanto | Si perdono fotogrammi: copia il file nella memoria del box |

**Non sai quale hai?** Apri [4.8](4-motion.md#t4-8): mostra cinque difetti uno dopo l'altro, ognuno con il suo rimedio.

**Perché conta.** I passi diversi sono il motivo più comune per cui un film *va a scatti* su una TV costosa. Tutti i modi di far stare 24 fotogrammi in una TV: [Come una TV mostra i 24 fps](../02-frame-rate-and-motion.md#come-una-tv-mostra-i-24-fps).

**Zoppica ancora, ma la schermata informativa della TV dice 24 Hz?** Alcuni pannelli vanno sempre a 50 o a 60. Passi diversi, o due scatti al secondo, possono allora restare: non c'è altro da regolare. In quel caso un po' di motion smoothing, al livello più basso, può essere il male minore. 💬

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Una strada disegnata dal nostro script si sposta di 288 pixel al secondo su un'immagine larga 1.920: 12 pixel per ogni fotogramma. Attraversa lo schermo in 6,7 secondi, circa il limite che le troupe rispettano per evitare l'effetto stroboscopico. Ogni fotogramma è sfocato come in una cinepresa con [otturatore a 180°](../02-frame-rate-and-motion.md#angolo-dellotturatore-e-scia). Sotto la strada si accende una casella per ogni fotogramma: riprese al rallentatore con un telefono, mostrano quanto resta ognuno. H.264, 1080p, 24,000 fotogrammi al secondo. Misurato nel file finito: ogni passo è di 12 pixel.

</details>

<a id="t0-6b"></a>

## 0.6b · Serie europee, 25 fotogrammi al secondo

**File:** [06b-pan-25](../../../assets/test-pack/0-start-here/06b-pan-25.mp4) · 2 minuti · riguarda box, lettore e TV

![La stessa strada al tramonto, con sotto 25 caselle invece di 24](../../../assets/test-stills/0-6b.webp)

**La domanda.** I canali europei e molte serie europee hanno 25 fotogrammi al secondo e vogliono 50 Hz. Il box cambia anche per loro?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Piccoli passi, tutti uguali** | Giusto |
| **Zoppica solo qui**, mentre 0.6a era regolare | Il box passa a 24 Hz ma non a 50. **Sul box:** *Adatta alla frequenza fotogrammi dei contenuti* su *Sempre*, e lo stesso nel lettore. Se non basta, imposta 50 Hz a mano prima di una serie europea |
| **Fluido come una diretta TV** | È attivo il [motion smoothing](../../settings/settings-explained.md#motion-smoothing), **sulla TV** |

**Perché conta.** A 60 Hz, 25 fotogrammi non si dividono in parti uguali: alcuni restano per tre aggiornamenti dello schermo e altri per due, cinque strappi al secondo. Le TV correggono di rado questo difetto. Perché in Europa ci sono i 50 Hz: [Perché la TV va a 50 o 60 Hz](../02-frame-rate-and-motion.md#perché-la-tv-va-a-50-o-60-hz).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

La stessa strada e la stessa velocità di 0.6a, ridisegnate a 25 fotogrammi al secondo: 11,52 pixel per fotogramma. Non è il file a 24 accelerato.

</details>

<a id="t0-7"></a>

## 0.7 · Grana e riduzione del rumore

**File:** [07-noise-reduction-24](../../../assets/test-pack/0-start-here/07-noise-reduction-24.mp4) · 1 minuto · riguarda soprattutto la TV

![Sopra, nella grana si leggono SOFT e STRONG. Sotto, dopo un filtro antirumore, SOFT è sparita](../../../assets/test-stills/0-7.webp)

**La domanda.** La grana della pellicola fa parte dell'immagine. La tua TV la scambia per un difetto e la cancella?

| Che cosa vedi, da vicino | Che cosa vuol dire, e che cosa fare |
|---|---|
| **SOFT** (leggera) **e STRONG** (forte) | Giusto. La grana arriva intatta |
| **SOFT debole o assente** | Un filtro cancella il dettaglio fine. **Sulla TV:** *Riduzione rumore* e *Riduzione rumore MPEG* spente. **Sul box:** funzioni IA per l'immagine spente, se le ha |
| **Mancano tutte e due** | Il filtro è forte, oppure il lettore comprime di nuovo il video: aprilo con un'altra app |
| **Niente del tutto, in pausa** | Normale: un fotogramma solo non mostra quasi differenze. Non mettere in pausa |

**Hai un dubbio?** Accendi e spegni la *Riduzione rumore* mentre guardi. Se *SOFT* cambia, hai scoperto quanto ti costa.

**Perché conta.** Un filtro antirumore fa la media di fotogrammi vicini. Insieme alla grana se ne vanno i pori di un viso, la trama di un cappotto, le foglie. I volti sembrano di cera. Di più: [Rimasterizzazioni, grana e IA](../01-image-pipeline.md#rimasterizzazioni-grana-e-ia).

**Quando lasciarla accesa.** Su una vecchia registrazione TV piena di disturbi, *Basso* può aiutare. 💬 Per i film tienila spenta.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Le lettere hanno lo stesso grigio medio dello sfondo, codice 110. Cambia solo la grana: rumore casuale, nuovo in ogni fotogramma, con una variazione di 5 codici per *SOFT* e di 10 per *STRONG*. Un filtro forte su un computer (*nlmeans* di ffmpeg, s=3, p=5, r=9) riduce *SOFT* a 1,3 e *STRONG* a 6,6; uno leggero (*hqdn3d*) porta *SOFT* a 3,8. H.264, 1080p, 24 fotogrammi al secondo, codificato in modo da conservare la grana.

</details>

<a id="t0-8"></a>

## 0.8 · Modifiche automatiche dell'immagine

**File:** [08-constant-center](../../../assets/test-pack/0-start-here/08-constant-center.mp4) · 1 minuto e 36 secondi · riguarda soprattutto la TV

![Lo stesso riquadro di grigi e colori dentro due scene diverse, un cielo azzurro e una nera](../../../assets/test-stills/0-8.webp)

**La domanda.** Il riquadro al centro non cambia mai. Cambia solo la scena intorno, ogni quattro secondi: nero, cielo, prato, tramonto, notte, neve. La tua TV lascia stare il riquadro?

| Che cosa vedi nel riquadro centrale | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Sempre uguale** | Giusto. La TV mostra quello che riceve |
| **Più chiaro o più scuro** quando cambia la scena | La TV adatta l'immagine alla scena. **Sulla TV** spegni, una alla volta: *AI Picture* (immagine con IA), *Contrasto dinamico*, *Mappatura dinamica dei toni*, *Risparmio energetico*, *Motion Eye Care* |
| **Cambiano i colori** nella scena del cielo o del prato | Riconosce la scena e la colora: spegni *AI Picture*, *Colore dinamico*, *riconoscimento della scena* |
| **Cambia piano**, in molti secondi | Il sensore di luce della stanza, o la protezione di un OLED: [risparmio energetico e sensore di luce](../../settings/settings-explained.md#risparmio-energetico-e-sensore-di-luce) |

**Dopo ogni modifica** aspetta un giro completo di 24 secondi. Così scopri quale funzione era responsabile.

**Perché conta.** Un viso non deve cambiare colore perché dietro c'è più cielo. Queste funzioni cambiano, da un'inquadratura all'altra, l'equilibrio scelto da chi ha curato i colori. Che cosa fa ognuna: [Miglioramenti dell'immagine](../../settings/settings-explained.md#miglioramenti-dellimmagine).

**Cambia ancora con tutto spento?** Probabilmente è la TV che regola da sola la potenza o la retroilluminazione. 💬 Può non esserci altro da impostare. Anche l'occhio ci mette del suo: lo stesso grigio sembra più chiaro sul nero che sul bianco. Per esserne sicuro, fai due fori in un foglio di carta e guarda solo il riquadro.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Nove grigi e cinque colori, con codici identici in tutte e sei le scene. Le scene sono scelte per svegliare il riconoscimento automatico: un cielo azzurro, un prato verde, un tramonto arancione, una notte stellata, la neve, il nero puro. H.264, 1080p.

</details>

<a id="t0-9"></a>

## 0.9 · Local dimming

**File:** [09-local-dimming-hdr](../../../assets/test-pack/0-start-here/09-local-dimming-hdr.mp4) · 3 minuti · riguarda la TV · HDR

![Sopra, la parola STARS fatta di puntini e un quadrato bianco senza alone. Sotto, le stelle sono sparite e il quadrato ha un alone largo](../../../assets/test-stills/0-9.webp)

**La domanda.** Molte TV LCD hanno dietro il pannello delle lampade che si accendono a zone. Seguono l'immagine senza far sparire i puntini luminosi, e senza un grande alone?

| Che cosa vedi, al buio | Che cosa vuol dire, e che cosa fare |
|---|---|
| **STARS** (stelle) **sempre leggibile, poco alone** intorno al quadrato | Giusto |
| **STARS sparisce**, soprattutto quando il quadrato è lontano | Le zone si spengono troppo. **Sulla TV:** abbassa il [Local dimming](../../settings/settings-explained.md#local-dimming) di un livello |
| **Un grande alone** che viaggia con il quadrato | Zone grandi, o un livello troppo forte o troppo debole. Provali tutti e tieni quello con l'alone più piccolo che mostra ancora le stelle |
| **Tutto lo schermo** si schiarisce un po' | Nessuna zona, o pochissime: niente da impostare |
| **Nero grigio dappertutto**, nessun alone, e nel menu nessun *Local dimming* | Un LCD senza zone: le luci dietro hanno un solo livello per tutto lo schermo. Salta il passo |
| **Nessun alone**, e un nero davvero nero | Un OLED, dove ogni pixel fa luce da solo. Salta il passo |

**Perché conta.** Il local dimming è ciò che dà a un LCD un nero profondo accanto a una luce forte. In un film in HDR conta più del formato. 💬 Come funziona: [Aloni](../09-tv-panels.md#aloni).

**Per migliorare,** confronta i livelli mentre il video va: si ripete ogni 20 secondi. Siediti al centro, perché di lato l'alone è più grande. Le TV con poche zone non possono vincere su tutti e due i fronti: per i film con scene notturne scegli il livello che lascia visibili le stelle. 💬

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

HDR10. La parola è fatta di puntini da 4 × 4 pixel, a 3, 6 e 12 nit sul nero. Il quadrato è di 200 × 200 pixel a 1.000 nit. Attraversa lo schermo e torna indietro in 20 secondi, 220 pixel sotto la parola. Il testo e il codice QR sono a soli 8 nit, per accendere le zone il meno possibile.

</details>

<a id="t0-10a"></a>

## 0.10a · Dolby Digital Plus 5.1

**File:** [10a-dolby-digital-plus-5.1](../../../assets/test-pack/0-start-here/10a-dolby-digital-plus-5.1.mp4) · 54 secondi · riguarda box, TV e soundbar

![La pianta di una stanza con un divano e sei diffusori, uno dei quali è giallo](../../../assets/test-stills/0-10a.webp)

**La domanda.** È il formato di Netflix e di quasi tutti i servizi. Arriva alla tua soundbar o al sintoamplificatore, con ogni diffusore al suo posto?

| Che cosa senti, e che cosa mostra il display | Che cosa vuol dire, e che cosa fare |
|---|---|
| Il rumore segue il **diffusore giallo**, e il display dice ***Dolby Digital Plus*** o ***DD+*** | Giusto |
| Suonano tutti i diffusori, e il display dice **PCM** | La decodifica la fa il box o la TV. Per il 5.1 va bene, ma l'Atmos si perde. **Sul box:** audio surround su *Automatico* o passthrough |
| **Solo sinistra e destra** | L'audio è stato ridotto a stereo. **Sulla TV:** *Uscita audio digitale* su *Pass through* o *Auto*, [eARC o ARC](../06-audio.md#hdmi-arc-earc-o-cavo-ottico) attivo, soundbar nella porta HDMI con la scritta ARC |
| **Suona il diffusore sbagliato** | Due cavi sono scambiati, o la disposizione è sbagliata nel menu del sintoamplificatore |
| **Niente subwoofer** | Controlla il suo livello e il suo cavo, poi prova [6.10](6-sound.md#t6-10) |
| **Silenzio** | Il formato non passa: come rimedio temporaneo metti l'uscita audio su *PCM*, **sulla TV o sul box**. Con il semplice ARC o con un cavo ottico così ottieni solo lo stereo |
| Hai solo gli altoparlanti della TV | Tutto esce da due: è normale |

**Perché conta.** Se questo file funziona, funziona l'audio di quasi tutti i servizi di streaming. Che cosa sa fare il formato: [Dolby Digital Plus](../15-audio-formats.md#dolby-digital-plus-e-ac-3). Gli altri formati: [cartella 6](6-sound.md).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Rumore rosa da 500 a 2.000 Hz a −20 dBFS, per 2,5 secondi in un canale alla volta; da 35 a 80 Hz per il canale del subwoofer. 48 kHz, 768 kbps, codificato con ffmpeg. Il giro va da sinistra al centro, a destra, ai surround e al subwoofer, e si ripete tre volte, perché l'inizio può perdersi mentre la soundbar cambia formato.

</details>

<a id="t0-10b"></a>

## 0.10b · Suoni piano e forte

**File:** [10b-quiet-and-loud](../../../assets/test-pack/0-start-here/10b-quiet-and-loud.mp4) · 1 minuto e 30 secondi · riguarda TV e soundbar

![Otto barre, ognuna più alta della precedente](../../../assets/test-stills/0-10b.webp)

**La domanda.** Un film va dal sussurro all'esplosione. Il tuo impianto conserva la distanza fra i due, o appiattisce tutto?

| Che cosa senti | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Ogni gradino è chiaramente più forte** del precedente | Giusto. Arriva tutta la dinamica |
| **6, 7 e 8 sembrano uguali** | Qualcosa frena i suoni forti. **Sulla TV e sulla soundbar** spegni *modalità notte*, *volume automatico*, *livellamento del volume*, *audio IA* |
| **1, 2 e 3 non si sentono** | Il volume è basso, o la stanza è rumorosa. Regola di nuovo il volume durante i primi dieci secondi |
| **Gli ultimi distorcono** | Troppo forte per i tuoi diffusori: abbassa il volume |

**Perché conta.** La distanza fra piano e forte fa parte del film. Ma non è sacra: di notte, o se non senti le voci, la *modalità notte* è un buon rimedio. Accendila per scelta, non per caso. Vedi [Sbalzi di volume](../06-audio.md#sbalzi-di-volume-e-loudness).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Lo stesso rumore, da 500 a 2.000 Hz, in otto gradini da 6 dB, da −60 a −18 dBFS, a sinistra e a destra insieme. AAC stereo, 256 kbps. Due volte di seguito, dopo dieci secondi al livello del secondo gradino per regolare il volume.

</details>

## Impostazioni per l'HDR

La TV tiene impostazioni separate per l'HDR. Quello che hai spento nei passi 6, 7 e 8 lì può essere ancora acceso.

1. Apri [0.9](#t0-9) o [2.1](2-hdr.md#t2-1), che sono in HDR, e apri il menu dell'immagine mentre il video va.
2. Scegli di nuovo la modalità per i film, poi spegni anche lì motion smoothing, riduzione del rumore e miglioramenti dell'immagine.
3. Lascia il livello del nero e il contrasto come sono: le prove 0.4 e 0.5 valgono solo per i video normali.

**Avanti:** le [prove più precise](1-basics.md) della cartella 1, o le prove dei formati della [cartella 2](2-hdr.md).
