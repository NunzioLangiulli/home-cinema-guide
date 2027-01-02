# 1 · Nero, bianco e nitidezza

> Tieni aperta questa pagina mentre guardi i video della cartella `1-basics`: nero, bianco, nitidezza, grigi e proporzioni. Misurano con più precisione dei [dieci passi](0-start-here.md). Le etichette sono spiegate nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. Fai prima i [dieci passi](0-start-here.md). Se andavano tutti bene, puoi saltare questa cartella.
2. Scegli la **modalità immagine che usi per i film**, e metti la stanza come quando guardi un film.
3. Apri i file in ordine: 1.1, 1.2 e 1.3 servono a regolare, 1.4 e 1.5 a controllare il risultato.

| Prova | La domanda |
|---|---|
| [1.1](#t1-1) | Da quale percentuale cominci a vedere le ombre? |
| [1.2](#t1-2) | Fino a quale percentuale distingui le barre dal bianco? |
| [1.3](#t1-3) | Ci sono aloni intorno ai bordi? L'immagine è tagliata? |
| [1.4](#t1-4) | Ci sono tutti i grigi, e sono grigi davvero? |
| [1.5](#t1-5) | Un cerchio è rotondo? |

**Puoi fidarti di quello che vedi?** Quattro controlli:

- La modalità immagine è la stessa dei film. Il lettore può usarne una sua.
- In 1.3, la riga bianca esterna si vede su tutti e quattro i lati.
- In 1.3, le righe da 1 pixel sono righe separate e non un grigio uniforme.
- In 1.1, le barre −2 e −1 compaiono quando alzi molto il livello del nero. Se non compaiono mai, è il lettore che le taglia: usa la barra del 2 %.

Queste immagini di prova sono fatte per i video normali (SDR) e non fanno passare la TV all'HDR. Le trovi anche [da sole](../08-calibration.md#immagini-di-prova-per-nero-e-nitidezza), come video e come immagini, e [nel browser della TV](https://nunziolangiulli.github.io/home-cinema-guide/tv/).

<a id="t1-1"></a>

## 1.1 · Livello del nero

**File:** [01-black-level](../../../assets/patterns/1-black-level.mp4) · 3 minuti · riguarda lettore e TV

![Tre versioni dell'immagine di prova: troppo basso, si perdono le barre fino al 3 per cento; giusto, mancano solo le barre sotto il nero; troppo alto, il nero è grigio e si vedono tutte](../../assets/charts/black-level.svg)

**La domanda.** Sette barre, da −2 a 5 %. Qual è la prima che vedi?

| Che cosa vedi, al buio | Che cosa vuol dire, e che cosa fare |
|---|---|
| **2 %** e tutte le barre alla sua destra | Giusto |
| Anche **1 %** | Ottimo: è il primo gradino sopra il nero |
| **Manca il 2 %, il 3 % c'è** | Quasi giusto. **Sulla TV:** alza il livello del nero uno scatto alla volta finché compare il 2 %. [0.4](0-start-here.md#t0-4) è il controllo approssimativo: se i due risultati sono diversi, vale questo |
| **−2 o −1** | Il nero è troppo alto. **Sulla TV:** abbassa il livello del nero finché non compaiono più |
| **Niente sotto il 4 o il 5 %** | Troppo basso. **Sulla TV:** alzalo finché compare il 2 % |
| **Niente fino al 5 %**, anche dopo averlo alzato | L'intervallo di livelli del segnale (*range*) è sbagliato: [livello del nero HDMI](../../settings/settings-explained.md#livello-del-nero-hdmi-range) su *Auto* |

**Il procedimento.** Alza il livello del nero finché vedi −2 e −1. Abbassalo finché tutte e due non compaiono più. Controlla che il 2 % ci sia ancora. I nomi di questo comando, marca per marca, sono in [0.4](0-start-here.md#t0-4).

**Perché le barre lampeggiano.** Si spengono tutte per un secondo ogni quattro: una barra debole si nota molto meglio quando compare e scompare.

**Perché conta.** Vedi [Luminosità](../../settings/settings-explained.md#luminosità-livello-del-nero). Le ombre di una scena notturna stanno fra l'1 e il 5 %.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Codici 12, 14, 18, 20, 23, 25 e 27, con il nero a 16. I codici 12, 16 e 20 sono quelli del segnale PLUGE di [ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf), tabella 2; i gradini più fini sono nostri. HEVC, 8 bit, 4K. I bordi delle barre coincidono con i blocchi del codec, così vengono esatti. Abbiamo controllato i codici nel file finito.

</details>

<a id="t1-2"></a>

## 1.2 · Livello del bianco

**File:** [02-white-level](../../../assets/patterns/2-white-level.mp4) · 3 minuti · riguarda lettore e TV

**La domanda.** Cinque barre in un riquadro bianco, dal 95 al 99 %. Fino a quale riesci a vedere?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Tutte le barre fino al 98 %** | Giusto |
| Anche il **99 %** | Ottimo: poche TV lo mostrano chiaramente |
| **Manca il 98 % o il 97 %** | La TV taglia il bianco. **Sulla TV:** abbassa il [Contrasto](../../settings/settings-explained.md#contrasto) finché torna |
| **Mancano tutte** | L'intervallo di livelli del segnale (*range*) è sbagliato, o è attivo il *Contrasto dinamico*. Prima il [livello del nero HDMI](../../settings/settings-explained.md#livello-del-nero-hdmi-range), poi i [miglioramenti dell'immagine](../../settings/settings-explained.md#miglioramenti-dellimmagine) |
| **Il bianco ha un colore**, rosa o azzurro | È la temperatura colore, o un canale che si satura: abbassa un po' il *Contrasto* e guarda [1.4](#t1-4) |

**Perché conta.** Nuvole, neve, un abito da sposa: il loro dettaglio sta in questi ultimi gradini. [0.5](0-start-here.md#t0-5) fa la stessa domanda in modo più semplice.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Codici 224, 226, 228, 231 e 233 su un bianco di 235. Intorno al riquadro c'è il nero, così la TV ha nell'immagine tutti e due gli estremi. Le barre lampeggiano come in 1.1.

</details>

<a id="t1-3"></a>

## 1.3 · Nitidezza e bordi

**File:** [03-sharpness](../../../assets/patterns/3-sharpness.mp4) · 3 minuti · riguarda lettore e TV

**La domanda.** La TV disegna contorni che nel film non ci sono? E taglia i bordi?

**Avvicinati:** giudica le righe da 1 pixel da circa mezzo metro. Su una TV 4K da 43 pollici un pixel è un quarto di millimetro, e dal divano anche una TV perfetta mostra un grigio uniforme.

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Bordi puliti**, e le righe da 1 pixel sono separate | Giusto |
| **Contorni chiari o scuri** intorno a quadrati, cerchi e righe | Li aggiunge la *Nitidezza*. **Sulla TV:** abbassa la [Nitidezza](../../settings/settings-explained.md#nitidezza) finché spariscono |
| **Le righe da 1 pixel diventano un grigio uniforme**, viste da vicino | *Nitidezza* troppo bassa, o immagine ridimensionata. Alzala un po'; se non cambia niente, apri [0.3](0-start-here.md#t0-3) |
| **Manca la riga bianca esterna** su uno o più lati | La TV ingrandisce l'immagine. **Sulla TV:** formato su *Adatta allo schermo* (LG, *Just Scan*), *16:9 standard* (Samsung) o *Originale* ([overscan](../../settings/settings-explained.md#overscan-e-formato)) |

**Quanto viene tagliato?** Te lo dicono le cornici sottili: stanno all'1, al 2,5 e al 5 % dal bordo. La prima che vedi ti dice quanto perdi.

**Zero non è sempre neutro.** Su alcune TV il punto neutro della *Nitidezza* è 0, su altre 10 o 50: decide l'immagine di prova, non il numero.

**Perché conta.** Per cinque minuti un contorno sembra nitidezza. Dopo due ore di film sembra un cartone animato. E copre il dettaglio vero.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Righe da 1, 2 e 3 pixel, verticali e orizzontali, al 25 e al 75 % su un grigio del 50 %: non bianche e nere, perché un alone ha bisogno di spazio per vedersi da tutte e due le parti. Quadrati, cerchi e righe singole da 1 a 16 pixel rendono i contorni facili da trovare.

</details>

<a id="t1-4"></a>

## 1.4 · Gradini di grigio

**File:** [04-gray-steps](../../../assets/patterns/4-gray-steps.mp4) · 3 minuti · riguarda tutto insieme

**La domanda.** Dal nero al bianco: ci sono tutti i gradini, e sono grigi?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Undici gradini diversi, tutti grigi** | Giusto. Il primo, lo 0, è nero come lo sfondo: lo trovi solo dal numero |
| **Due gradini uguali** all'estremo scuro o a quello chiaro | Livello del nero o *Contrasto*: torna a [1.1](#t1-1) e [1.2](#t1-2) |
| **Tutti i gradini azzurrini** | Temperatura colore troppo fredda. **Sulla TV:** *Caldo*, *Caldo 2* o *Caldo 50* ([temperatura colore](../../settings/settings-explained.md#temperatura-colore)) |
| **Qualche gradino rosa o verde** | Il bilanciamento del bianco si sposta. Piccole differenze sono normali; per quelle grandi serve una [calibrazione](../08-calibration.md) |
| **Gradini finissimi** nella sfumatura scura | Normale: questo file ha 8 bit |
| **Salti larghi o strisce** nelle sfumature | L'elaborazione della TV. Spegni il *Contrasto dinamico* e gli altri [miglioramenti](../../settings/settings-explained.md#miglioramenti-dellimmagine) |

**L'occhio si abitua a una dominante** in pochi minuti, e poi la vede bianca. Confronta con un foglio bianco alla luce del giorno, o guarda altrove per un momento. [Perché l'occhio non sa giudicare il bianco](../03-color.md#perché-locchio-non-sa-giudicare-il-bianco).

**La sfumatura in basso** arriva solo al 25 %. Segna dove cominci a vedere luce, poi accendi e spegni i miglioramenti dell'immagine: se il punto si sposta, vuol dire che modificano le ombre.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Gradini del 10 %. Le sfumature contengono tutti i codici a 8 bit da 16 a 235, e da 16 a 71: nessuno viene saltato, quindi ogni salto che vedi nasce lungo la strada.

</details>

<a id="t1-5"></a>

## 1.5 · Proporzioni

**File:** [05-shape](../../../assets/patterns/5-shape.mp4) · 3 minuti · riguarda lettore e TV

**La domanda.** L'immagine è deformata?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Un cerchio rotondo** | Giusto |
| **Un uovo**, più largo che alto | L'immagine è stirata. **Sulla TV:** formato su *Originale*, *16:9* o *Adatta allo schermo*. Controlla anche il lettore: può avere uno zoom suo |
| **Mancano le righe con scritto 1.85:1**, in alto e in basso | L'immagine è ingrandita: vedi [1.3](#t1-3) |

**Se hai un dubbio,** misura il cerchio con un metro: altezza e larghezza devono essere uguali.

**Che cosa mostrano le righe.** Segnano dove finisce l'immagine di un film: 2,39:1 per quasi tutti i film panoramici, 1,85:1 per molti altri, 4:3 per quelli vecchi. Fuori ci sono le bande nere, ed è giusto che ci siano: [Formati e bande nere](../05-aspect-ratios.md).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Un cerchio di 1.440 pixel di diametro su una griglia da 240, con il centro sull'angolo fra quattro pixel. Le forme misurano 3.840 × 2.076 (1,85:1), 3.840 × 1.606 (2,39:1) e 2.880 × 2.160 (4:3) pixel.

</details>

**Avanti:** [cartella 2, HDR](2-hdr.md).
