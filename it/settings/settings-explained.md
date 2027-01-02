# Impostazioni TV

> Che cosa fa ogni impostazione della TV, che cosa scegliere e che cosa succede se la lasci com'è. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#etichette-di-affidabilità).

## Che cosa fare

Segui l'elenco dall'alto in basso. "Stanza buia" vuol dire di sera, con le luci spente o quasi. "Stanza luminosa" vuol dire di giorno o con le lampade accese.

| Impostazione | Stanza buia | Stanza luminosa | Dove |
|---|---|---|---|
| [Modalità immagine](#modalità-immagine) | Filmmaker Mode, oppure Cinema / Film | La stessa, o la modalità cinema più luminosa se la TV ne ha due | <span class="on-tv">TV</span> |
| [Motion smoothing](#motion-smoothing) | Disattiva | Disattiva | <span class="on-tv">TV</span> |
| [Overscan e formato](#overscan-e-formato) | L'opzione che non taglia nulla | La stessa | <span class="on-tv">TV</span> |
| [Risparmio energetico e sensore di luce](#risparmio-energetico-e-sensore-di-luce) | Disattiva | Disattiva | <span class="on-tv">TV</span> |
| [Luminosità del pannello](#luminosità-del-pannello) | Bassa: il bianco non deve abbagliarti | Più alta, finché l'immagine si vede bene | <span class="on-tv">TV</span> |
| [Livello del nero](#luminosità-livello-del-nero) | Valore di fabbrica, controllato con un'immagine di prova | Lo stesso | <span class="on-tv">TV</span> |
| [Livello del nero HDMI](#livello-del-nero-hdmi-range) | Auto | Auto | <span class="on-tv">TV</span> <span class="on-box">Box</span> |
| [Contrasto](#contrasto) | Valore di fabbrica della modalità cinema | Lo stesso | <span class="on-tv">TV</span> |
| [Nitidezza](#nitidezza) | 0 su quasi tutte le marche, 50 su quasi tutte le TV Sony | Lo stesso valore | <span class="on-tv">TV</span> |
| [Temperatura colore](#temperatura-colore) | L'opzione neutra più calda, per esempio *Caldo 2* | La stessa | <span class="on-tv">TV</span> |
| [Gamma](#gamma) | BT.1886 o 2.4 | 2.2 | <span class="on-tv">TV</span> |
| [Local dimming](#local-dimming) (alcune TV LCD) | Alto, un livello in meno se gli aloni ti disturbano | Alto | <span class="on-tv">TV</span> |
| [Miglioramenti dell'immagine](#miglioramenti-dellimmagine) | Disattiva | Disattiva | <span class="on-tv">TV</span> <span class="on-box">Box</span> |
| [Formato HDMI avanzato](#formato-hdmi-avanzato) | Attivo per la porta del lettore | Lo stesso | <span class="on-tv">TV</span> |
| [Adattamento di frequenza e intervallo dinamico](#adattamento-di-frequenza-e-intervallo-dinamico) | Attiva | Attiva | <span class="on-box">Box</span> |
| [Tone mapping HDR](#tone-mapping-hdr) | Disattiva o *Static* | *Attiva* o *Active*, se il film sembra troppo scuro | <span class="on-tv">TV</span> |

**Tre cose da sapere prima di iniziare:**

1. **La TV non ha una sola serie di valori: ne ha diverse.** Il video normale (SDR) e quello ad alta dinamica (HDR10, HDR10+, Dolby Vision) sono memorizzati a parte, e lo stesso vale per ogni modalità immagine. Cambia un'impostazione mentre guardi il tipo di film a cui serve.
2. **I nomi cambiano con la marca.** Qui trovi solo qualche esempio. Cerca i tuoi in [Nomi dei menu per marca](names-by-brand.md) o nella [pagina della tua TV](../tvs/README.md).
3. **Usi un box?** Quello che ha il segno TV si regola sulla TV. Avvia prima un film sul box, poi apri il menu della TV: molte TV conservano valori separati per ogni porta HDMI. In [TV o box](tv-or-box.md) trovi i passaggi.

---

## Modalità immagine

**Che cosa scegliere:** *Filmmaker Mode*. Se la tua TV non ce l'ha: *Cinema*, *Film* (*Movie*) o *Professional* (*Professionale*). La stessa modalità va bene in una stanza buia e in una luminosa; se la TV offre una seconda modalità cinema più luminosa, usa quella di giorno.

**Che cosa fa.** Una modalità immagine è un pacchetto pronto con tutte le impostazioni di questa pagina. *Vivid* (vivace) e *Standard* servono a farsi notare in negozio. Le modalità cinema servono a mostrare il film come l'ha approvato chi l'ha fatto.

**Se la lasci com'è.** Di solito la TV si accende in una modalità da negozio: bianco che tende al blu, colori troppo forti, contorni artificiali, film che si muovono come una diretta. Questa sola scelta risolve quasi tutto.

All'inizio la modalità cinema sembra spenta e giallina. Guardala per dieci minuti prima di giudicare: gli occhi [si abituano](../wiki/03-color.md#perché-locchio-non-sa-giudicare-il-bianco). Se è davvero troppo scura, alza la [luminosità del pannello](#luminosità-del-pannello) invece di tornare a *Vivid*.

Per sport, notizie e giochi usa un'altra modalità. Così le impostazioni per i film restano intatte.

<details markdown="1">
<summary>Per esperti: che cosa richiede la Filmmaker Mode, e le modalità simili</summary>

- ✅ Filmmaker Mode è un marchio della UHD Alliance, presentato nel 2019. Disattiva l'interpolazione del movimento, l'aumento della nitidezza, la riduzione del rumore e altri "miglioramenti" ([FAQ](https://filmmakermode.com/faq/)). Chiede anche un bianco D65, la frequenza dei fotogrammi e il formato originali, e niente overscan a meno che non lo richieda il contenuto ([What Hi-Fi](https://www.whathifi.com/advice/what-is-filmmaker-mode-is-it-any-good-and-should-you-turn-it-on), [TechCrunch, 2019](https://techcrunch.com/2019/08/29/filmmaker-mode-will-automatically-turn-off-all-the-dumb-motion-smoothing-and-noise-reduction-on-new-tvs)). Vale per SDR e HDR.
- **Non è una calibrazione.** Le elaborazioni sono spente, ma ogni pannello esce comunque dalla fabbrica con piccoli errori ([perché](../wiki/03-color.md#differenze-fra-tv-identiche)).
- ✅ **"La Filmmaker Mode è scura."** La UHD Alliance è d'accordo: la modalità funziona in ambienti di circa 5 nit, e in stanze più luminose si perdono dettagli nelle ombre ([documento tecnico, ottobre 2025](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf)). La sua risposta è una [correzione per la luce della stanza](#risparmio-energetico-e-sensore-di-luce), non un'altra modalità.
- **Le modalità dei servizi di streaming.** Alcune TV, come le Sony recenti, passano da sole a *Netflix Adaptive Calibrated Mode* o *Prime Video Calibrated Mode*. 🎬 Puntano alla stessa fedeltà, spesso con un sensore di luce ([Digital Trends, 2024](https://youtu.be/c5kzlI6dqyg?t=631)).
- 🎬 Alcune TV, dentro la Filmmaker Mode, cambiano con la luce della stanza anche il *colore* del bianco ([Digital Trends, su una Hisense](https://youtu.be/c5kzlI6dqyg?t=487)). Così si allontanano di proposito dal D65. Se vuoi il riferimento, disattiva questa funzione.
- 💬 In un video un plasma di 20 anni "si vede meglio" delle TV nuove in Filmmaker Mode ([video 16:44](https://youtu.be/Ki1QMLMkt0A?t=1004)). È un'impressione ripresa da una videocamera, senza misure.

</details>

---

## Motion smoothing

**Che cosa scegliere:** Disattiva per film e serie, in una stanza buia e in una luminosa. Per lo sport scegli quello che ti piace.

Esempi di nomi: *TruMotion* (LG), *Impostazioni nitidezza schermo* (Samsung, in inglese *Picture Clarity*), *Motionflow* (Sony), *Intelligent Frame Creation* (Panasonic), *Stili movimento* (Philips), *Motion Clarity* (TCL), *Ultra Smooth Motion* (Hisense).

**Che cosa fa.** Un film ha 24 fotogrammi al secondo. La TV ne inventa altri e li mette in mezzo, per rendere più fluido il movimento.

**Se la lasci attiva.** I film sembrano una telenovela o una diretta. Puoi anche vedere strappi o aloni intorno alle persone che si muovono. È l'"effetto telenovela".

**Se senza questa funzione i film vanno a scatti,** prima controlla che il lettore invii i film [alla loro velocità](#adattamento-di-frequenza-e-intervallo-dinamico). Se i movimenti lenti della cinepresa ti danno ancora fastidio, prova il livello **più basso**: *Movimento Cinematico* su LG, *Judder Reduction* da 1 a 3 su Samsung, *Fluidità (Film)* su Sony. Inventa dei fotogrammi, ma pochi. È una scelta tua, non un errore.

**Controlla** con i nostri [file di prova](../wiki/16-test-files.md) [0.6a](../wiki/tests/0-start-here.md#t0-6a) e [4.8](../wiki/tests/4-motion.md#t4-8): il secondo mostra che aspetto ha ogni difetto.

Alcune TV hanno anche una voce come *LED Motion Clear* o *Clear Motion*. Spegne per un istante la luce dello schermo tra un fotogramma e l'altro. Il movimento sembra più nitido, ma l'immagine diventa più scura e può sfarfallare. Per i film lasciala disattivata.

<details markdown="1">
<summary>Per esperti: judder, stutter e una contraddizione diffusa</summary>

- ✅ La Filmmaker Mode disattiva l'interpolazione ([FAQ](https://filmmakermode.com/faq/)). Nei film ogni fotogramma è esposto di norma per 1/48 di secondo, e quella leggera scia fa parte del loro aspetto ([di più](../wiki/02-frame-rate-and-motion.md#angolo-dellotturatore-e-scia)).
- ⚠️ Un video divulgativo dice di "stare alla larga dal motion smoothing" ([video 33:32](https://youtu.be/Ki1QMLMkt0A?t=2012)) e anche di attivare il *de-judder* ([video 11:54](https://youtu.be/Ki1QMLMkt0A?t=714)). Sono la stessa tecnologia, con intensità diverse.
- ⚠️ Lo stesso video attribuisce gli scatti al pulldown 3:2. Una TV a 120 Hz che riceve il 24p mostra ogni fotogramma cinque volte, quindi il pulldown non c'è ([il grafico](../wiki/02-frame-rate-and-motion.md#24-50-e-60-hz)). Quello che resta è lo *stutter*, che i pannelli veloci come gli OLED rendono più visibile ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence)).
- **Un nome simile per una cosa diversa.** Alcune marche hanno una voce che mostra il 24p con un ritmo regolare e non inventa nulla: *Real Cinema* su LG, *CineMotion* su Sony, che in Europa si chiama *Modalità Film*. ✅ RTINGS consiglia di tenerla attiva ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=383)). Su Sony l'interpolazione è *Motionflow › Fluidità (Film)*, che funziona "usando l'interpolazione dei fotogrammi" ([Sony](https://helpguide.sony.net/tv/naep2/v1/en/contents/TP1002101663.html)).

</details>

---

## Overscan e formato

**Che cosa scegliere:** l'opzione che mostra l'immagine intera, in qualsiasi stanza: *Adatta allo schermo* (LG, in inglese *Just Scan*), *16:9 standard* o *Fit to Screen* (Samsung), *Full pixel* (Sony), *Originale* (Philips), *Overscan* disattivato (quasi tutte le altre).

**Che cosa fa.** L'*overscan* ingrandisce un po' l'immagine e ne nasconde i bordi. È un'eredità dei televisori a tubo catodico, quando i bordi erano spesso irregolari. *Zoom* e *Wide* fanno di più: tagliano o deformano l'immagine.

**Se la lasci com'è.** Puoi perdere una striscia su tutti e quattro i lati, e tutta l'immagine diventa più morbida perché la TV deve ridisegnarla a un'altra dimensione.

**Le bande nere non sono un difetto.** Molti film sono più larghi di una TV. Le bande sono lo spazio che avanza, e toglierle significa tagliare i lati del film. In [Formati e bande nere](../wiki/05-aspect-ratios.md) trovi le figure.

Per controllare, apri l'[immagine di prova 3](../wiki/08-calibration.md#3-nitidezza-e-bordi-tagliati): devi vedere la linea bianca più esterna su tutti e quattro i lati.

<details markdown="1">
<summary>Per esperti: quando la voce manca o è grigia</summary>

- ✅ La Filmmaker Mode ammette l'overscan solo quando lo richiede il contenuto ([What Hi-Fi](https://www.whathifi.com/advice/what-is-filmmaker-mode-is-it-any-good-and-should-you-turn-it-on)). Sulla Panasonic che abbiamo controllato, in quella modalità il formato dell'immagine è bloccato ([dettagli](../wiki/05-aspect-ratios.md#che-cosa-fare)).
- Philips: secondo il manuale *Originale* non perde nulla, mentre *Fit to screen* e *Fill screen* ingrandiscono l'immagine. Le stesse parole possono quindi voler dire cose opposte su due marche.
- Nell'uso normale le bande non rovinano un OLED: vedi [Bande e burn-in degli OLED](../wiki/05-aspect-ratios.md#bande-e-burn-in-degli-oled)

</details>

---

## Risparmio energetico e sensore di luce

**Che cosa scegliere:** Disattiva, in una stanza buia e in una luminosa. C'è un'eccezione: la correzione per la luce della stanza **dentro la Filmmaker Mode**, che puoi lasciare attiva.

**Che cosa fa.** Il risparmio energetico abbassa la luce dello schermo. Il sensore la cambia durante il giorno, quando la stanza diventa più chiara o più scura. Cerca queste voci anche fuori dal menu Immagine, sotto *Generale* o *Alimentazione*.

**Se la lasci attiva.** L'immagine può essere molto più scura del dovuto, o cambiare mentre guardi. ✅ Su una TV LG con l'impostazione di fabbrica, in una stanza buia, il bianco è sceso da 170 a **92 nit** e le alte luci dei film HDR da 640 a **300**. Il risparmio era di circa 6 W ([HDTVTest, 2022](https://youtu.be/AiL6ZJXta4U?t=143)). (Il *nit* è l'unità di misura della luminosità di uno schermo.)

**Un avviso è normale.** Quando scegli una modalità cinema, la TV può dirti che consumerà di più. Quel messaggio è richiesto dalle norme europee. Conferma.

**Preferisci non pensarci?** Se la stessa TV si usa di giorno e di sera e nessuno vuole cambiare le impostazioni, un sensore di luce è un compromesso ragionevole. Il film sarà un po' meno fedele. 💬

<details markdown="1">
<summary>Per esperti: la correzione approvata, la norma europea e dove si nascondono le voci</summary>

- ✅ **Filmmaker Mode 1.1 (2025)** include una correzione per la luce della stanza. Schiarisce le ombre cambiando solo il gamma, senza alzare il nero e senza toccare il bianco e i colori. L'hanno messa a punto coloristi di Hollywood e l'hanno verificata 31 membri della ASC e della Colorist Society. È presente in "alcuni schermi usciti nel 2025" ([UHD Alliance](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf); [i numeri](../wiki/03-color.md#perché-la-filmmaker-mode-sembra-scura)). Su LG si chiama *Luce ambientale FILMMAKER MODE* (*FILMMAKER MODE Ambient Light*). ⚠️ Funziona bene solo se il sensore della TV è buono. Se vedi la luminosità cambiare a salti, disattivala.
- ✅ **Perché l'immagine di fabbrica è poco luminosa.** Nell'Unione Europea l'etichetta energetica si misura nella "configurazione normale", quella con cui la TV si accende la prima volta. Se scegli una modalità che consuma di più, deve comparire un avviso ([Regolamento (UE) 2019/2021, allegato II](https://www.legislation.gov.uk/eur/2019/2021/annex/II), copia britannica).
- **Dove guardare.** LG: *Generale › Risparmio energetico*. Samsung: *Ottimizzazione della luminosità*, memorizzata per ogni modalità immagine, e *Immagine adattiva*. Sony: *Regolazione automatica in base alla luce ambientale*, oppure *Sens. Luce Amb.* Philips (2025): *Ottimizzazione livello di illuminazione* e tre voci simili, nel menu *Immagine*.
- **Voci che seguono il film.** *Illuminazione moto* (*Motion Lighting*) e funzioni simili abbassano la luce quando nell'immagine si muove poco. Vale la stessa regola: disattivale.

</details>

---

## Luminosità del pannello

**Che cosa scegliere:** in una stanza buia bassa, così che una scena bianca sia comoda da guardare (circa 100 nit). In una stanza luminosa più alta, finché l'immagine si vede bene (circa 200 nit, o anche di più di giorno). Questo vale per il video normale. [In HDR](#tone-mapping-hdr) lasciala dov'è, di solito al massimo.

Esempi di nomi: *Retroilluminazione*, *Luminosità Pixel OLED* (LG), *Contrasto OLED* (Philips), *Livello di illuminazione* (Panasonic). Sulle TV Samsung, Sony e TCL recenti è semplicemente *Luminosità* (*Brightness*).

**Che cosa fa.** Decide quanta luce emette tutto lo schermo, come il regolatore di una lampada. Colori e ombre mantengono le loro proporzioni.

**Se la lasci com'è.** Al buio, uno schermo troppo luminoso stanca gli occhi e fa sembrare grigi i neri di un LCD. Di giorno, uno schermo poco luminoso dà un'immagine piatta.

**In una stanza luminosa è la prima cosa da toccare**, perché non cambia nient'altro.

⚠️ **L'equivoco più comune di questa pagina:** su alcune TV *Luminosità* indica la luce dello schermo, su altre il [livello del nero](#luminosità-livello-del-nero). Per capirlo, cambiala di molto durante una scena chiara. Se cambiano nettamente i **bianchi**, è la luce. Se cambiano soprattutto le **parti scure**, è il livello del nero.

**Non hai uno strumento di misura?** Di sera trova una scena con la neve, un cielo nuvoloso o una pagina bianca. Se ti viene da socchiudere gli occhi, abbassa. 💬

<details markdown="1">
<summary>Per esperti: da dove vengono 100 e 200 nit</summary>

- ✅ **100 nit** è il bianco del riferimento da studio per il video normale, in una stanza con circa 10 lux ([ITU-R BT.2035](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2035-0-201307-I!!PDF-E.pdf)).
- **200 nit** è il valore che RTINGS usa per una stanza con un po' di luce; le sue pagine dicono quale numero lo produce su ogni TV, e noi lo riportiamo nelle [pagine delle TV](../tvs/README.md).
- ✅ Per le prove d'immagine in casa, l'ITU ammette qualsiasi bianco da 70 a 500 nit, con 200 lux che cadono sullo schermo. Per le prove in laboratorio aggiunge che la luminosità "va regolata in base all'illuminazione della stanza" ([ITU-R BT.500-15](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.500-15-202305-I!!PDF-E.pdf), sezioni 2.1.1 e 2.1.2). Per una stanza illuminata non esiste quindi un solo valore giusto.
- I numeri del menu non sono nit, e lo stesso numero su un'altra TV dà una luce diversa.
- ✅ La stessa raccomandazione preferisce il comando della retroilluminazione alla modifica del segnale, perché così restano tutti i gradini dell'immagine (sezione 2.1.6.5).
- *Luminosità di picco* o *Picco di luminanza* (*Peak Brightness*, *Peak Luminance*) lascia che piccole zone chiare superino il resto. In una stanza buia tieni il valore della modalità cinema. In HDR usa *Alto*.
- Un valore più basso significa anche meno calore e meno [usura](../wiki/09-tv-panels.md#burn-in).

</details>

---

## Luminosità (livello del nero)

**Che cosa scegliere:** il valore di fabbrica della modalità cinema, in qualsiasi stanza. Poi controllalo con un'[immagine di prova](../wiki/08-calibration.md#1-livello-del-nero).

Esempi di nomi: *Livello del nero* (LG, Panasonic; su TCL *Black Level*), *Intensità del nero* (Sony), *Dettagli ombre* (Samsung), *Luminosità* o *Brightness* (Hisense e molte TV meno recenti).

**Che cosa fa.** Decide dove comincia il nero. Agisce solo sulle parti più scure dell'immagine.

**Se è sbagliata.** Troppo bassa, e un cappotto scuro diventa una macchia nera senza pieghe. Troppo alta, e il cielo di notte diventa grigio.

![Tre versioni dell'immagine di prova per il livello del nero: troppo basso, spariscono le barre fino al 3 per cento; giusto, spariscono solo le due barre sotto il nero; troppo alto, il nero diventa grigio e compaiono tutte le barre](../assets/charts/black-level.svg)

✅ Calcolo nostro. Qui le barre sono molto più chiare che sulla TV.

**Come si controlla.** Con il nostro video di prova, alza il comando finché vedi le due barre segnate −2 e −1. Abbassalo finché spariscono appena, con la barra del 2 % ancora visibile. Fallo con la luce che hai quando guardi i film.

Se le ombre sono troppo scure solo quando le lampade sono accese, non toccare questa impostazione. Usa il [gamma](#gamma).

**Controlla** con [0.4](../wiki/tests/0-start-here.md#t0-4) dei nostri [file di prova](../wiki/16-test-files.md).

<details markdown="1">
<summary>Per esperti: lo standard, e le immagini senza barre sotto il nero</summary>

- ✅ L'immagine di prova si chiama PLUGE. Ha una striscia un po' più scura del nero e una un po' più chiara. Si regola finché quella più scura sparisce appena e quella più chiara resta visibile, in SDR e in HDR ([ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf), allegato 3). La [nostra immagine](../wiki/08-calibration.md#1-livello-del-nero) ha barre a −2 % e −1 %.
- ⚠️ Le immagini gratuite su YouTube, e le foto, non hanno nulla sotto il nero. Con quelle, abbassa il comando finché sparisce la barra del 2 %, poi rialzalo finché la vedi appena.
- ⚠️ Un noto video divulgativo conta da 0 a 255 ([video 02:12](https://youtu.be/6hAVA6_Sczs?t=132)). Nel segnale video il nero è 16 e il bianco è 235. Per questo esiste l'impostazione successiva.
- *Dettagli ombre* (*Shadow Detail*), *Dark Detail* e *Visibilità aree scure* (*Dark Visibility*) schiariscono le ombre più che spostare il nero. Il loro valore neutro è 0 o Disattiva.

</details>

---

## Livello del nero HDMI (range)

**Che cosa scegliere:** Auto, sulla TV e sul lettore, in qualsiasi stanza. Conta solo per box, lettori e console collegati con l'HDMI.

Esempi di nomi: *Livello di nero HDMI* (Samsung), *Gamma Video* (LG), *Gamma video HDMI* (Sony), *HDMI Dynamic Range* (Hisense). In questi nomi "gamma" vuol dire intervallo: non c'entra con il [gamma](#gamma). Su un computer o una console: *intervallo RGB* (*RGB range*).

**Che cosa fa.** Ci sono due modi di numerare i gradini dal nero al bianco. Il video usa quello *limitato* (*Limited*), i computer spesso quello *completo* (*Full*). TV e lettore devono usare lo stesso.

**Se non vanno d'accordo.** O tutta l'immagine sembra slavata, con i neri grigi, oppure le ombre spariscono nel nero. Succede soprattutto con computer e console.

**Che cosa fare se ti capita:** imposta il lettore su *YCbCr* o *Automatico* e la TV su *Auto*. Se non basta, imposta entrambi su *Limited* (sulla TV può chiamarsi *Basso*, *Low*).

Se la voce è grigia e non puoi cambiarla, non devi fare nulla. Samsung la rende disponibile solo per alcuni segnali.

<details markdown="1">
<summary>Per esperti: i numeri</summary>

- Con 8 bit, il range *limited* mette il nero a 16 e il bianco a 235; il *full* usa 0 e 255. Film e streaming sono limited ([ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf)).
- Segnale limited su una TV impostata su full: il nero appare grigio. Segnale full su una TV impostata su limited: tutto quello che sta sotto 16 e sopra 235 viene tagliato ([BGR](https://bgr.com/2158216/what-hdmi-black-level-means-how-to-adjust-it-correctly/)).
- ⚠️ Sulle TV LG meno recenti questa voce si chiamava *Livello nero* (*Black Level*), il nome che oggi LG usa per il [livello del nero](#luminosità-livello-del-nero) vero e proprio ([Sound & Vision](https://www.soundandvision.com/content/lg-oled65c8pua-oled-ultra-hdtv-review-settings)).

</details>

---

## Contrasto

**Che cosa scegliere:** il valore di fabbrica della modalità cinema, in qualsiasi stanza. Non usarlo per rendere l'immagine più luminosa: per quello c'è la [luminosità del pannello](#luminosità-del-pannello).

**Che cosa fa.** Decide quanto sono luminose le parti *più bianche* dell'immagine. Il nero resta dov'è.

**Se è sbagliato.** Troppo alto, e nuvole, neve e abiti da sposa diventano macchie bianche e piatte. Troppo basso, e l'immagine sembra grigia.

**Come si controlla.** Con la nostra [immagine per il bianco](../wiki/08-calibration.md#2-livello-del-bianco), tutte le barre fino al **98 %** devono essere visibili. Se una si confonde con il bianco, abbassa *Contrasto* finché ricompare.

In HDR lascialo al valore di fabbrica, di solito il massimo.

**Controlla** con [0.5](../wiki/tests/0-start-here.md#t0-5) dei nostri [file di prova](../wiki/16-test-files.md).

<details markdown="1">
<summary>Per esperti: codici e dominanti</summary>

- Il 98 % corrisponde al codice 231 dell'intervallo da 16 a 235 (calcolo nostro). L'ultimo gradino prima del bianco, 234, è difficile da vedere anche su una buona TV ([manuale AVS HD 709](https://www.w6rz.net/avshd709/Patterns-Manual.pdf)).
- Lo stesso manuale avverte che troppo contrasto può colorare i grigi vicini al bianco.
- Sulle TV OLED Philips *Contrasto OLED* non è questa impostazione: è la [luminosità del pannello](#luminosità-del-pannello).

</details>

---

## Nitidezza

**Che cosa scegliere:** il valore neutro della tua marca, in qualsiasi stanza. **0** su LG, Samsung, Panasonic, TCL e Hisense; **50** su quasi tutte le TV Sony. Alcuni modelli fanno eccezione, come la LG UN73 con 10: vale prima [la pagina della tua TV](../tvs/README.md). Se non trovi il tuo, usa un'[immagine di prova](../wiki/08-calibration.md#3-nitidezza-e-bordi-tagliati).

**Che cosa fa.** **Non** aggiunge dettagli. Disegna una linea scura e una chiara lungo ogni bordo, e l'occhio la scambia per nitidezza.

![Un bordo grigio dal 25 al 75 per cento, neutro e con troppa nitidezza: il filtro fa scendere un lato all'8 per cento e salire l'altro al 92 per cento, e il risultato sembra un contorno](../assets/charts/sharpening.svg)

✅ Calcolo nostro con un comune filtro di nitidezza. Le TV usano i loro, quindi la forma esatta cambia.

**Se la lasci com'è.** I volti sembrano duri, i capelli fili di ferro, e intorno a persone e titoli compaiono contorni bianchi. Si notano di più anche i difetti dello streaming di bassa qualità.

💬 Se su un vecchio film un po' morbido ti piace un'immagine più incisa, alzala di poco. Fermati quando dal tuo posto vedi i contorni, e torna al valore neutro per i dischi 4K.

<details markdown="1">
<summary>Per esperti: i valori neutri, e la nitidezza contro la compressione</summary>

- RTINGS indica 0 per LG, Samsung, TCL, Hisense e Vizio, e 50 per Sony ([guida alla calibrazione](https://www.rtings.com/tv/learn/how-to-calibrate-your-tv)). Sulle Sony BRAVIA 7 e A95L ha usato 60, 5 su tre Samsung del 2024 (S95D, Q60D, DU8000) e 10 su un LCD LG del 2020 ([impostazioni](https://www.rtings.com/tv/reviews/lg/un7300/settings)). Il riferimento migliore è la sua pagina per il tuo modello esatto.
- ✅ Sugli OLED LG recenti il valore di fabbrica, 10, lascia intatto il 4K ma aumenta la nitidezza dell'HD: 0 è quindi la scelta sicura ([HDTVTest, 2025](https://youtu.be/YQ9E7RK0gDM?t=184)).
- ⚠️ Un video suggerisce più nitidezza per "compensare la compressione dello streaming" ([video 19:28](https://youtu.be/Ki1QMLMkt0A?t=1168)). La compressione toglie i dettagli fini, e nessun filtro li riporta indietro. Anche quando si conosce con esattezza la sfocatura, basta un po' di rumore per rovinare la ricostruzione 🎬 ([*CD / Blur*, 2025](https://youtu.be/xDLxFGXuPEc?t=376)). Il guadagno è un'impressione, e diventano più nitidi anche i blocchi. Lo stesso video dice comunque che la nitidezza "non crea nuovi dettagli".

</details>

---

## Temperatura colore

**Che cosa scegliere:** l'opzione neutra più calda, in una stanza buia e in una luminosa. Il nome dipende dalla marca:

| Marca | Opzione |
|---|---|
| Samsung, Panasonic | *Caldo 2* (*Warm 2*) |
| LG | *Caldo 40* (2025), *Caldo 50* (2023–2024), *Caldo 2* (anni precedenti) |
| Sony | *Esperto 1*; in HDR *Esperto 2* |
| Philips | *Caldo* |
| TCL, Hisense | *Warm*, con un numero che cambia con il modello |

**Che cosa fa.** Decide se il bianco tende al blu (*freddo*) o al giallo (*caldo*). I film sono fatti per un bianco preciso, chiamato [D65](../wiki/03-color.md#punto-di-bianco-d65). L'opzione calda è quella che ci si avvicina di più.

**Se la lasci com'è.** Tutto ha una dominante blu: volti pallidi, tramonti freddi.

**Sì, all'inizio sembra gialla.** Le modalità da negozio sono molto blu e i tuoi occhi ci sono abituati. Guarda per qualche minuto e l'impressione passa.

**Disattiva i filtri "comfort degli occhi" e "luce blu"** durante un film. Colorano l'immagine di proposito. Lo stesso vale per le voci che adattano il colore del bianco alla stanza.

**Il bilanciamento del bianco** (*guadagno e offset di rosso, verde e blu*, *2 o 20 punti*) è la regolazione fine della stessa cosa. Non toccarlo a occhio e non copiare i numeri di un'altra TV. Serve qualcosa che misuri: per cominciare basta un'[app per il telefono](../wiki/08-calibration.md#calibrazione-con-il-telefono).

<details markdown="1">
<summary>Per esperti: quanto sbaglia "freddo", e da dove vengono i valori</summary>

- ✅ Il D65, circa 6500 K, è il bianco del video HD, 4K e HDR ([ITU-R BT.709](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.709-6-201506-I!!PDF-E.pdf), [BT.2100](https://www.itu.int/rec/R-REC-BT.2100)). Un bianco a 9300 K è un errore molto più grande di quelli di cui si occupa una calibrazione ([tabella](../wiki/08-calibration.md#errori-visibili)).
- LG 2025: *Warm 40* secondo [HDTVTest](https://youtu.be/YQ9E7RK0gDM?t=120). Sony: RTINGS usa *Expert 1* in SDR ed *Expert 2* in HDR su tutte le TV Sony che abbiamo controllato ([esempio](https://www.rtings.com/tv/reviews/sony/bravia-8-ii-oled/settings)). Per TCL è *Warm 5* sui modelli 2025; per Hisense è *Warm 1* sulla U8Q, secondo FlatpanelsHD.
- Che cosa fanno *guadagno* e *offset* si vede in [questo grafico](../wiki/08-calibration.md#che-cosa-vuol-dire-calibrare).
- 🎬 Un video mostra quanto in fretta si abitua l'occhio ([video 09:46](https://youtu.be/Ki1QMLMkt0A?t=586)). ⚠️ Quello che dice sulla TV giapponese "più blu" è [documentato solo in parte](../wiki/03-color.md#punto-di-bianco-d65).

</details>

---

## Gamma

**Che cosa scegliere:** in una stanza buia *BT.1886* o *2.4*. In una stanza luminosa *2.2*. Se la tua TV ha un cursore senza questi nomi, tieni il valore della modalità cinema, e in una stanza luminosa spostalo di un passo verso il più chiaro.

**Che cosa fa.** Decide quanto sono luminosi le ombre e i toni medi. Il nero e il bianco restano dove sono. Un numero **più alto** significa ombre **più scure**.

![Grafico della luce in funzione del segnale, per il 30 per cento più scuro del segnale: gamma 2,2 sta sempre sopra gamma 2,4, e al 20 per cento del segnale dà 2,9 nit contro 2,1](../assets/charts/gamma.svg)

✅ Calcolo nostro, per uno schermo con il bianco a 100 nit.

**Se è sbagliato.** Con le luci accese e il valore da "stanza buia", in una scena notturna non riconosci chi c'è nell'inquadratura. Al buio, con il valore da "stanza luminosa", le scene notturne sembrano velate.

**È il cambiamento più utile in una stanza luminosa**, insieme alla luminosità del pannello. Dà a un tono scuro (10 % del segnale) il 58 % di luce in più, senza toccare il bianco o i colori.

**BT.1886 o 2.4?** Su un OLED sono la stessa cosa. Su un LCD preferisci *BT.1886*: conserva più dettagli nelle ombre.

<details markdown="1">
<summary>Per esperti: lo standard, le eccezioni e le prove a favore del 2.2</summary>

- ✅ [ITU-R BT.1886](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1886-0-201103-I!!PDF-E.pdf) (2011) è la curva di riferimento per gli schermi da studio: un esponente di 2,4, corretto in base al livello del nero dello schermo. [Di più](../wiki/03-color.md#gamma).
- RTINGS dà lo stesso consiglio: BT.1886 o 2.4 al buio, 2.2 in una stanza più luminosa ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=239)). Le sue pagine di impostazioni usano 2.2, perché presuppongono una stanza con un po' di luce.
- La correzione approvata per la Filmmaker Mode funziona allo stesso modo: più la stanza è luminosa, più l'esponente è basso ([UHD Alliance](https://alliance.experienceuhd.com/wp-content/uploads/2025/10/UHDA-White-Paper-on-Ambient-Light-Compensation-for-Filmmaker-Mode-v4-clean.pdf), tabella a p. 4).
- **Il nome nel menu non dice sempre la verità.** ✅ Sulla Hisense U8Q FlatpanelsHD ha misurato che *BT.1886* è troppo scuro: l'impostazione *2.2* dava un 2,4 reale, e *2.0* un 2,2 reale ([recensione](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1759478065)). La nostra [pagina di quella TV](../tvs/hisense-u8q-2025.md) usa i valori corretti.
- **Cursori:** su alcune TV Sony RTINGS suggerisce −2 per una stanza buia e 0 per una illuminata.
- ❌ "Il Rec.709 ha introdotto la curva 2.2" ([video 15:12](https://youtu.be/6hAVA6_Sczs?t=912)): definisce la curva della telecamera, non quella dello schermo. ❌ "Bianco all'1 % = 63/255" ([video 14:37](https://youtu.be/6hAVA6_Sczs?t=877)): con gamma 2,2 è circa 31.

</details>

---

## Local dimming

**Che cosa scegliere:** Alto, in qualsiasi stanza. Se vedi aloni intorno ai sottotitoli, o se l'immagine sembra "respirare", scendi di un livello. Le TV OLED e gli LCD più semplici non hanno questa impostazione.

Esempi di nomi: *Attenuazione locale* (Samsung), *Local Dimming* (TCL, Hisense), *LED Local Dimming* (LG), *Luminosità automatica per aree (dimming)* (Sony).

**Che cosa fa.** Una TV LCD ha delle luci dietro lo schermo. Le TV migliori le dividono in zone e le abbassano dove l'immagine è scura. Così il nero sembra nero e non grigio.

**Se lo lasci disattivato.** Nelle scene notturne sembra che ci sia nebbia sullo schermo.

**L'effetto collaterale** è l'alone: una zona è molto più grande di una stella o di una lettera, quindi la luce si allarga intorno alle cose chiare.

![Grafico dell'alone calcolato intorno a un punto di 5 millimetri a 1.000 nit su un LCD da 65 pollici: con 72 zone si allarga più di 15 centimetri per lato, con 1.530 zone circa 4, con 20.736 zone circa 1; accanto al punto l'alone è di 0,2 nit in tutti e tre i casi, su un OLED è zero](../assets/charts/panel-halo.svg)

Calcolo nostro; il modello e i suoi limiti sono in [Pannelli TV](../wiki/09-tv-panels.md#aloni).

**Come si giudica.** Guarda una scena notturna con i sottotitoli bianchi, a luci spente, dal tuo solito posto.

**Controlla** con [0.9](../wiki/tests/0-start-here.md#t0-9) dei nostri [file di prova](../wiki/16-test-files.md).

<details markdown="1">
<summary>Per esperti: eccezioni e nomi simili</summary>

- Partire dal livello alto e scendere è il metodo di RTINGS ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=334)). ⚠️ Su alcune TV i livelli più alti nascondono anche dettagli nelle ombre: per le Hisense [U8Q](../tvs/hisense-u8q-2025.md) e [U7Q Pro](../tvs/hisense-u7q-pro-2025.md) i recensori preferiscono *Low* (basso).
- Non esiste un valore di riferimento, perché i monitor da studio funzionano in un altro modo.
- **Non sono la stessa cosa:** *Ottimizzatore contrasto* (Samsung), *Super contrasto* (Sony) e *Local Contrast* (TCL) sono [miglioramenti dell'immagine](#miglioramenti-dellimmagine). Disattivali.
- *Peak Luminance* (*Picco di luminanza*), *Peak Brightness* (*Luminosità di picco*) o *Peaking Brightness* decidono quanto può diventare luminosa una zona accesa. In HDR usa *Alto*.
- ⚠️ Un video dice che la Filmmaker Mode disattiva il local dimming ([video 23:50](https://youtu.be/Ki1QMLMkt0A?t=1430)). Dipende dalla TV. L'elenco pubblico di ciò che la modalità disattiva non ne parla ([FAQ](https://filmmakermode.com/faq/)).

</details>

---

## Miglioramenti dell'immagine

**Che cosa scegliere:** Disattiva per tutti, in qualsiasi stanza. Colore e tinta restano al valore neutro, di solito a metà della scala. Lo spazio colore resta su *Auto*.

**Che cosa fanno.** È una famiglia di funzioni che "migliorano" l'immagine scena per scena. I nomi sono molti, i tipi pochi ([come funzionano AI-PQ, AI-SR e MEMC](../wiki/14-picture-processing.md)):

| Tipo | Esempi di nomi | Che cosa fa a un film |
|---|---|---|
| **Contrasto e nero** | *Contrasto dinamico*, *Ottimizzatore contrasto*, *Regolazione del nero*, *Local Contrast* | Ombre più scure e luci più forti di quelle del film; si perdono dettagli e la luminosità cambia a salti |
| **Colore** | *Colore Brillante*, *Ottimizzatore di colore*, *Colore dinamico* | Colori più forti: volti arancioni, erba fosforescente |
| **Spazio colore** | *Gamma colore*, *Spazio colore*: *Native* o *Wide* | Ogni colore spinto al limite dello schermo. Scegli *Auto* |
| **Dettaglio** | *Super Resolution*, *Reality Creation* | Contorni artificiali, come con troppa [nitidezza](#nitidezza) |
| **Riduzione del rumore** | *Riduzione rumore*, *Riduzione rumore MPEG* | Cancella la grana della pellicola, e con lei i dettagli fini |
| **Sfumature più morbide** | *Gradazione cromatica* (*Smooth Gradation*), *Gradation Clear*, *Gradient* | Nasconde le strisce nei cieli e nella nebbia, e sfoca un po' di dettaglio fine |
| **Falso HDR** | *HDR Enhancer*, *Rimasterizzazione automatica HDR* | Trasforma il video normale in qualcosa che somiglia all'HDR |
| **Immagine AI** | *AI Picture*, *Immagine adattiva* | Cambia più cose di queste insieme |

**Se li lasci attivi.** Il film cambia da una scena all'altra in modi che nessuno ha deciso, e spesso due di queste funzioni si danno battaglia.

**Tre eccezioni ragionevoli**, sempre al livello **più basso**:

- la *gradazione cromatica* (*Smooth Gradation*), se sui servizi di streaming vedi spesso delle strisce nei cieli;
- la *riduzione del rumore*, per vecchie registrazioni e canali TV di bassa qualità;
- la *super risoluzione*, per i DVD e le sorgenti molto morbide. 💬

In una stanza luminosa, prima di usare qualsiasi ottimizzatore del contrasto, prova la [luminosità del pannello](#luminosità-del-pannello) e il [gamma 2.2](#gamma).

**Controlla** con [0.7](../wiki/tests/0-start-here.md#t0-7) e [0.8](../wiki/tests/0-start-here.md#t0-8) dei nostri [file di prova](../wiki/16-test-files.md).

<details markdown="1">
<summary>Per esperti: fonti, strisce e grana</summary>

- ✅ La Filmmaker Mode disattiva l'aumento della nitidezza, la riduzione del rumore e le elaborazioni simili ([FAQ](https://filmmakermode.com/faq/)).
- **Le strisce** (*banding*) vengono dalla compressione e dal video a 8 bit ([perché](../wiki/01-image-pipeline.md#banding)). Alcuni OLED ne aggiungono di proprie nelle sfumature scure, e lì il livello più basso aiuta ([pannelli](../wiki/09-tv-panels.md#uniformità-dello-schermo)).
- **La grana** porta con sé il dettaglio più fine di un film ([perché](../wiki/01-image-pipeline.md#rimasterizzazioni-grana-e-ia)).
- **Spazio colore:** i film usano Rec.709 o P3, e il segnale dice quale. *Auto* lo legge ([gamut](../wiki/03-color.md#gamut)).
- 💬 Un video suggerisce un contrasto dinamico basso in una stanza molto luminosa ([video 24:24](https://youtu.be/Ki1QMLMkt0A?t=1464)). Cambia il gamma da una scena all'altra, quindi noi proveremmo prima le regolazioni fisse.
- **Guarda con i tuoi occhi:** apri l'[immagine con i gradini di grigio](../wiki/08-calibration.md#4-e-5-controlla-il-risultato) e attiva i miglioramenti uno alla volta.

</details>

---

## Formato HDMI avanzato

**Che cosa scegliere:** Attivo, per la porta HDMI a cui è collegato il lettore, il box o la console. La luce della stanza non conta. Se usi solo le app della TV, salta questa impostazione.

Esempi di nomi: *Segnale di ingresso Plus* (Samsung, in inglese *Input Signal Plus*), *HDMI Deep Colour: 4K* (LG), *Formato segnale HDMI › Formato avanzato* (Sony), *HDMI Ultra HD: Ottimale* (Philips).

**Che cosa fa.** Permette a quella porta di accettare i segnali più ricchi, come il 4K con HDR. Su molte TV di fabbrica è disattivato, così i vecchi lettori funzionano senza problemi.

**Se lo lasci com'è.** Paghi per film in 4K HDR e li vedi in versione normale, senza nessun avviso.

**Come si controlla.** Avvia un film HDR sul lettore. Sulla TV deve comparire per un attimo la scritta *HDR* o *Dolby Vision*. Se dopo la modifica lo schermo resta nero, il box o il cavo non ce la fanno: disattivalo per quella porta, oppure prova un [cavo Premium High Speed](players.md#cavo-e-porta-hdmi).

<details markdown="1">
<summary>Per esperti: di quanti dati ha bisogno un film</summary>

- ✅ Non molti: il 4K HDR a 24 Hz occupa 8,9 Gbps, a 50 o 60 Hz 17,8 (calcolo nostro, [i conti](players.md#cavo-e-porta-hdmi)). 💬 L'impostazione conta anche per i film, perché spesso la TV comunica al lettore che accetta l'HDR solo quando è attiva.
- Sulle porte HDMI 2.1 un secondo livello dell'impostazione aggiunge il 4K a 120 Hz, per i giochi.

</details>

---

## Adattamento di frequenza e intervallo dinamico

**Che cosa scegliere:** Attiva, per entrambe. Queste due impostazioni di solito si trovano **sul box o sul lettore**, non sulla TV. Sulla TV tieni *Real Cinema* (LG), *CineMotion* o *Modalità Film* (Sony) attivi o in automatico.

Esempi di nomi: *Adatta ai contenuti* (Apple TV, in inglese *Match Content*), *Adatta alla frequenza fotogrammi dei contenuti* (Google TV), *Match Original Frame Rate* (Fire TV). In [Box e lettori](players.md) trovi i passaggi per ogni box.

**Che cosa fanno.** Il box invia ogni film così com'è: 24 fotogrammi al secondo se ne ha 24, HDR solo se è HDR.

![Schema di un film SDR a 24 fotogrammi al secondo che passa da un box: con l'adattamento attivo il box invia 24 Hz SDR e la TV mostra un movimento regolare in modalità SDR; con l'adattamento spento il box ripete dei fotogrammi e trasforma l'SDR in HDR, quindi il movimento è irregolare e la TV usa la modalità HDR](../assets/charts/signal-chain.svg)

Disegno nostro.

**Se le lasci disattivate.** I movimenti lenti della cinepresa avanzano a piccoli scatti, e i film normali vengono mostrati come se fossero HDR, con colori e luminosità strani.

Quando parte un film lo schermo può diventare nero per un secondo o due. È il cambio di formato, non un guasto.

**Controlla** con [0.6a](../wiki/tests/0-start-here.md#t0-6a) e [0.6b](../wiki/tests/0-start-here.md#t0-6b) (passi regolari) e [0.1](../wiki/tests/0-start-here.md#t0-1) (nessun logo HDR) dei nostri [file di prova](../wiki/16-test-files.md). Tutti gli altri modi di adattare i fotogrammi sono [qui](../wiki/02-frame-rate-and-motion.md#come-una-tv-mostra-i-24-fps).

<details markdown="1">
<summary>Per esperti: l'esempio dell'Apple TV, il QMS, e perché il VRR non è la risposta</summary>

- **Apple TV 4K:** Formato *4K SDR* (50 Hz in Europa, 60 Hz in Nord America), *Adatta all'intervallo dinamico* e *Adatta alla frequenza dei fotogrammi* attivi, *YCbCr*, Chiave cromatica (*Chroma*) *4:2:0*, oppure *4:4:4* se l'immagine resta stabile, Formato audio *Automatico* con Dolby Atmos attivo. Fonti e motivi sono in [Lettori](players.md#apple-tv-4k).
- **Croma.** 💬 Con i film la scelta tra 4:2:0, 4:2:2 e 4:4:4 cambia poco, perché sono memorizzati in 4:2:0 ([perché](../wiki/01-image-pipeline.md#sottocampionamento-del-colore-444-422-420)).
- **Il 24p senza judder** richiede una frequenza di aggiornamento multipla di 24 ([RTINGS](https://www.rtings.com/tv/learn/research/motion-cadence); [grafico](../wiki/02-frame-rate-and-motion.md#24-50-e-60-hz)). Non serve un cavo speciale.
- ⚠️ Un video consiglia per questo il **VRR** e un cavo VRR ([video 34:33](https://youtu.be/CFol4HFxVec?t=2073)). Il VRR è fatto per i giochi, dove la frequenza dei fotogrammi cambia di continuo.
- **Il QMS** (*Quick Media Switching*, HDMI 2.1a) usa il meccanismo del VRR per cambiare frequenza senza lo schermo nero ([HDMI.org](https://hdmi.org/spec2sub/quickmediaswitching), [What Hi-Fi](https://www.whathifi.com/advice/what-is-quick-media-switching-qms-the-latest-hdmi-21-feature-explained)). Devono supportarlo entrambi i dispositivi, per esempio un'Apple TV 4K dal 2022 in poi con un OLED LG o Samsung recente. Il passaggio tra SDR e HDR può comunque oscurare lo schermo.
- ✅ *CineMotion* e *Modalità Film* (*Film mode*) sono la stessa voce Sony: la guida americana ([*CineMotion*](https://helpguide.sony.net/tv/musltn1/v1/en-003/print.html)) e quelle europee le descrivono con le stesse parole. Mostra il 24p con un ritmo regolare e non inventa nulla.

</details>

---

## Tone mapping HDR

**Che cosa scegliere:** in una stanza buia *Disattiva* o *Static*. In una stanza luminosa *Attiva* o *Active* se il film sembra troppo scuro, altrimenti come al buio. Vale solo mentre guardi un film HDR.

In qualsiasi stanza **lascia al valore HDR di fabbrica** la luminosità del pannello e il contrasto: di solito è il massimo. Non toccare nemmeno il gamma. In HDR è il film a dire quanto deve essere luminoso ogni punto, e se abbassi questi valori si scurisce tutto.

Esempi di nomi: *Mappatura dinamica dei toni* (LG), *Dynamic Tone Mapping* (TCL, Hisense), *Mappatura dei toni HDR* (Samsung), *HDR tone mapping* (Sony), *Mappatura toni HDR* (Panasonic).

**Che cosa fa.** Un film HDR può contenere luci più forti di quelle che la tua TV sa mostrare. La TV deve farle rientrare nei propri limiti: è il *tone mapping*. *Static* usa una sola regola per tutto il film. Quello *dinamico* decide di nuovo a ogni scena, e di solito rende l'immagine più luminosa.

![Grafico di tre metodi di tone mapping per un film da 4.000 nit su una TV da 800 nit: tagliare, ridurre tutto in proporzione, oppure comprimere gradualmente le alte luci](../assets/charts/tone-mapping.svg)

✅ Calcolo nostro; i metodi sono spiegati in [HDR](../wiki/04-hdr.md#tone-mapping).

**Se è sbagliato.** Con quello *dinamico* attivo le scene notturne possono sembrare troppo chiare, e la TV fa scelte che il regista non ha fatto. Se è disattivato su una TV poco luminosa, alcuni film sembrano troppo scuri. Tutte e due le cose sono normali: scegli a occhio con un film che conosci.

**Con il Dolby Vision** scegli la modalità cinema e lascia stare il resto: il film porta con sé le proprie istruzioni. In una stanza luminosa usa la variante che si adatta alla luce (*Dolby Vision IQ*, *Dolby Vision Bright* o un nome simile), oppure *HDR10+ Adaptive*.

<details markdown="1">
<summary>Per esperti: statico, dinamico, HGIG, e perché non abbassare la luce</summary>

- ✅ La PQ, la curva dell'HDR, è assoluta: ogni valore corrisponde a un numero di nit ([ITU-R BT.2100](https://www.itu.int/rec/R-REC-BT.2100)). Abbassare la luce del pannello o il contrasto rompe questo legame ([RTINGS](https://youtu.be/GxhZpRxB1b8?t=574), [HDTVTest](https://youtu.be/YQ9E7RK0gDM?t=443)).
- RTINGS: *disattivato* è il più fedele per i film, *attivo* è più luminoso e meno preciso, *HGIG* è per i giochi, dopo aver calibrato la console ([RTINGS, 2026](https://youtu.be/GxhZpRxB1b8?t=621)).
- Nessun metodo è obbligatorio, quindi non c'è un riferimento esatto: decide ogni produttore ([di più](../wiki/04-hdr.md#tone-mapping)).
- **Il gamma in HDR.** Alcune TV mostrano una voce *Gamma* con *ST.2084* o un nome simile. Lasciala stare: è la curva PQ.
- ⚠️ "Il Dolby Vision è retrocompatibile con l'HDR10" ([video 29:22](https://youtu.be/6hAVA6_Sczs?t=1762)) è vero [solo per alcuni profili](../wiki/04-hdr.md#hdr10-hdr10-dolby-vision).
- ❌ "Bastano 400 nit per scrivere HDR sulla scatola" ([video 26:09](https://youtu.be/6hAVA6_Sczs?t=1569)): per le TV [non c'è un minimo](../wiki/04-hdr.md#le-scritte-hdr-sulle-tv).

</details>

---

## In sintesi: riferimento e scelta

Il *riferimento* è il film come è stato approvato in studio. Una *modifica motivata* se ne allontana per una buona ragione.

| Impostazione | Riferimento | Modifica motivata | Da evitare |
|---|---|---|---|
| Modalità immagine | Filmmaker / Cinema | Un'altra modalità per sport e giochi | *Vivid*, *Dynamic* |
| Motion smoothing | Disattiva | Il livello più basso, se i movimenti lenti della cinepresa vanno a scatti e ti disturbano; attivo per lo sport | Livelli alti con i film |
| Dimensione dell'immagine | Niente tagliato | Nessuna | *Zoom*, immagine allargata |
| Risparmio energetico, sensore | Disattiva | La correzione dentro la Filmmaker Mode | Risparmio energetico su *Auto* |
| Luminosità del pannello (SDR) | Circa 100 nit, stanza buia | Circa 200 nit o più con luce nella stanza | Bianco abbagliante al buio |
| Livello del nero | Regolato con un'immagine di prova | Nessuna | Ombre che spariscono |
| Livello del nero HDMI | Uguale su TV e lettore | Nessuna | Due valori diversi |
| Contrasto | Barre visibili fino al 98 % | Nessuna | Macchie bianche senza dettagli |
| Nitidezza | Valore neutro della marca | Un piccolo passo in più con sorgenti morbide, senza contorni | Valori alti |
| Temperatura colore | D65: *Caldo 2*, *Caldo 50* o *40*, *Esperto 1* | Nessuna | *Freddo*, *Standard* |
| Gamma | BT.1886 / 2.4 | 2.2 con luce nella stanza | Gamma dinamico |
| Local dimming | Nessuno definito | Il livello più alto senza aloni fastidiosi | Tenerlo disattivato |
| Miglioramenti | Disattiva | Gradazione cromatica al livello più basso | Funzioni *dinamiche* e *AI* |
| Tone mapping HDR | Static, che segue il film | Dinamico o *IQ* in una stanza luminosa o su una TV meno luminosa | Meno luce o meno contrasto in HDR |
| Bilanciamento del bianco | Come lo lascia la modalità, o misurato | Correzione a 2 punti con un'app per il telefono | 10 o 20 punti e comandi dei colori a occhio |
