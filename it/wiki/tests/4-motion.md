# 4 · Prove del movimento

> Tieni aperta questa pagina mentre guardi i video della cartella `4-motion`. Mostra come TV, box e lettore distribuiscono nel tempo i fotogrammi di un film. Le etichette sono spiegate nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. Apri prima [0.6a](0-start-here.md#t0-6a) e [0.6b](0-start-here.md#t0-6b). Se i passi sono uguali e non troppo fluidi, i film vanno bene, e il resto della cartella è per i curiosi.
2. Qualcosa non va e non sai dire che cosa? Apri [4.8](#t4-8): cinque difetti, uno dopo l'altro. Cerca quello che vedi nei tuoi film.
3. Tieni aperta la schermata informativa della TV, se c'è: dice a quanti Hz arriva il segnale.

| Prova | La domanda |
|---|---|
| Da [4.1](#t4-1) a [4.6](#t4-6) | La TV segue ogni velocità, e inventa fotogrammi? |
| [4.7](#t4-7) | Un film in streaming resta regolare per minuti? |
| [4.8](#t4-8) | Che aspetto ha ogni difetto del movimento? |
| [4.9](#t4-9) | Quanto è nitida un'immagine in movimento? |

Tutti i modi di far stare i fotogrammi di un film in una TV, con un grafico: [Come una TV mostra i 24 fps](../02-frame-rate-and-motion.md#come-una-tv-mostra-i-24-fps).

## Come leggere le sei velocità

![Sopra, una striscia scorre dietro una staccionata con i bordi puliti. Sotto, motion smoothing: i bordi intorno ai pali sono rotti](../../../assets/test-stills/4-2.webp)

I file da 4.1 a 4.6 contengono la stessa scena a 23,976, 24, 25, 30, 50 e 60 fotogrammi al secondo. In tutti, ogni cosa si muove alla stessa velocità: cambia solo il numero di fotogrammi.

| Guarda | Giusto | Sbagliato, e che cosa fare |
|---|---|---|
| **La staccionata** davanti alla striscia in basso | Bordi puliti intorno ai pali | Bordi rotti o tremolanti: la TV inventa fotogrammi, e sbaglia dove una cosa passa dietro un'altra. **Sulla TV:** [motion smoothing](../../settings/settings-explained.md#motion-smoothing) spento per i film |
| **4.2 contro 4.6** | Il 24 è chiaramente meno fluido del 60 | Sembrano uguali: è attivo il motion smoothing |
| **Le caselle** sotto l'immagine | Si accendono una dopo l'altra, ognuna per lo stesso tempo. Per vederlo, riprendile al rallentatore con un telefono | Una viene saltata: un fotogramma perso. Una resta accesa di più: [judder](../02-frame-rate-and-motion.md#judder-e-stutter) |
| **La schermata informativa della TV** | Segue il file: 24, 50 o 60 Hz | Sempre 60: attiva [l'adattamento della frequenza](../../settings/settings-explained.md#adattamento-di-frequenza-e-intervallo-dinamico), sul box e nel lettore |
| ***LOST FRAMES*** in 4.6 | Non riesci a leggerla | La leggi: vedi [4.6](#t4-6) |

**Il motion smoothing non è sempre un male.** Per lo sport piace a molti. Ai film dà l'aspetto di una diretta TV ([perché](../02-frame-rate-and-motion.md#interpolazione-ed-effetto-telenovela)).

<details markdown="1">
<summary>Per esperti: come sono fatti</summary>

1080p, H.264. Tutto si muove a 600 pixel al secondo, un numero intero di pixel per fotogramma a ogni velocità (25 a 24 al secondo, 10 a 60). Nessuna sfocatura di movimento, così ogni singolo fotogramma è nitido e una ripresa al rallentatore lo mostra bene. Per questo il 24 sembra più duro di un film vero: per l'aspetto del cinema usa 0.6a.

</details>

<a id="t4-1"></a>

## 4.1 · 23,976 fotogrammi al secondo

**File:** [01-motion-23.976](../../../assets/test-pack/4-motion/01-motion-23.976.mp4) · 40 secondi

**Dove lo incontri.** Molti film in streaming e su disco: 24.000 fotogrammi in 1.001 secondi, una vecchia abitudine della TV americana. La TV dovrebbe mostrare 23,976 o 24 Hz. Per la prova lunga vedi [4.7](#t4-7).

<a id="t4-2"></a>

## 4.2 · 24 fotogrammi al secondo

**File:** [02-motion-24](../../../assets/test-pack/4-motion/02-motion-24.mp4) · 2 minuti

**Dove lo incontri.** È la velocità del cinema. Usa questo per giudicare la staccionata, e confrontalo con [4.6](#t4-6). **Se i due sembrano uguali,** è attivo il motion smoothing.

<a id="t4-3"></a>

## 4.3 · 25 fotogrammi al secondo

**File:** [03-motion-25](../../../assets/test-pack/4-motion/03-motion-25.mp4) · 40 secondi

**Dove lo incontri.** Serie europee, e film sulla TV europea, che spesso vanno più veloci del 4 %. La TV dovrebbe mostrare 50 Hz. **Se mostra 60,** i passi sono diversi fra loro: [0.6b](0-start-here.md#t0-6b).

<a id="t4-4"></a>

## 4.4 · 30 fotogrammi al secondo

**File:** [04-motion-30](../../../assets/test-pack/4-motion/04-motion-30.mp4) · 40 secondi

**Dove lo incontri.** Video sul web e dei telefoni. 60 Hz vanno bene: ogni fotogramma viene mostrato due volte, in modo regolare.

<a id="t4-5"></a>

## 4.5 · 50 fotogrammi al secondo

**File:** [05-motion-50](../../../assets/test-pack/4-motion/05-motion-50.mp4) · 40 secondi

**Dove lo incontri.** Sport e programmi in diretta in Europa. La TV dovrebbe mostrare 50 Hz. **Se mostra 60,** un fotogramma su cinque viene mostrato due volte, e il movimento trema un po'.

<a id="t4-6"></a>

## 4.6 · 60 fotogrammi al secondo

**File:** [06-motion-60](../../../assets/test-pack/4-motion/06-motion-60.mp4) · 40 secondi

**Dove lo incontri.** Giochi, sport sul web, alcuni video dei telefoni. È l'esempio di un movimento davvero fluido.

**Se leggi *LOST FRAMES*** nel riquadro in alto, il lettore o l'uscita perde fotogrammi: uscita a 60 Hz **sul box**, altre app chiuse, file copiato nella sua memoria. Come funziona la scritta è spiegato in [3.6](3-codecs.md#t3-6).

<a id="t4-7"></a>

## 4.7 · Movimento dei film, 23,976 fotogrammi al secondo

**File:** [07-pan-23.976-long](../../../assets/test-pack/4-motion/07-pan-23.976-long.mp4) · 3 minuti · riguarda box e lettore

![La strada al tramonto della prova 0.6a](../../../assets/test-stills/4-7.webp)

**La domanda.** La strada di 0.6a alla velocità di molti film in streaming, per tre minuti. Resta regolare a lungo?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Piccoli passi, tutti uguali** | Giusto |
| **Un solo scatto ogni 40 secondi** circa | Il box manda 24,000 Hz invece di 23,976: un fotogramma viene mostrato due volte ogni 41,7 secondi. È innocuo: non cambiare niente |
| **Due scatti al secondo** | Il box manda 50 Hz. Adattamento della frequenza, **sul box** e **nel lettore** |
| **Passi sempre diversi** | Il box manda 60 Hz: stesso rimedio |
| **Salti a caso** | Si perdono fotogrammi: copia il file nella memoria del box e chiudi le altre app |

**Perché conta.** Uno scatto isolato in un film ti fa cercare un difetto per giorni. Questo file ti dice se è l'arrotondamento, che è innocuo, o qualcosa da correggere. I numeri: [i metodi](../02-frame-rate-and-motion.md#i-metodi).

<a id="t4-8"></a>

## 4.8 · Cinque difetti del movimento

**File:** [08-faults-60](../../../assets/test-pack/4-motion/08-faults-60.mp4) · 2 minuti e 30 secondi, 30 per ogni difetto

![Un lampione, ingrandito. Sopra, un palo solo e nitido. Sotto, il difetto 4: due fotogrammi fusi, e il palo è doppio](../../../assets/test-stills/4-8.webp)

*Il difetto 4, ingrandito: sopra un fotogramma normale, sotto due fotogrammi in uno.*

**Questa non è una prova da superare.** È una raccolta di esempi. Guarda [0.6a](0-start-here.md#t0-6a), poi questo. Il difetto uguale a quello che hai visto in 0.6a è il tuo, e lo schermo dice che cosa cambiare.

| Difetto | Che cosa vedi | Da dove viene | Che cosa fare |
|---|---|---|---|
| **1. Passi diversi** (*uneven steps*) | Un passo lungo, uno corto, e così via | 24 fotogrammi in 60 Hz: 3 aggiornamenti dello schermo, poi 2 | Adattamento della frequenza, sul box e nel lettore. Sulla TV, *Real Cinema* (*Cinema reale* sulle LG del 2020) o *Modalità Film* |
| **2. 25 in 60 Hz** | Un piccolo strappo cinque volte al secondo | 25 fotogrammi in 60 Hz: 3, 2, 3, 2, 2 | Lo stesso, o 50 Hz a mano |
| **3. Interpolato** (*smoothed*) | Fluido come una diretta TV | La TV inventa fino a 48 dei 60 fotogrammi al secondo | Motion smoothing spento, sulla TV |
| **4. Due fotogrammi in uno** (*two pictures in one*) | I bordi verticali sembrano doppi | Il lettore fonde fotogrammi vicini | Adattamento della frequenza; un altro lettore |
| **5. Fotogrammi persi** (*lost pictures*) | Regolare, con un salto una volta al secondo | Il box o la chiavetta è troppo lento | File nella memoria del box; riavvialo |

**I primi due qui sembrano regolari?** Allora la tua TV riconosce lo schema e lo ripara. Bene: per il difetto 1 lo fanno molte TV. Per il difetto 2, nessuna delle TV provate da RTINGS ci è riuscita del tutto ([dettagli](../02-frame-rate-and-motion.md#judder-e-stutter)).

⚠️ Aprilo con la TV a 60 Hz e il motion smoothing spento. A 50 Hz il file perde fotogrammi per conto suo, e gli esempi non sono più veri.

Come si chiama ogni difetto, e perché nasce: [Judder e stutter](../02-frame-rate-and-motion.md#judder-e-stutter).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Tutti e cinque sono disegnati in un file a 60 Hz, così non dipendono dal box. Misurato nel file finito: nel difetto 1 le immagini restano 3 e 2 fotogrammi; 3, 2, 3, 2 e 2 nel difetto 2; il terzo si muove a ogni fotogramma; l'ultimo salta di due passi una volta al secondo. Il difetto 4 fonde due immagini vicine, ognuna con un peso che dipende da quanto è vicina nel tempo.

</details>

<a id="t4-9"></a>

## 4.9 · Nitidezza in movimento

**File:** [09-sharp-motion-60](../../../assets/test-pack/4-motion/09-sharp-motion-60.mp4) · 1 minuto e 4 secondi · riguarda la TV

![Quattro righe con la scritta Cinema 123, che si muovono a 0, 300, 600 e 960 pixel al secondo](../../../assets/test-stills/4-9.webp)

**La domanda.** Segui le parole con gli occhi. Fino a quale velocità riesci a leggerle?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **La riga a 300 pixel al secondo si legge** | Giusto |
| **600 e 960 sono sfocate** | Normale su quasi tutte le TV: l'occhio si muove mentre ogni fotogramma sta fermo, e così lo vede sfocato. Gli OLED vanno un po' meglio, perché i loro pixel cambiano più in fretta |
| **Una scia dietro le lettere** | Pixel lenti, tipici dei pannelli VA al buio ([movimento](../09-tv-panels.md#movimento)) |
| **Più nitide con *LED Motion Clear*, *Clear Motion* o *OLED Motion*** | La TV inserisce del nero fra un fotogramma e l'altro. Il prezzo: meno luce e, per alcuni, sfarfallio |
| **Nel menu non c'è nessuna funzione simile** | Niente da impostare: la sfocatura dipende dal pannello |

**Per i film tieni spenta quella funzione.** A 24 fotogrammi al secondo i bordi diventano doppi. Per lo sport e i giochi può valerne la pena.

⚠️ La TV deve ricevere 60 Hz, e il motion smoothing deve essere spento, altrimenti misuri quello.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

1080p, 60 fotogrammi al secondo, passi da 0, 5, 10 e 16 pixel. Su uno schermo che tiene ogni immagine per un sessantesimo di secondo, la sfocatura è larga quanto il passo.

</details>

**Avanti:** [cartella 5, upscaling](5-processing.md).
