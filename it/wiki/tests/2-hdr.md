# 2 · Prove HDR

> Tieni aperta questa pagina mentre guardi i video della cartella `2-hdr`. Ti dice quali formati HDR funzionano davvero, e come li tratta la tua TV. Le etichette sono spiegate nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. Apri prima [0.2](0-start-here.md#t0-2): deve dire *HDR ON*. Se non lo dice, risolvi quello prima di andare avanti.
2. Abbassa le luci, e scegli la modalità per i film **in HDR**: la TV tiene le sue impostazioni a parte.
3. Apri solo i formati che la tua TV dovrebbe avere. Uno che non ha qui fallirà, ed è normale.

| Prova | La domanda |
|---|---|
| [2.1](#t2-1) | Quanto scuro e quanto luminoso può andare la tua TV? |
| [2.2](#t2-2) | Arrivano 10 bit, o solo 8? |
| [2.3](#t2-3) · [2.4](#t2-4) | La tua TV legge l'etichetta dell'HDR10? |
| [2.5](#t2-5) · [2.6](#t2-6) | L'HDR10+ funziona davvero? |
| [2.7](#t2-7) · [2.8](#t2-8) | Il Dolby Vision funziona davvero? |
| [2.9](#t2-9) | Funziona il Dolby Vision dello streaming? |
| [2.10](#t2-10) | Funziona l'HDR dei canali TV? |

## HDR o HDR10

Tanti nomi, ma un'idea sola: più luce e più colori di un video normale.

| Nome | Che cos'è | Che cosa scrive la TV |
|---|---|---|
| **HDR** | Il nome di tutta la famiglia | *HDR* |
| **HDR10** | Il formato base. Ce l'hanno tutte le TV HDR, ed è la base dell'HDR10+ e di alcuni tipi di Dolby Vision | Quasi sempre solo *HDR* |
| **HDR10+** | HDR10, più istruzioni per ogni scena (i *metadati*), che qui chiamiamo appunti. Non c'è sulle TV LG e Sony | *HDR10+* |
| **Dolby Vision** | Un altro formato con appunti per ogni scena. Non c'è sulle TV Samsung | *Dolby Vision* |
| **HLG** | L'HDR dei canali TV | *HLG* o *HDR* |

**Quindi non esiste un "HDR normale" sotto l'HDR10.** Se 0.2 dice *HDR ON*, l'HDR10 funziona. Se dice *NOT HDR*, non stai vedendo HDR di nessun tipo, ma un film in HDR mostrato con le regole dei video normali.

**E il 10?** Indica 10 bit per ogni colore, invece di 8. La curva dell'HDR e i 10 bit sono due cose separate: l'HDR può essere attivo anche se arrivano solo 8 bit. Per quello c'è una prova a parte, [2.2](#t2-2).

Storia e confronto: [Formati HDR](../12-hdr-formats.md). Che cosa aggiunge l'HDR: [HDR](../04-hdr.md).

**Il logo non è una prova.** Mostra che la TV ha riconosciuto l'etichetta del file. Le scritte nascoste in 2.5, 2.7 e 2.9 compaiono solo se gli appunti vengono usati davvero. In 0.2 servono tutte e due le cose: *HDR ON* e il logo.

<a id="t2-1"></a>

## 2.1 · HDR10: ombre e alte luci

**File:** [01-hdr10-levels](../../../assets/test-pack/2-hdr/01-hdr10-levels.mp4) · 2 minuti · riguarda la TV

![Quadrati scuri da 0,05 a 10 nit, una striscia chiara con barre più scure da 200 a 3000 nit, una sfumatura di grigio e riquadri rossi, verdi e blu](../../../assets/test-stills/2-1.webp)

**La domanda.** Nell'HDR ogni segnale corrisponde a una quantità di luce precisa, in [nit](../00-glossary.md). Qual è la luce più debole che la tua TV mostra, e quale la più forte?

| Che cosa vedi, al buio | Che cosa vuol dire, e che cosa fare |
|---|---|
| **I quadrati scuri da 0,5 in su** | Giusto per un LCD |
| **Quelli da 0,05 o 0,1 in su** | Ottimo: tipico di un OLED |
| **Quelli da 1 in su** | Comune su un LCD, che ha il nero un po' grigio: niente da correggere |
| **Niente sotto 2 o 5** | Neri chiusi. **Sulla TV:** livello del nero della modalità HDR al valore di partenza, *Contrasto dinamico* spento |
| **Barre che si confondono con la striscia chiara** | La tua TV si ferma lì: se 600 si vede e 800 no, taglia le alte luci sopra circa 600-800 nit. È normale su una TV non molto luminosa |
| **Tutte le barre fino a 3.000** | La TV comprime le alte luci invece di tagliarle ([tone mapping](../04-hdr.md#tone-mapping)). Non vuol dire che arrivi a 3.000 nit |
| **Ombre e luci che cambiano da sole** mentre guardi | È attiva la *Mappatura dinamica dei toni* o il *Contrasto dinamico* |

**La sfumatura di grigio** si schiarisce da sinistra a destra, senza strisce. Dove smette di schiarirsi, la tua TV è al suo limite.

**I tre gruppi di colori.** Ognuno ha tre riquadri: il rosso, il verde e il blu dei video normali (BT.709), del cinema (P3) e di tutta la gamma dell'HDR (BT.2020). Se P3 e BT.2020 sembrano uguali, la tua TV si ferma al P3, come quasi tutte. Se sembrano uguali anche BT.709 e P3, la [gamma di colori](../03-color.md#gamut) è piccola, o la voce *Gamma colore* non è su *Auto*.

**Per migliorare** c'è poco da impostare: il picco di luminosità dipende dal pannello. Usa la modalità per i film, il *Local dimming* [come in 0.9](0-start-here.md#t0-9) e poca luce nella stanza. Le impostazioni: [Tone mapping HDR](../../settings/settings-explained.md#tone-mapping-hdr).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

PQ, BT.2020, limited range. Quadrati a 0,05, 0,1, 0,2, 0,5, 1, 2, 5 e 10 nit. Barre a 200, 400, 600, 800, 1.000, 1.500, 2.000 e 3.000 nit su una striscia da 4.000, che copre il 2 % dell'immagine. Sfumatura da 0 a 1.000 nit. Colori al livello che darebbe 120 nit per il bianco: rosso, verde e blu da soli sono più scuri. L'etichetta dichiara un monitor da studio da 4.000 nit: una TV che la legge deve adattare le alte luci.

</details>

<a id="t2-2"></a>

## 2.2 · HDR10: 10 bit o 8 bit

**File:** [02-hdr10-bits](../../../assets/test-pack/2-hdr/02-hdr10-bits.mp4) · 2 minuti · riguarda box, cavo e TV

![Sopra, arrivano 10 bit: una striscia liscia sopra una a gradini, e 10 BITS scritto due volte. Sotto, solo 8 bit: gradini in tutte e due le strisce, e 10 BITS una volta sola. Disegnato con più contrasto che su una TV](../../../assets/test-stills/2-2.webp)

*Disegnato con più contrasto che su una TV: lì i gradini e le scritte sono molto più deboli.*

**La domanda.** Ogni colore di un film in HDR ha 1.024 livelli, che richiedono 10 bit. Arrivano tutti sullo schermo, o solo i 256 livelli degli 8 bit?

La **striscia in alto** è una sfumatura lenta a 10 bit. La **striscia in basso** è la stessa sfumatura come appare con 8: il tuo esempio di che cosa non va.

| Che cosa vedi, al buio | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Liscia sopra, gradini sotto**, e *10 BITS* due volte | Giusto. Arrivano tutti i 10 bit. Gradini finissimi sopra sono normali: i 10 bit sono al limite di quello che l'occhio vede |
| **Gli stessi gradini in tutte e due**, e *10 BITS* una volta sola | Arrivano solo 8 bit. **Sul box:** formato colore su *Automatico*, o uno a 10 bit. **Sulla TV:** [formato HDMI avanzato](../../settings/settings-explained.md#formato-hdmi-avanzato) attivo. **Nel lettore:** VLC può decodificare con il processore, senza il chip video: provane un altro |
| **Gli stessi gradini in tutte e due**, ma *10 BITS* due volte | Con un computer o una console: probabilmente 8 bit in RGB full range. **Lì** imposta l'uscita a 10 bit, YCbCr o *limited*. Altrimenti i gradini li crea l'elaborazione della TV: spegni i [miglioramenti dell'immagine](../../settings/settings-explained.md#miglioramenti-dellimmagine) |
| **Lisce tutte e due**, e *10 BITS* due volte | Va bene: una funzione della TV (*Gradazione cromatica*, *Smooth Gradation*) ammorbidisce i gradini |
| **Lisce tutte e due**, e *10 BITS* una volta o mai | Nessuna risposta: una funzione che ammorbidisce i gradini può cancellare anche le scritte deboli. Spegnila (*Gradazione cromatica*, *Riduzione rumore*) e riguarda |
| **Non riesci a leggere le scritte** | Sono debolissime, e una stanza luminosa le nasconde. Giudica le strisce |

**Perché conta.** Con 8 bit, cieli, nebbia e tramonti in HDR mostrano strisce invece di una sfumatura: [banding](../01-image-pipeline.md#banding). L'HDR non lo perdi, e una scena ricca di dettagli resta uguale. Quindi questo difetto pesa meno del *NOT HDR* di 0.2.

**Per migliorare,** apri il file con il lettore interno della TV. Se lì arrivano 10 bit, la causa è il box o il collegamento HDMI. Un segnale 4K a 60 Hz con il colore completo a 10 bit non entra in tutti i collegamenti, e alcuni box allora scelgono 8 bit: aiuta *Adatta alla frequenza fotogrammi dei contenuti*, perché 24 Hz occupano meno spazio ([cavo e porta](../../settings/players.md#cavo-e-porta-hdmi)).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

- **Le strisce** vanno dal codice 420 al 520 su 1.023, circa da 35 a 113 nit. Sopra, ogni gradino è di un codice, l'1,2 % della luce: circa il limite di quello che l'occhio vede. Sotto, i due bit più bassi sono tolti: i gradini sono di quattro codici, quasi il 5 %.
- **Le scritte** sono più chiare del loro sfondo di 3 codici: 448 e 451 a sinistra, 446 e 449 a destra. Chi *taglia* a 8 bit rende uguale la coppia di sinistra e più forte quella di destra. Chi *arrotonda* fa il contrario. Quindi con 8 bit in limited range, il più comune per i video, una delle due sparisce sempre. In RGB full range possono restare tutte e due, e contano solo le strisce.
- Alcuni box e alcune TV aggiungono un rumore fine (dithering) quando passano a 8 bit: allora gradini e scritte possono restare, e la perdita non si vede più. Anche il pannello può avere 8 bit più dithering. La prova misura quello che vedi.
- HEVC Main 10, salvato senza perdita.

</details>

<a id="t2-3"></a>

## 2.3 · HDR10: etichetta da 1.000 nit

**File:** [03-hdr10-says-1000-nits](../../../assets/test-pack/2-hdr/03-hdr10-says-1000-nits.mp4) · 1 minuto · riguarda la TV

![Nove barre grigie da 5 a 1000 nit e sei riquadri colorati](../../../assets/test-stills/2-3.webp)

**La domanda.** Un file HDR10 porta un'etichetta che dice quanto diventa luminoso il film. La tua TV la legge? Questo file e [2.4](#t2-4) contengono **la stessa immagine**. Cambia solo l'etichetta: qui 1.000 nit, là 10.000.

| Che cosa vedi, confrontando 2.3 e 2.4 | Che cosa vuol dire |
|---|---|
| **2.4 è più scuro**, soprattutto nelle barre chiare | La tua TV legge l'etichetta, e fa spazio ad alte luci che non esistono |
| **Nessuna differenza** | La tua TV ignora l'etichetta, o misura l'immagine da sola |

**Non c'è niente da correggere.** Tutti e due i comportamenti sono comuni, e nessuno è un difetto. Spiega perché lo stesso film in HDR10 può apparire diverso su due TV.

**Come confrontare.** La memoria per la luminosità è scarsa. Fotografali tutti e due con il telefono dallo stesso punto, con l'esposizione bloccata: tocca lo schermo e tieni premuto finché compare il blocco.

**Perché conta.** Se la tua TV legge l'etichetta, un film con un'etichetta sbagliata appare più scuro del dovuto. Allora può aiutare la *Mappatura dinamica dei toni*, che guarda l'immagine e non l'etichetta: [Tone mapping HDR](../../settings/settings-explained.md#tone-mapping-hdr). I formati con appunti per ogni scena sono nati per risolvere questo problema ([statici e dinamici](../12-hdr-formats.md#metadati-statici-e-dinamici)).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Stessi codici, metadati statici diversi: qui un monitor da studio (SMPTE ST 2086) da 1.000 nit, MaxCLL 1.000 e MaxFALL 400; in 2.4 10.000, 10.000 e 4.000. La barra più luminosa è da 1.000 nit in tutti e due.

</details>

<a id="t2-4"></a>

## 2.4 · HDR10: etichetta da 10.000 nit

**File:** [04-hdr10-says-10000-nits](../../../assets/test-pack/2-hdr/04-hdr10-says-10000-nits.mp4) · 1 minuto · riguarda la TV

Il gemello di [2.3](#t2-3): stessa immagine, con un'etichetta che esagera. Come confrontarli e che cosa vuol dire il risultato è spiegato lì.

- **Più scuro di 2.3:** la tua TV legge l'etichetta.
- **Uguale a 2.3:** la tua TV la ignora.
- **Sono normali tutti e due.** Niente da impostare.

<a id="t2-5"></a>

## 2.5 · HDR10+, acceso o spento

**File:** [05-hdr10plus-hidden-text](../../../assets/test-pack/2-hdr/05-hdr10plus-hidden-text.mp4) · 1 minuto e 30 secondi · riguarda box e TV

![Sopra, l'HDR10+ funziona: si accende la scritta HDR10+ OK. Sotto, lo schermo resta nero](../../../assets/test-stills/2-5.webp)

*Sopra: una TV con HDR10+. Sotto: una TV senza, e non è un difetto.*

**La domanda.** La tua TV segue gli appunti che l'HDR10+ aggiunge per ogni scena?

| Che cosa vedi nell'area nera | Che cosa vuol dire, e che cosa fare |
|---|---|
| ***HDR10+ OK* si accende per 3 secondi, ogni 6** | L'HDR10+ funziona davvero |
| **Niente**, su una TV LG o Sony | Normale: non hanno l'HDR10+. Il file viene letto come HDR10 |
| **Niente**, su una TV Samsung, Panasonic, Hisense, TCL, Philips o Xiaomi | Guarda prima il logo. Se dice *HDR10+*, apri anche [2.6](#t2-6). Se dice *HDR*: **sulla TV** usa la modalità per i film e il formato HDMI avanzato; **sul box** controlla che abbia l'HDR10+ |
| **Una scritta debole che c'è sempre** | La scritta è da 0,2 nit: al buio un OLED può mostrarla. Conta solo se si accende |

❓ **La meno sicura delle nostre prove.** Ogni produttore può applicare gli appunti a modo suo, e non l'abbiamo ancora provata su una TV vera. Se 2.5 e 2.6 non vanno d'accordo, credi a quella che dice sì.

**Perché conta.** Con l'HDR10+ una scena scura non viene abbassata per colpa di una luminosa che arriva più tardi. Su una TV molto luminosa il vantaggio è piccolo. Punti forti e deboli: [HDR10+](../12-hdr-formats.md#hdr10plus).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Scritta da 0,2 nit sul nero. Una scena su due contiene una curva che solleva i 2,4 nit più scuri. Con la formula di [SMPTE ST 2094-40](https://pub.smpte.org/latest/st2094-40/st2094-40-2020.pdf), come è scritta in libplacebo, la scritta arriva a 15-26 nit su schermi da 300 a 3.000 nit. Gli appunti dichiarano un picco di 10.000 nit, così anche una TV molto luminosa deve usare la curva. HDR10+ profilo B, HEVC senza perdita.

</details>

<a id="t2-6"></a>

## 2.6 · HDR10+: scene A e B

**File:** [06-hdr10plus-a-b](../../../assets/test-pack/2-hdr/06-hdr10plus-a-b.mp4) · 1 minuto e 20 secondi · riguarda box e TV

![Le stesse nove barre grigie e gli stessi sei riquadri, con la lettera A in alto](../../../assets/test-stills/2-6.webp)

**La domanda.** La stessa di 2.5, fatta in un altro modo. Ogni quattro secondi la lettera passa da A a B. L'immagine non cambia mai: cambiano solo gli appunti nascosti. A chiede un'immagine normale, B una molto più scura.

| Che cosa vedi quando cambia la lettera | Che cosa vuol dire |
|---|---|
| **La luminosità salta** | La tua TV segue gli appunti dell'HDR10+ |
| **Non si muove niente** | Non li segue: normale senza HDR10+. Il file viene letto come HDR10 |
| **Un salto piccolo** | Una TV molto luminosa ha poco da adattare: vale comunque come un sì |

**Non giudicare la bellezza dell'immagine:** abbiamo esagerato gli appunti apposta. E usa la modalità per i film: una modalità vivace, o la *Mappatura dinamica dei toni* della TV, può nascondere il salto.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

HDR10+ profilo B, schermo di destinazione da 400 nit, una serie di dati per ogni immagine. La curva della scena A segue l'originale fino a metà e poi si piega; quella della scena B parte circa cinque volte più in basso.

</details>

<a id="t2-7"></a>

## 2.7 · Dolby Vision 8.1, acceso o spento

**File:** [07-dolby-vision-8.1-hidden-text](../../../assets/test-pack/2-hdr/07-dolby-vision-8.1-hidden-text.mp4) · 1 minuto e 20 secondi · riguarda lettore e TV

![Sopra, il Dolby Vision funziona: DOLBY VISION OK in verde. Sotto, non funziona: HDR10 ONLY in bianco](../../../assets/test-stills/2-7.webp)

*Sopra: letto come Dolby Vision. Sotto: letto come HDR10, normale su una TV senza Dolby Vision.*

**La domanda.** Questo file contiene l'HDR10 e, accanto, gli appunti del Dolby Vision. Vengono usati?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| ***DOLBY VISION OK*, in verde** | Il Dolby Vision viene decodificato davvero |
| ***HDR10 ONLY*** (solo HDR10), **in bianco**, su una Samsung o un'altra TV senza Dolby Vision | Normale: lì il file deve comportarsi proprio così |
| ***HDR10 ONLY*** su una TV che ha il Dolby Vision | **Sul box:** Dolby Vision permesso fra i formati HDR. **Sulla TV:** [formato HDMI avanzato](../../settings/settings-explained.md#formato-hdmi-avanzato) attivo. **Il lettore:** molti leggono il file come semplice HDR10. Prova [2.9](#t2-9) e un altro lettore. Un'Apple TV 4K di prima del 2026 conosce solo il tipo di 2.9 |
| ***HDR10 ONLY*, ma c'è il logo Dolby Vision** | Il logo c'è, gli appunti non vengono usati. Fidati della scritta |
| **Tutte e due le scritte** | Viene applicata solo metà degli appunti: scrivici il modello ([come](../../CONTRIBUTING.md)) |

**Perché conta.** Molti film in streaming sono in Dolby Vision. Se qui fallisce ma [2.9](#t2-9) funziona, niente paura: Netflix e le altre app usano il tipo di 2.9. Che cosa fa meglio il formato: [Dolby Vision](../12-hdr-formats.md#dolby-vision); perché *8.1* e *5*: [i profili](../12-hdr-formats.md#i-profili).

<details markdown="1">
<summary>Per esperti: come funzionano le due scritte</summary>

- Gli appunti contengono una curva per la luce e due per i colori, che ogni decoder applica prima di tutto il resto ([ETSI GS CCM 001](https://www.etsi.org/deliver/etsi_gs/CCM/001_099/001/01.01.01_60/gs_CCM001v010101p.pdf)).
- Le lettere verdi distano 2 codici (su 1.023) dallo sfondo, 302 contro 300: invisibili, finché la curva non le porta a 560 e dà loro un colore. Le lettere bianche, a 600, finiscono sullo sfondo e spariscono.
- Il video è salvato senza perdita, perché un solo codice di errore rovinerebbe il trucco. Abbiamo controllato il risultato con il decoder libplacebo.

</details>

<a id="t2-8"></a>

## 2.8 · Dolby Vision 8.1: scene A e B

**File:** [08-dolby-vision-8.1-a-b](../../../assets/test-pack/2-hdr/08-dolby-vision-8.1-a-b.mp4) · 1 minuto e 20 secondi · riguarda lettore e TV

**La domanda.** 2.7 mostra che il Dolby Vision viene decodificato. Questo mostra che la TV adatta anche ogni scena, come chiedono gli appunti. Funziona come [2.6](#t2-6): la lettera cambia ogni quattro secondi, e l'immagine è sempre la stessa.

| Che cosa vedi quando cambia la lettera | Che cosa vuol dire |
|---|---|
| **La luminosità salta** | La TV segue gli appunti per ogni scena |
| **Non si muove niente**, e 2.7 dice *OK* | La TV decodifica, ma non adatta niente. Usa *Dolby Vision Cinema* o *Filmmaker Mode*: una modalità vivace può ignorare gli appunti. Su una TV molto luminosa il salto può essere troppo piccolo per vedersi |
| **Non si muove niente**, e 2.7 dice *HDR10 ONLY* | Il Dolby Vision non c'è: vedi [2.7](#t2-7) |

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Content mapping 2.9 su base HDR10. La scena A ha trim neutri e dichiara un picco di 1.000 nit. La scena B ne dichiara 4.000 e contiene un trim scuro di livello 2 per schermi da 100, 600, 1.000 e 2.000 nit. Una TV che legge solo uno dei due cambia comunque.

</details>

<a id="t2-9"></a>

## 2.9 · Dolby Vision 5: colori

**File:** [09-dolby-vision-5-colors](../../../assets/test-pack/2-hdr/09-dolby-vision-5-colors.mp4) · 1 minuto e 20 secondi · riguarda lettore e TV

![Sopra, decodificato: pelle, blu, verde, rosso, giallo, grigio, e DOLBY VISION OK in verde. Sotto, non decodificato: viola, verde, marrone, violetto, rosa, grigio, e nessuna scritta](../../../assets/test-stills/2-9.webp)

**La domanda.** Il profilo 5 è il Dolby Vision di Netflix e di altre app. Dentro non ha l'HDR10, quindi o funziona o dà colori sbagliati.

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| ***DOLBY VISION OK* in verde**, e pelle, blu, verde, rosso, giallo, grigio | Giusto |
| **Viola, verde, marrone, violetto, rosa**, e nessuna scritta | Il lettore mostra il file senza decodificarlo. Normale su una TV senza Dolby Vision. Su una che ce l'ha: un altro lettore, o quello della TV |
| **Colori naturali, ma nessuna scritta** | Il lettore converte il Dolby Vision in HDR10 o in video normale, con solo una parte degli appunti |
| **Schermo nero o un errore** | Il lettore rifiuta il file: nessun danno |

**Perché conta.** I film viola e verdi sono il segno di questo difetto con i file scaricati. Con Netflix non succede: l'app manda questa versione solo a chi sa decodificarla.

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

L'immagine è convertita nel sistema di colori del Dolby Vision 5 (IPT-PQ-C2), con le matrici trovate nei metadati di un file di prova di Jellyfin, e usa una copia di quei metadati con i nostri livelli di luce. Un lettore che lo prende per un video normale legge questi numeri come altri colori. La scritta verde funziona come in 2.7. Controllato con il decoder libplacebo: riquadri e grigi tornano come previsto.

</details>

<a id="t2-10"></a>

## 2.10 · HLG

**File:** [10-hlg-levels](../../../assets/test-pack/2-hdr/10-hlg-levels.mp4) · 1 minuto · riguarda box e TV

![Undici gradini di grigio dal 2 al 100 per cento, una sfumatura e sette riquadri colorati](../../../assets/test-stills/2-10.webp)

**La domanda.** L'HLG è l'HDR dei canali TV, di alcune dirette sportive e di molti telefoni. La tua TV lo riconosce?

| Che cosa vedi | Che cosa vuol dire, e che cosa fare |
|---|---|
| **Logo HDR o HLG**, ogni gradino più chiaro del precedente, grigi senza colore | Giusto. I gradini non sono tutti uguali: il salto dal 10 al 25 è il più grande |
| **Nessun logo**, ma un'immagine accettabile con colori pallidi | La TV lo mostra come video normale. **Sulla TV:** formato HDMI avanzato attivo. **Sul box:** HLG permesso |
| **Gli ultimi gradini sembrano uguali** | La TV taglia le alte luci: modalità per i film, *Contrasto dinamico* spento |

**Perché qui niente scritte nascoste?** L'HLG è stato pensato per vedersi in modo accettabile anche sulle vecchie TV. La stessa qualità che lo rende utile non lascia niente da distinguere, quindi il logo è l'unico segno.

**Perché conta.** Poco per i film, che non lo usano. Di più per le dirette e per i video del tuo telefono. Vedi [HLG](../12-hdr-formats.md#hlg).

<details markdown="1">
<summary>Per esperti: come è fatto</summary>

Gradini al 2, 5, 10, 25, 38, 50, 60, 75, 85, 95 e 100 % del segnale. L'HLG è relativo: il 75 % è il bianco di un foglio di carta (ITU-R BT.2408), e la luce in nit dipende dalla tua TV. Colori al 75 %, in BT.2020. HEVC, 10 bit.

</details>

**Avanti:** [cartella 3, codec video](3-codecs.md).
