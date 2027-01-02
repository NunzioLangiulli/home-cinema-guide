# TV o box

> Alcune impostazioni sono della TV, altre del box o del lettore, qualcuna di entrambi. Questa pagina ti dice dove cercare. Le etichette sono spiegate nella [pagina iniziale](../README.md#etichette-di-affidabilità).

## In breve

**Il box decide che cosa arriva alla TV. La TV decide come si vede.** Quindi le impostazioni dell'immagine sono sulla TV, anche quando il film arriva da un box. Un'eccezione: se il box ha funzioni proprie per l'immagine o per l'IA, [spegnile](../wiki/14-picture-processing.md#che-cosa-fare).

| I tuoi film arrivano da | Da impostare sulla TV | Da impostare sul box o sul lettore |
|---|---|---|
| **Le app della TV** (Netflix, Prime Video… nella schermata iniziale della TV) | Tutto | Niente: non c'è nessun box |
| **Un box o una chiavetta** in una porta HDMI (Apple TV, Google TV Streamer, Fire TV, Shield…) | Immagine, uscita audio e porta HDMI | Risoluzione, adattamento di frequenza e HDR, formato audio |
| **Un lettore di dischi** | Come con un box | Video su Automatico, audio su *Bitstream*, audio secondario spento ([passaggi](players.md#lettori-blu-ray-4k)) |
| **Una console o un computer** | Come con un box | [I loro passaggi](players.md#che-cosa-fare) |

Se usi entrambi, regola entrambi: spesso la TV conserva impostazioni dell'immagine separate per le sue app e per ogni porta HDMI.

**Il box è collegato a una soundbar o a un sintoamplificatore?** Attiva il formato avanzato sulla porta della TV che usa la soundbar o il sintoamplificatore. Anche la soundbar o il sintoamplificatore deve lasciar passare 4K, HDR e [HDCP 2.2](players.md#cavo-e-porta-hdmi). I livelli dei diffusori e la modalità notte si regolano sulla soundbar o sul sintoamplificatore. Un'Apple TV 4K ha bisogno di questo collegamento, o dell'eARC, [per l'Atmos](players.md#apple-tv-4k).

## Dove si trova ogni impostazione

| Impostazione | Con un box o un lettore | Con le app della TV |
|---|---|---|
| [Modalità immagine](settings-explained.md#modalità-immagine), luminosità, contrasto, colore, gamma, nitidezza | <span class="on-tv">TV</span> | <span class="on-tv">TV</span> |
| [Motion smoothing](settings-explained.md#motion-smoothing) | <span class="on-tv">TV</span> | <span class="on-tv">TV</span> |
| [Adattamento di frequenza e HDR](settings-explained.md#adattamento-di-frequenza-e-intervallo-dinamico) | <span class="on-box">Box</span> | Niente da adattare. Tieni attivo *Real Cinema* o *Modalità Film* |
| [Formato HDMI avanzato](settings-explained.md#formato-hdmi-avanzato) | <span class="on-tv">TV</span> per la porta del box | Non serve |
| [Livello del nero HDMI](settings-explained.md#livello-del-nero-hdmi-range) | <span class="on-tv">TV</span> <span class="on-box">Box</span> entrambi su *Auto* | Non serve |
| [Miglioramenti dell'immagine](settings-explained.md#miglioramenti-dellimmagine) e funzioni IA | <span class="on-tv">TV</span> <span class="on-box">Box</span> spenti su entrambi | <span class="on-tv">TV</span> |
| Ingrandire l'HD a 4K | Uno dei due. Con il box fisso sul 4K, lo fa il box | <span class="on-tv">TV</span> |
| [Surround e Atmos](../wiki/06-audio.md#impostazioni-pratiche) | <span class="on-box">Box</span> manda il formato, <span class="on-tv">TV</span> lo inoltra, a meno che il box sia collegato direttamente alla soundbar o al sintoamplificatore | <span class="on-tv">TV</span> |
| Qualità e HDR dentro l'app, [abbonamento](players.md#abbonamenti-con-4k-hdr-e-atmos) | <span class="on-box">Box</span> nelle sue app | <span class="on-tv">TV</span> nelle sue app |
| [Privacy](../wiki/07-privacy-acr.md#che-cosa-fare) | <span class="on-tv">TV</span> <span class="on-box">Box</span> ognuno ha le sue impostazioni, e la TV può riconoscere anche quello che arriva dall'HDMI | <span class="on-tv">TV</span> |

## Regolare la TV con un box

1. **Avvia un film sul box**, così la TV è su quella porta HDMI e nel formato giusto.
2. **Prendi il telecomando della TV**, non quello del box. Apri il menu della TV sopra il film.
3. **Cambia le impostazioni dell'immagine** come nell'[avvio rapido](../QUICK-START.md) o nella [pagina della tua TV](../tvs/README.md).
4. **Copiale sugli altri ingressi**, se la TV lo permette. La voce ha nomi come *Applica a tutti gli ingressi* o *Applica impostazioni immagine*; la pagina della tua TV dice quale.
5. **Ripeti una volta con un film HDR.** SDR e HDR hanno impostazioni separate.
6. **Poi regola il box** con i passaggi per [il tuo modello](players.md#che-cosa-fare).

## Distinguere TV e box

Molte TV hanno lo stesso sistema dei box: Google TV, Fire TV e Roku esistono sia dentro le TV sia come box separati, con una schermata iniziale quasi identica. Per sapere quale stai guardando:

- Premi *Sorgente*, *Ingressi* o *HDMI* sul telecomando **della TV**. Se l'ingresso attivo è una porta HDMI, sei sul box.
- Apri le impostazioni. Se trovi *Modalità immagine*, sei sulla TV. Se trovi *Risoluzione* e *Adatta ai contenuti*, sei sul box.

Controlla l'ingresso quando qualcosa non va: un film che si vede bene nell'app della TV e male sul box indica un problema del box, del suo cavo o delle impostazioni di quella porta.

## App della TV o box separato

| | Le app della TV | Un box separato |
|---|---|---|
| **A favore** | Un solo telecomando, nessun cavo, niente da adattare | App e aggiornamenti anche se la TV è vecchia; menu più veloci 💬; lo stesso sistema su qualsiasi TV |
| **Contro** | Sulle TV più vecchie le app diventano lente o spariscono | Una cosa in più da regolare; 24p e HDR corretti solo con l'adattamento attivo, nelle app che lo supportano |

💬 Parti dalle app della TV. Aggiungi un box se sono lente, se ne manca una o se lì i film vanno [a scatti](../wiki/02-frame-rate-and-motion.md#judder-e-stutter) e altrove no. Con un box puoi anche tenere la TV [offline](../wiki/07-privacy-acr.md#che-cosa-fare), la scelta più sicura per la privacy. L'immagine però non migliora: il pannello resta quello.

## Pagine collegate

- **La TV:** [Impostazioni TV](settings-explained.md), [nomi dei menu per marca](names-by-brand.md), [pagina della tua TV](../tvs/README.md).
- **Il box o il lettore:** [Box e lettori](players.md).
- **Entrambi:** il [controllo in dieci passi](../wiki/tests/0-start-here.md) dice per ogni difetto se intervenire sulla TV o sul box.
