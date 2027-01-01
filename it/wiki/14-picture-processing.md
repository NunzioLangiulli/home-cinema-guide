# L'elaborazione dell'immagine: super risoluzione, IA e movimento

> SR, AI-SR, AI-PQ e MEMC non sono formati. Sono cose che una TV o un box fa all'immagine dopo averla decodificata. Questa pagina spiega che cosa fa ognuna, quando aiuta e quando rovina. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

| Funzione | Per i film | Quando può servire |
|---|---|---|
| **AI-PQ** (immagine automatica) | Spenta | Programmi TV e sport, se il risultato ti piace |
| **AI-SR**, **Super Resolution** | Spenta con il 4K e con un buon HD | Al minimo con i DVD e con gli streaming molto morbidi |
| **MEMC** (motion smoothing) | Spento | Sport; per i film solo se gli scatti nelle panoramiche ti danno davvero fastidio, al minimo |
| **Contrasto dinamico** | Spento | In una stanza luminosa, dopo aver provato il [gamma 2.2](../settings/settings-explained.md#gamma) |

Due regole evitano molti guai:

1. **Deve elaborare un solo apparecchio.** Se il box ingrandisce con l'IA e la TV aumenta la nitidezza, ottieni due strati di aloni. Scegli il migliore e spegni l'altro.
2. **La Filmmaker Mode spegne quasi tutto questo** sulla TV, ma non sul box. Guarda anche nel menu immagine del box.

I valori consigliati sono in [Miglioramenti dell'immagine](../settings/settings-explained.md#miglioramenti-dellimmagine) e [Motion smoothing](../settings/settings-explained.md#motion-smoothing-fluidità-artificiale).

## Ogni schermo deve ingrandire

Uno schermo 4K ha 8,3 milioni di pixel, un film in HD 2,1. Qualcosa deve riempire gli altri tre su quattro, qualunque impostazione tu scelga. Cambia il modo:

| Metodo | Come funziona | Risultato |
|---|---|---|
| **Ripetere i pixel** | Ogni pixel diventa un quadratino | Bordi a scalini; utile solo per immagini di prova e vecchi videogiochi |
| **Filtro semplice** (bilineare, bicubico) | Fa la media dei vicini | Liscio e un po' morbido |
| **Filtro migliore** (Lanczos e simili) | Guarda più vicini | Più nitido, con aloni leggeri |
| **Super risoluzione (SR)** | Trova bordi e trame e li ridisegna più netti | Nitido, a volte artificiale |
| **Super risoluzione con IA (AI-SR)** | Una rete neurale, addestrata su coppie di immagini piccole e grandi, indovina che cosa dovrebbe esserci | Nitido; può inventare |

**Nessun metodo può riportare quello che il file non contiene.** Può solo fare un'ipotesi probabile. Va bene per un logo o una lettera, meno per un volto sullo sfondo.

## Super risoluzione e AI-SR

**Storia.** Le TV con un chip per la "super risoluzione" sono comparse intorno al 2010 ❓. 💬 La versione con IA ha bisogno di una parte del chip fatta per le reti neurali (NPU). ✅ MediaTek, i cui chip sono in molte TV, descrive il suo AI-SR come un upscaling in tempo reale alla risoluzione dello schermo che ritocca anche nitidezza e colore e riduce rumore e scalini ([MediaTek](https://i.mediatek.com/digital-tv)). Fra i box, il nome lo usa Amlogic: un produttore di box attribuisce al chip S905X5 un'unità apposita da 3,2 a 4 TOPS (migliaia di miliardi di operazioni al secondo) ([Homatics](https://www.homatics.com/blogs/smart-home-guides/the-next-step-in-home-entertainment-amlogic-s905x5-and-homatics-vision)). I box con altri chip, come il Google TV Streamer, non la pubblicizzano.

⚠️ Chi vende scrive "l'HD diventa quasi 4K". È pubblicità. Non abbiamo trovato misure indipendenti dell'AI-SR sui box. ❓

| Aiuta | Rovina |
|---|---|
| DVD e HD con bordi puliti: animazione, scritte, grafica | La grana: la scambia per rumore, o la trasforma in sabbia |
| Streaming morbidi a 720p | Volti lontani, capelli, erba: trame inventate |
| | Immagini già nitide |

**Prova tu:** i nostri [file del dettaglio](16-test-files.md#file-dellelaborazione) mostrano lo stesso disegno a 540p, 720p, 1080p e 2160p. Con l'AI-SR acceso, confronta quelli piccoli con quello a 2160p, che è la verità.

## AI-PQ

**In breve:** qui PQ vuol dire *picture quality*, qualità dell'immagine. Non c'entra niente con la curva PQ dell'HDR.

**Come funziona.** ✅ Mentre guardi, il chip riconosce volti e tipi di scena, e cambia di conseguenza saturazione, luminosità, nitidezza e riduzione del rumore ([MediaTek](https://i.mediatek.com/digital-tv)). Altri produttori usano la stessa idea con nomi come *AI Picture*, *AiPQ Engine* o *scene detection*.

| Punti forti | Punti deboli |
|---|---|
| Nessuna impostazione da imparare | L'aspetto del film cambia da una scena all'altra, e nessuno l'ha scelto |
| Può aiutare i canali TV di bassa qualità | Si somma agli altri miglioramenti |
| | Non puoi vedere che cosa sta facendo |

Con il Dolby Vision può essere già spento. ✅ Un'analisi di una Hisense U75 ha trovato nel registro di sistema che in Dolby Vision l'immagine con IA è bloccata su spento ([CleanYourTV](https://github.com/Gathin23/cleanyourtv/blob/main/examples/hisense-u75-hengshan/README.md)). È un solo modello; altri possono comportarsi diversamente.

**Prova tu:** nel nostro file *constant-center* il centro non cambia mai e cambia solo il contorno: notte, cielo, erba, neve. Se cambia il centro, sono al lavoro l'AI-PQ o il contrasto dinamico.

💬 Per i film lo teniamo spento. Quel lavoro l'ha già fatto il colorist, scena per scena, sapendo a che cosa serviva ogni scena.

## MEMC: il motion smoothing

**In breve:** è il nome tecnico di quello che le TV vendono come *TruMotion*, *Motionflow* o *Auto Motion Plus*. Sta per *motion estimation, motion compensation*, cioè stima e compensazione del movimento.

**Come funziona.**

1. **Stima:** il chip confronta due immagini, blocco per blocco, e calcola dove si è spostato ognuno.
2. **Compensazione:** costruisce immagini nuove in cui ogni blocco è a una parte del percorso.

Da 24 immagini al secondo ne ottieni 60 o 120, e quasi tutte non sono mai esistite.

**Perché compaiono gli aloni.** Quando una persona passa davanti a un muro, una parte del muro si scopre. Quella parte c'è in una sola delle due immagini, quindi non c'è niente con cui confrontarla, e il movimento viene indovinato male. ✅ È l'origine nota dell'alone intorno a chi si muove ([brevetto US 8,537,283](https://patents.google.com/patent/US8537283), sezione introduttiva). Anche gli oggetti sottili e ripetuti, come le staccionate, lo confondono.

| Punti forti | Punti deboli |
|---|---|
| Sport e panoramiche si seguono meglio | L'"effetto telenovela" nei film |
| Meno stutter sugli schermi veloci come gli OLED | Aloni e strappi intorno a ciò che si muove |
| Meno scie sugli LCD | Ritardo: inadatto ai videogiochi |

**Prova tu:** nei nostri [file del movimento](16-test-files.md#file-del-movimento) un'immagine scorre dietro una staccionata. I bordi rotti intorno ai pali sono il segno del MEMC. Se il file a 24 scorre fluido come quello a 60, è acceso. La panoramica lenta *pan-24* lo mostra ancora meglio: deve avanzare a piccoli passi, tutti uguali.

Perché i film stanno bene a 24 è spiegato in [Fotogrammi e movimento](02-frame-rate-and-motion.md#interpolazione-ed-effetto-telenovela).

## Altri nomi che puoi trovare

| Nome | Che cos'è | Per i film |
|---|---|---|
| **Riduzione del rumore (NR, DNR, MPEG NR)** | Sfoca quello che scambia per rumore | Spenta: toglie grana e dettaglio. [Controllala](16-test-files.md#file-delle-impostazioni) con *noise-reduction-24* |
| **De-contour, smooth gradation** | Nasconde le strisce nei cieli | Spenta, o al minimo |
| **Da SDR a HDR, HDR enhancer, AI-HDR** | Stira il video normale per farlo sembrare HDR | Spenta |
| **Contrasto locale, tone mapping dinamico** | Cambia la luminosità zona per zona o scena per scena | Vedi [Tone mapping HDR](../settings/settings-explained.md#tone-mapping-hdr) |
| **MJC, FRC** | Altri nomi del MEMC | Spento |
| **Black frame insertion (BFI)** | Oscura lo schermo tra un'immagine e l'altra | Spento: l'immagine diventa scura, e [i bordi si sdoppiano](02-frame-rate-and-motion.md#i-metodi-uno-per-uno) |

Su un box, imposta l'uscita in modo che *non* trasformi tutto in HDR o Dolby Vision. I film in SDR devono uscire dal box in SDR ([perché](../settings/settings-explained.md#adattare-fotogrammi-e-intervallo-dinamico)).

<details markdown="1">
<summary>Per esperti: come provare bene una funzione di elaborazione</summary>

- Cambia **una** funzione per volta, con lo stesso file e la stessa modalità immagine. Fotografa ogni risultato con l'esposizione del telefono bloccata.
- La pausa può spegnere l'elaborazione o cambiarla. Giudica mentre il file va.
- L'ingrandimento lo fa il box se la sua uscita è fissa in 4K, la TV se l'uscita segue il file. Per provare quello della TV, imposta il box su 1080p, oppure apri il file da una chiavetta inserita nella TV.
- Un file a 2160p non dovrebbe cambiare per niente con la SR. Se cambia, la funzione aumenta anche la nitidezza.
- Il cerchio con anelli sempre più fini nei file del dettaglio è la parte più severa. Anelli o onde nuovi, che il file a 2160p non ha, sono inventati.
- Una rete neurale non si può descrivere con una curva, e la sua versione cambia con il firmware. Ogni giudizio vale per il giorno in cui è stato dato.

</details>
