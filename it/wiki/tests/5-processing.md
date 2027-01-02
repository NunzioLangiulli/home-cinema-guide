# 5 · Prove di elaborazione

> Tieni aperta questa pagina mentre guardi i video della cartella `5-processing`: lo stesso disegno in quattro dimensioni. Mostra che cosa aggiunge la TV o il box quando ingrandisce un'immagine. Le etichette sono spiegate nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. **Non partire dal primo file: apri prima [5.4](#t5-4)** e impara come dev'essere il disegno. È l'originale, in 4K.
2. Apri [5.3](#t5-3), in HD, con *Super Resolution* (*Ottima risoluzione* sulle LG del 2020), *AI-SR* o *upscaling IA* **spento**, poi **acceso** (sulla TV o sul box, secondo [chi ingrandisce](#come-leggere-il-disegno)).
3. Tieni l'impostazione che dà l'immagine più simile a 5.4. Non quella che sembra più nitida.
4. Sei curioso? Fai lo stesso con 5.2 e 5.1, le dimensioni dei canali HD e dei DVD.

| Prova | La domanda |
|---|---|
| [5.1](#t5-1) | Che cosa diventa un'immagine piccola come quella di un DVD? |
| [5.2](#t5-2) | E quella di un canale HD a 720p? |
| [5.3](#t5-3) | E quella di un Blu-ray o di un film HD in streaming? |
| [5.4](#t5-4) | Com'è l'originale? |

## Come leggere il disegno

![Sopra, l'originale: cerchi sottili, una stella con raggi sottili e scritte piccole. Sotto, lo stesso disegno a 540 righe, ingrandito: le parti più fini sono sparite](../../../assets/test-stills/5-1.webp)

*Sopra: l'originale, 5.4. Sotto: la versione più piccola, 5.1, semplicemente ingrandita. Quello che manca si è perso quando il file è stato creato, e non è un difetto della tua TV.*

| Guarda | Bene | Male, e che cosa fare |
|---|---|---|
| **Le scritte piccole** | Più nitide che con la funzione spenta | Lettere con un contorno, o attaccate fra loro: abbassa la funzione di un livello |
| **I cerchi** a sinistra | Sfumano nel grigio verso il bordo | Cerchi, archi o croci che in 5.4 non ci sono: sono inventati |
| **La stella**, vicino al centro | I raggi si sciolgono nel grigio | Nodi e riccioli: inventati |
| **Le righe inclinate** | Lisce | Piccoli gradini, come una scala: ingrandimento scadente. Qui la funzione può aiutare davvero |
| **Ogni bordo** | Nessun contorno | Contorni chiari o scuri: abbassa *Super Resolution*, poi la *Nitidezza* |

**Chi ingrandisce?** Con il box a 2160p, **il box**. Con le app della TV, o con un box che manda le dimensioni originali, **la TV**. Prova tutti e due e tieni il migliore: [TV o box](../../settings/tv-or-box.md).

**Perché conta.** Nessun metodo può riportare quello che il file non contiene: può solo indovinare ([Upscaling](../14-picture-processing.md#upscaling)). Se indovina bene, aiuta un vecchio film. Se esagera, trasforma la grana in sabbia e disegna volti che non c'erano. Per i film di buona qualità è più sicuro tenere la funzione spenta o bassa. 💬 Di più: [Super risoluzione e AI-SR](../14-picture-processing.md#super-risoluzione-e-ai-sr).

<details markdown="1">
<summary>Per esperti: come sono fatti</summary>

Un solo disegno in 4K, rimpicciolito con un buon filtro (Lanczos) e salvato a 960 × 540, 1.280 × 720, 1.920 × 1.080 e 3.840 × 2.160, in H.264 di altissima qualità. I cerchi sono una zone plate che al bordo arriva a righe larghe un pixel. La stella ha 36 coppie di raggi. Quindi ogni dettaglio che manca nelle versioni piccole si è perso rimpicciolendo, e tutto ciò che è nuovo sul tuo schermo è stato aggiunto ingrandendo.

</details>

<a id="t5-1"></a>

## 5.1 · Dettaglio, 540p

**File:** [01-detail-540p](../../../assets/test-pack/5-processing/01-detail-540p.mp4) · 1 minuto e 30 secondi

**Che cosa rappresenta.** Un DVD, o lo streaming su una linea lenta. Un pixel deve diventarne sedici. Qui la funzione fa la differenza più grande, nel bene e nel male: le lettere migliorano, e le righe inventate si trovano facilmente.

<a id="t5-2"></a>

## 5.2 · Dettaglio, 720p

**File:** [02-detail-720p](../../../assets/test-pack/5-processing/02-detail-720p.mp4) · 1 minuto e 30 secondi

**Che cosa rappresenta.** Molti canali HD. Un pixel ne diventa nove.

<a id="t5-3"></a>

## 5.3 · Dettaglio, 1080p

**File:** [03-detail-1080p](../../../assets/test-pack/5-processing/03-detail-1080p.mp4) · 1 minuto e 30 secondi

**Che cosa rappresenta.** Blu-ray e streaming in HD, il caso che incontrerai più spesso. Un pixel ne diventa quattro. **Se hai tempo per un file solo, apri questo,** poi 5.4. La differenza fra spento e acceso è piccola: se dal divano non la vedi, lascia spento.

<a id="t5-4"></a>

## 5.4 · Dettaglio, 2160p

**File:** [04-detail-2160p](../../../assets/test-pack/5-processing/04-detail-2160p.mp4) · 1 minuto e 30 secondi

**Che cosa rappresenta.** La verità, pixel per pixel. Non c'è niente da ingrandire. **Se vedi contorni anche qui,** vengono dalla *Nitidezza*: abbassala, con [1.3](1-basics.md#t1-3). Se i cerchi più fini sembrano grigi anche da mezzo metro, qualcosa ridimensiona l'immagine: [0.3](0-start-here.md#t0-3).

**Avanti:** [cartella 6, audio](6-sound.md).
