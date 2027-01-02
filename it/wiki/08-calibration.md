# Calibrazione

> Come avvicinare una TV al riferimento: prima a occhio con le immagini di prova, poi con un telefono, poi con uno strumento. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#etichette-di-affidabilità).

## In breve

Parti dall'alto e fermati quando sei contento. Quasi tutto il miglioramento arriva dai primi livelli. 💬

| Livello | Ti serve | Che cosa sistema | Che cosa non può fare |
|---|---|---|---|
| 0. **Menu** | L'[avvio rapido](../QUICK-START.md): 15 minuti, gratis | Quasi tutta l'immagine: modalità, movimento, temperatura colore | Il bianco resta come esce dalla fabbrica |
| 1. **Immagini di prova e i tuoi occhi** | [Le nostre immagini di prova](#immagini-di-prova-per-nero-e-nitidezza) su una chiavetta USB: 30 minuti, gratis | Nero, livello del bianco, nitidezza, bordi tagliati | Il colore del bianco: [i tuoi occhi non sanno giudicarlo](03-color.md#perché-locchio-non-sa-giudicare-il-bianco) |
| 2. **Fotocamera del telefono** (il nostro consiglio per quasi tutti) | [Un'app per iPhone](#lapp-tv-calibrator-iphone) o [lo strumento del produttore](#altre-soluzioni-con-il-telefono): una serata, gratis | Il bilanciamento del bianco, passo dopo passo | La precisione di un laboratorio. Controlla il risultato e annullalo se l'immagine peggiora |
| 3. **Colorimetro** | [Un sensore](#calibrazione-con-una-sonda), da circa 260 dollari, e un programma gratuito: più serate | Bilanciamento del bianco, gamma e colori, con i numeri | Ci vuole pratica |
| 4. **Professionista** | [Un calibratore](#calibrazione-professionale) con strumenti di riferimento: i prezzi variano molto | Tutto ciò che la TV permette | I limiti del pannello |

Tre regole valgono a ogni livello:

1. Scegli prima la modalità immagine (Filmmaker Mode o Cinema) e **annota ogni valore** prima di cambiarlo.
2. Lascia accesa la TV per un'ora prima di misurare.
3. Non copiare i numeri del bilanciamento del bianco da un'altra TV, neanche dello stesso modello.

## Che cosa vuol dire calibrare

Mandi alla TV un segnale che conosci, per esempio un grigio medio. Misuri la luce che esce. Regoli finché le due cose coincidono. Poi ripeti con i grigi dal nero al bianco e con i colori principali.

| Che cosa si regola | Obiettivo | Dove nel menu |
|---|---|---|
| **Bilanciamento del bianco** (scala di grigi): ogni grigio deve essere neutro | [D65](03-color.md#punto-di-bianco-d65) | *Gain* e *offset* (2 punti), poi 10 o 20 punti |
| **Gamma**: quanto in fretta i grigi salgono dal nero al bianco | BT.1886 o 2.2 per i video normali, [PQ](04-hdr.md#le-curve) per l'HDR | Gamma, a volte con 10 o 20 punti |
| **Colori**: rosso, verde, blu, ciano, magenta, giallo | [Il gamut del film](03-color.md#gamut) | Gestione del colore (CMS): tinta, saturazione, luminanza |

Comincia dai controlli a 2 punti. L'**offset** (anche *bias* o *cut*) agisce soprattutto sui grigi scuri. Il **gain** cambia tutti i grigi della stessa percentuale, quindi si usa per quelli chiari. Ce n'è uno di ciascuno per il rosso, il verde e il blu.

![Grafico a linee. Alzare l'offset dell'1 per cento aggiunge il 26 per cento di luce a un segnale del 10 per cento, ma solo il 2 per cento al bianco. Alzare il gain del 2 per cento aggiunge il 5 per cento ovunque](../assets/charts/white-balance-controls.svg)

✅ Calcolo nostro con gamma 2,4, per gain +2 % e offset +1 % del segnale. L'ampiezza di uno scatto cambia da una TV all'altra. Ogni controllo tocca un po' anche l'altro estremo, quindi si va avanti e indietro due o tre volte.

🎬 Un video divulgativo mostra i controlli a 2 punti ([video 24:57](https://youtu.be/Ki1QMLMkt0A?t=1497)) e la logica della calibrazione ([video 27:36](https://youtu.be/Ki1QMLMkt0A?t=1656)).

### Errori visibili

Gli errori di colore si esprimono in **ΔE** ("delta E"): la distanza tra il colore che dovresti avere e quello che hai. Zero è perfetto.

| ΔE | Che cosa vuol dire | Fonte |
|---|---|---|
| 1 | La più piccola differenza che può essere visibile, nelle condizioni più critiche | ✅ [ITU-R BT.2124](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2124-0-201901-I!!PDF-E.pdf) |
| Sotto 3 | "Può essere un livello di precisione accettabile" per uno schermo professionale di riferimento | ✅ [ITU-R BT.2124, allegato 4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2124-0-201901-I!!PDF-E.pdf) |
| 5 e oltre | Molti possono accorgersene, soprattutto nei grigi e nella pelle | 💬 Una regola pratica tra chi recensisce TV |

Ed ecco a quanto ΔE corrisponde un bianco sbagliato:

| Bianco della TV | ΔE 2000 | ΔE ITP |
|---|---|---|
| 6200 K | 2,8 | 3,0 |
| **D65 (circa 6500 K)** | **0** | **0** |
| 7000 K | 3,9 | 4,2 |
| 7500 K | 6,8 | 7,8 |
| 9300 K | 12,9 | 17,4 |

✅ Calcolo nostro, per un bianco di 100 nit sulla curva della luce diurna. La riga dei 9300 K mostra perché una modalità immagine "fredda" è un errore molto più grande di quelli che di solito si correggono con la calibrazione.

<details markdown="1">
<summary>Per esperti: quale ΔE, e che cosa nasconde un numero solo</summary>

- Il **ΔE 2000** (CIEDE2000) è nato per i colori delle superfici ed è ancora quello che mostrano quasi tutte le recensioni di TV e quasi tutti i programmi. Il **ΔE ITP** (BT.2124) è nato per l'HDR e i gamut ampi. La sua scala è fissata in modo che 1 sia la differenza appena percepibile per un osservatore nello stato di adattamento più critico. L'ITU avverte che per questo può esagerare la differenza visibile.
- Le due scale si somigliano per piccoli errori del bianco, come mostra la tabella, ma non in generale. Non confrontare mai un ΔE 2000 con un ΔE ITP.
- Una **media** può nascondere un colore sbagliato. Guarda anche il massimo, e controlla se il programma conta gli errori di luminosità nel valore della scala di grigi.
- Abbiamo verificato il nostro codice CIEDE2000 con coppie di prova pubblicate, e quello del ΔE ITP con l'esempio contenuto in BT.2124.

</details>

## Immagini di prova per nero e nitidezza

Livello del nero, livello del bianco e nitidezza si possono regolare a occhio. Devi solo dire se vedi una barra oppure no. Abbiamo preparato cinque immagini di prova, libere da usare e condividere (CC BY-SA 4.0).

**[Scarica tutte le immagini di prova (ZIP)](../../assets/patterns/home-cinema-patterns.zip)**, oppure una alla volta. Usa il video; l'immagine fissa serve solo se il video non parte.

Le trovi anche nel **[pacchetto di prova](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)** completo, insieme ai file per HDR, codec, movimento e audio ([che cosa contiene](16-test-files.md)). Che cosa guardare in ognuna, con un rimedio per ogni difetto, è in [Nero, bianco e nitidezza](tests/1-basics.md): il codice QR sullo schermo apre quella pagina. I video sono solo in inglese.

| Immagine di prova | Che cosa regola | Video | Immagine fissa |
|---|---|---|---|
| 1. Livello del nero | *Livello del nero* ([altri nomi](#1-livello-del-nero)) | [MP4](../../assets/patterns/1-black-level.mp4) | [PNG](../../assets/patterns/1-black-level.png) |
| 2. Livello del bianco | *Contrasto* (Contrast) | [MP4](../../assets/patterns/2-white-level.mp4) | [PNG](../../assets/patterns/2-white-level.png) |
| 3. Nitidezza | *Nitidezza* (Sharpness) e *Dimensioni immagine* (Picture size) | [MP4](../../assets/patterns/3-sharpness.mp4) | [PNG](../../assets/patterns/3-sharpness.png) |
| 4. Scala di grigi | Un controllo generale | [MP4](../../assets/patterns/4-gray-steps.mp4) | [PNG](../../assets/patterns/4-gray-steps.png) |
| 5. Proporzioni | Il rapporto d'aspetto | [MP4](../../assets/patterns/5-shape.mp4) | [PNG](../../assets/patterns/5-shape.png) |

### Copiare le immagini sulla TV

1. Copia i file su una chiavetta USB, inseriscila nella TV e apri il lettore multimediale. Su una TV o un box Android puoi anche [mandarli nella memoria interna via Wi-Fi](tests/get-the-files.md#copiare-i-file).
2. Avvia il video. Dura tre minuti: se te ne servono di più, imposta la ripetizione nel lettore.
3. **Controlla la modalità immagine.** Il lettore può usarne una sua. Scegli quella che usi per i film.
4. Prepara la stanza come quando guardi un film: luci basse o spente.
5. Regola mentre l'immagine di prova è sullo schermo.
6. Se la TV ha impostazioni separate per ogni ingresso, copia i valori sugli altri. La prova più affidabile è quella fatta con il lettore o il box con cui guardi i film, se riesce ad aprire i file.

**Prima di fidarti di quello che vedi, fai quattro controlli:**

- [ ] La modalità immagine è quella che usi per i film.
- [ ] Nell'immagine 3 la riga bianca più esterna si vede su tutti e quattro i lati.
- [ ] Nell'immagine 3 le righe da 1 pixel sono righe separate e non un grigio uniforme.
- [ ] Nell'immagine 1 le barre −2 e −1 compaiono quando alzi il livello del nero. Se non compaiono mai, usa la barra del 2 %.

**Non hai una chiavetta USB? Solo per un controllo veloce:** apri questo indirizzo nel browser web della TV: **[nunziolangiulli.github.io/home-cinema-guide/tv](https://nunziolangiulli.github.io/home-cinema-guide/tv/)**. Mostra gli stessi video a schermo intero, con pulsanti grandi per il telecomando. Scrivilo una volta, poi salvalo tra i preferiti.

⚠️ **Non usarla come riferimento.** Il browser della TV può usare una sua modalità immagine, tagliare le barre sotto il nero, ridimensionare l'immagine o cambiarne i colori. I quattro controlli ti dicono se lo fa. Se con la chiavetta il risultato è diverso, fidati della chiavetta. ❓ Non abbiamo provato la pagina su una TV vera.

⚠️ Queste immagini di prova sono per i video normali (SDR). Non fanno passare la TV in HDR.

### 1. Livello del nero

Il nero deve essere il più scuro che la TV riesce a fare, con le prime ombre ancora visibili.

![Tre versioni dell'immagine per il livello del nero. Troppo basso: le barre fino al 3 per cento si perdono. Giusto: spariscono solo le due barre sotto il nero. Troppo alto: il nero diventa grigio e compaiono tutte le barre](../assets/charts/black-level.svg)

✅ Calcolo nostro. Qui le barre sono disegnate molto più chiare che su una TV. La regola viene da [ITU-R BT.814-4](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.814-4-201807-I!!PDF-E.pdf), allegato 3.

**Trova prima il controllo giusto.** Il suo nome classico è *Luminosità* (Brightness), e l'immagine di prova riporta tutti e due i nomi. Su molte TV recenti *Luminosità* è un'altra cosa: la luce del pannello. In questa prova non toccarla.

| Marca, TV recenti | Controllo del livello del nero |
|---|---|
| LG, Sony, Panasonic, Philips, TCL | *Livello del nero* (Black level); su Sony *Intensità del nero*. Per TCL conosciamo solo il nome inglese |
| Samsung | *Dettagli ombre* (Shadow Detail) |
| Hisense e molte TV meno recenti | *Luminosità* (Brightness). Per Hisense conosciamo solo il nome inglese |

Altri nomi nella pagina [per marca](../settings/names-by-brand.md). Annota il valore di partenza: su quasi tutte le TV è già giusto o molto vicino. 💬

⚠️ *Dettagli ombre* di Samsung schiarisce le ombre ma non sposta il nero, quindi al passo 2 potresti non vedere niente. Lascialo a 0 se vedi la barra del 2 %.

1. Avvia l'immagine di prova 1. Ogni quattro secondi tutte le barre si spengono per un secondo: il lampeggio ti aiuta a trovare quelle più deboli.
2. Alza il *Livello del nero* finché vedi le due barre **sotto il nero** (segnate −2 e −1).
3. Abbassalo finché quelle due spariscono appena.
4. Controlla che la barra del **2 %** si veda ancora. Quella dell'1 % è debolissima e potresti non vederla.

**Con l'immagine fissa al posto del video:** una foto non contiene barre sotto il nero. Abbassa il *Livello del nero* finché la barra del 2 % sparisce, poi alzalo finché la vedi appena. Così puoi perdere la barra dell'1 %. È una perdita piccola, ma è il motivo per cui il video è la prova migliore.

Se le barre sotto il nero non compaiono mai, la TV o il lettore le taglia. Non è un difetto: usa la regola dell'immagine fissa. Se non riesci a vedere nemmeno la barra del 5 %, controlla il [livello del nero HDMI](../settings/settings-explained.md#livello-del-nero-hdmi-range).

### 2. Livello del bianco

1. Avvia l'immagine di prova 2.
2. Devono vedersi tutte le barre fino al **98 %**. Quella del 99 % si vede a fatica anche su una buona TV.
3. Se una barra si confonde col bianco, abbassa *Contrasto* finché ricompare.
4. Se si vedono tutte, lascia *Contrasto* dov'è.

Guarda anche il colore. Su alcune TV un *Contrasto* troppo alto dà ai grigi vicini al bianco una tinta rosa o di altro colore ([manuale di AVS HD 709](https://www.w6rz.net/avshd709/Patterns-Manual.pdf)).

### 3. Nitidezza e bordi tagliati

Il controllo *Nitidezza* non trova dettagli in più nel film. Oltre il suo punto neutro disegna una riga scura e una chiara lungo ogni bordo.

![Un bordo grigio dal 25 al 75 per cento, neutro e con troppa nitidezza. Il filtro fa scendere un lato all'8 per cento e salire l'altro al 92 per cento, e si vede come un contorno](../assets/charts/sharpening.svg)

✅ Calcolo nostro con un filtro di nitidezza comune (maschera di contrasto, unsharp mask). Le TV usano filtri propri, quindi la forma esatta cambia.

1. Avvia l'immagine di prova 3. **Guarda prima i bordi dello schermo.** Devi vedere la riga bianca più esterna su tutti e quattro i lati. Se ne manca una, la TV ingrandisce l'immagine: metti *Dimensioni immagine* su *Adatta allo schermo* (Just Scan) sulle LG, *16:9 standard* o *Fit to screen* sulle Samsung, *Originale* (Original) sulle Philips.
2. Alza molto *Nitidezza*, per imparare a riconoscere gli aloni.
3. Abbassala finché quadrati, anelli e righe non hanno più contorni chiari o scuri.
4. Fermati prima che le righe da 1 pixel si impastino. Se il [valore neutro](../settings/settings-explained.md#nitidezza) della tua marca è noto, parti da quello.

Se le righe da 1 pixel sembrano un grigio uniforme, o mostrano delle onde, l'immagine viene ridimensionata. Controlla le dimensioni dell'immagine e usa il video, non la foto.

### 4 e 5. Controlla il risultato

- **Scala di grigi:** gli undici gradini devono essere tutti diversi e tutti grigi. Le due sfumature devono salire senza salti. Quella in basso copre solo le ombre, da 0 a 25 %. Segna dove inizi a vedere luce, poi accendi le funzioni della TV che aumentano il contrasto, una alla volta. Se quel punto si sposta a destra, la funzione nasconde dettagli nelle ombre. Se l'estremità sinistra diventa grigia, la funzione schiarisce il nero.
- **Proporzioni:** il cerchio deve essere alto quanto è largo. Le linee mostrano dove cominciano le [bande nere](05-aspect-ratios.md) dei film in 1,85:1 e 2,39:1 e del materiale in 4:3.

<details markdown="1">
<summary>Per esperti: i codici nei file e il confronto con l'immagine ITU</summary>

- **Video:** HEVC Main, 8 bit, 3840 × 2160, 24 fps, BT.709, Limited range. Il nero è il codice 16, il bianco il 235. La pagina per il browser della TV usa copie in H.264 con gli stessi codici.
- **Immagine per il nero:** −2 % è il codice 12, −1 % il 14, poi 18, 20, 23, 25 e 27 per le barre da 1 a 5 %. ✅ Il segnale PLUGE di BT.814-4 usa 12, 16 e 20 a 8 bit, quindi le nostre barre a −2 % e 2 % sono le sue due strisce. L'allegato 3 dice di regolare il nero in modo che la striscia più scura sparisca appena e quella più chiara resti visibile, nelle condizioni di visione di BT.500 o BT.2035.
- **Che cosa cambia rispetto a BT.814-4:** aggiungiamo barre tra le due strisce e sopra di esse, usiamo numeri e testo, e le barre lampeggiano. La disposizione e il riquadro più luminoso non sono quelli dello standard, quindi non usare questo file per allineare un monitor da studio.
- **Immagine per il bianco:** 224, 226, 228, 231 e 233 per le barre da 95 a 99 %. Ci fermiamo al bianco. Il manuale di AVS HD 709 suggerisce di tenere visibili anche i codici sopra 235, se non ci rimetti niente.
- **Immagini fisse:** i file PNG sono in Full range, da 0 a 255. Il codice 0 è il nero e niente può stare sotto. Il visualizzatore di foto della TV li converte e può ridimensionarli, quindi il video è la prova migliore.
- **Quanto è debole l'1 %?** ✅ Con gamma 2,4, un nero perfetto e il bianco a 100 nit, la barra dell'1 % è a 0,0013 nit, quella del 2 % a 0,007 e quella del 5 % a 0,08. Su un LCD con il nero a 0,05 nit, BT.1886 porta l'1 % a 0,08 e il 2 % a 0,12 nit, perché la curva parte dal nero del pannello. È un calcolo nostro a partire da [ITU-R BT.1886](https://www.itu.int/rec/R-REC-BT.1886).
- **Formati:** ✅ Per le [foto](https://helpguide.sony.net/tv/maep1/v1/en/contents/TP1001675650.html) sulle TV BRAVIA Sony elenca solo JPEG e HEIF, per i [video](https://helpguide.sony.net/tv/maep1/v1/en/contents/TP1001675652.html) HEVC a 3840 × 2160. LG elenca lo stesso tipo di [video](https://webostv.developer.lge.com/develop/specifications/video-audio-50) per webOS 5. ❓ Non abbiamo provato i file su ogni marca.

</details>

### Altre immagini di prova

| Immagini di prova | Costo | Utili per |
|---|---|---|
| [AVS HD 709](https://www.w6rz.net/) | Gratis, HD | Una serie completa per nero, bianco, nitidezza e colori, con un [manuale chiaro](https://www.w6rz.net/avshd709/Patterns-Manual.pdf) |
| [Spears & Munsil Ultra HD Benchmark](https://spearsandmunsil.com/) | Disco a pagamento | 4K e HDR, solo su un [lettore Ultra HD Blu-ray](https://spearsandmunsil.com/3rd-edition-faq/) |
| Due immagini in un video su YouTube | Gratis | Controlli veloci senza chiavetta USB, [qui sotto](#le-stesse-prove-su-youtube) |

### Le stesse prove su YouTube

🎬 Il video divulgativo *This TV setting is ruining your movies* (2026) mostra un'immagine di prova per la nitidezza e una per il livello del nero. Aprilo **nell'app YouTube della TV** e metti in pausa.

| Come aprirlo | Passaggi |
|---|---|
| **Trasmetti dal telefono** (conserva il minuto) | Apri uno dei link al minuto qui sotto nell'app YouTube del telefono, tocca *Trasmetti* (Cast) e scegli la TV. Se la TV non è nell'elenco, apri YouTube sulla TV, vai in *Impostazioni → Aggiungi un dispositivo* (Add a device) e scrivi il codice sul telefono. |
| **Cerca sulla TV** | Cerca **`Slidebean This TV setting is ruining your movies`** (canale *Slidebean*, 25 novembre 2026, 34:04), vai al minuto indicato sotto e metti in pausa |
| **Link diretto** | [youtu.be/Ki1QMLMkt0A](https://youtu.be/Ki1QMLMkt0A) |

Prima imposta la qualità su **2160p (4K)**. Le immagini restano solo pochi secondi: metti in pausa appena compaiono.

| Immagine di prova | Che cosa mostra | Come usarla |
|---|---|---|
| **Nitidezza**, [video 20:02](https://youtu.be/Ki1QMLMkt0A?t=1202) | Righe larghe da 1 a 4 pixel; quadrati neri e bianchi; righe sottili su grigio | Abbassa *Nitidezza* finché le righe da 1 pixel si impastano, poi alzala finché tornano appena nette. Fermati se lungo i bordi compare un contorno. |
| **Livello del nero**, [video 23:17](https://youtu.be/Ki1QMLMkt0A?t=1397) | Quadrati da 1 a 10 % su nero; due sfumature nelle ombre da 0 a circa 25 % | Abbassa il *Livello del nero* finché l'1 % sparisce, poi alzalo finché il 2 % si vede appena. Usa le sfumature per giudicare le funzioni della TV che aumentano il contrasto. |

⚠️ Ci sono due limiti. YouTube comprime l'immagine e ammorbidisce le righe più sottili, quindi la nitidezza che trovi può essere un po' troppo alta. L'immagine per il nero non ha barre sotto il nero, quindi se nascondi il quadrato dell'1 % perdi il primissimo gradino delle ombre. Sono errori piccoli, accettabili per un controllo veloce. Se lo 0 % e l'1 % non si distinguono mai, controlla il [livello del nero HDMI](../settings/settings-explained.md#livello-del-nero-hdmi-range). Su un LCD lo sfondo resta un po' grigio con qualsiasi valore: è la retroilluminazione.

## Calibrazione con il telefono

Gli occhi si adattano a qualsiasi bianco, quindi non possono dirti se la TV è a D65. Serve qualcosa che lo misuri. Quasi nessuno comprerà mai un colorimetro, ma un telefono ce l'hanno già tutti.

**Alla maggior parte delle persone consigliamo il telefono.** È gratis, richiede una serata e misura l'unica cosa che non puoi giudicare da solo. La precisione dipende dal telefono, dall'app e dal pannello: prendi il risultato come una proposta e controllalo.

Una fotocamera non vede come un occhio. I suoi filtri rosso, verde e blu sono fatti per le foto, e ogni tipo di pannello ha la sua miscela di luce. Per questo una buona app ha bisogno di una **correzione per ogni modello di telefono e per ogni tipo di pannello**, ricavata accanto a un vero strumento. 🎬 Gli sviluppatori di un'app mostrano come hanno fatto ([video 28:39](https://youtu.be/Ki1QMLMkt0A?t=1719)).

Ecco che cosa hanno trovato le fonti indipendenti. I tre studi non sono stati fatti su TV:

| A favore | Contro |
|---|---|
| ✅ Una fotocamera corretta una volta, proprio per quell'esemplare, è molto più precisa di una che si affida ai dati salvati nelle sue foto ([Nixon e altri, 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7098568/)) | ✅ In uno studio su tre telefoni usati come misuratori di luce, la sola differenza tra fotocamera e occhio dava un errore di circa il 17 % nel caso migliore ([Sensors, 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11548313/)). Riguarda la luminosità, che qui conta meno dell'equilibrio dei colori |
| 💬 Un recensore ha trovato la calibrazione di un monitor da computer fatta con un iPhone difficile da distinguere da quella fatta con un colorimetro, ma non ha pubblicato misure ([PetaPixel, 2023](https://petapixel.com/2023/06/06/truhu-review-a-simple-way-to-calibrate-monitors-with-a-smartphone/)) | ✅ Il colore letto da un telefono cambiava con l'angolo, anche entro 10 gradi dalla perpendicolare ([UCL, 2025](https://doi.org/10.2352/CIC.2025.33.1.32)) |
| ✅ Su una LG C9 lo strumento Apple per telefono ha ridotto l'errore medio da 3,5 a 1,94 ([AFTVnews sulle misure di HDTVTest](https://www.aftvnews.com/apple-tvs-new-screen-calibration-feature-can-make-the-color-accuracy-and-image-quality-worse/)) | ✅ Su una Samsung S90C lo strumento Samsung ha portato l'errore del bianco da 3 a 5 o a quasi 12, a seconda del telefono ([Wybierz.tv](https://www.choose.tv/au/youtube/smart-calibration-of-samsung-tv-in-smart-things_ACX)) |

![Barre dell'errore di colore misurato. Su una LG C9 uno strumento per telefono l'ha ridotto da 3,5 a 1,94 e un professionista a 0,78. Su una Samsung S90C uno strumento per telefono ha portato l'errore del bianco da 3 a 5 con un iPhone e a quasi 12 con un Galaxy S23](../assets/charts/phone-tests.svg)

Fonti: le misure di HDTVTest del 2021 riportate da [AFTVnews](https://www.aftvnews.com/apple-tvs-new-screen-calibration-feature-can-make-the-color-accuracy-and-image-quality-worse/), e [Wybierz.tv](https://www.choose.tv/au/youtube/smart-calibration-of-samsung-tv-in-smart-things_ACX). Tutti e due calibrano TV anche per lavoro: Wybierz.tv appartiene a una [società di calibrazione](https://skalibrujtv.pl/). Quello sulla LG è il risultato migliore dello strumento Apple: su una Sony X900H ha peggiorato i colori. Nessuno dei due ha provato l'app descritta qui sotto. ❓ Non abbiamo trovato misure indipendenti di quell'app, né studi sulle fotocamere dei telefoni usate con le TV.

## L'app TV Calibrator (iPhone)

È un'app gratuita, creata dal canale Slidebean. Il sensore è la fotocamera del telefono. L'app non si collega mai alla TV: ti dice quale controllo muovere e in che direzione, e tu usi il telecomando.

Che cosa dichiara chi l'ha sviluppata ([FAQ](https://slidebean.com/tv-calibrator-support), [App Store](https://apps.apple.com/us/app/tv-calibrator/id6835119341), controllati il 30 dicembre 2026):

- **Telefoni:** iPhone con iOS 18 o successivo. Alcuni modelli hanno una correzione ricavata accanto a un colorimetro professionale. Gli altri ne usano una standard, e l'app segna le loro letture come approssimative.
- **Precisione:** le letture "ti portano vicino, non all'esattezza di un laboratorio" ([pagina dell'app](https://slidebean.com/tv-calibrator)).
- **Ordine:** prima i grigi e il bianco, poi 10 o 20 punti se vuoi, poi i colori ([video 28:08](https://youtu.be/Ki1QMLMkt0A?t=1688)). Dalla versione 1.2 i colori sono facoltativi, perché quasi tutto il miglioramento viene dal bilanciamento del bianco.
- **Marche:** LG, Samsung, Sony, TCL, Hisense, Panasonic, Philips, Vizio, Toshiba, Sharp, Roku.
- **Privacy:** niente account, niente pubblicità, niente tracciamento.

⚠️ L'app è giovane. Il 30 dicembre 2026 aveva 2,8 stelle su 5 nell'App Store americano, con solo 25 voti. Alcuni utenti hanno scritto che le letture non seguivano i controlli.

### Immagini di prova di TV Calibrator (gratis)

Vengono dalla [pagina dell'app](https://slidebean.com/tv-calibrator#tvc-patterns); link controllati il 30 dicembre 2026. Comincia dall'SDR, poi passa all'HDR10, poi al formato che la tua TV supporta.

| Formato | Dove | Contenuto |
|---|---|---|
| SDR | [Playlist YouTube](https://www.youtube.com/playlist?list=PLImwyUdmQDUg), nell'app YouTube della TV | 15 clip: controllo veloce, *point finder* (trova su quali grigi agisce ogni controllo), bianco, grigi da 20 a 80 %, sei colori |
| HDR10 | [Playlist YouTube](https://www.youtube.com/playlist?list=PLecJgdTPOhGY) | 14 clip: controllo veloce, *point finder*, grigi da 35 a 70 %, sei colori |
| HDR10+ | [ZIP, circa 62 MB](https://pub-ab81a5ce91624340aceebc8f8f644e48.r2.dev/TV-Calibrator-HDR10plus-Patterns.zip) | Per le TV Samsung e le altre con HDR10+, da USB o da un lettore multimediale |
| Dolby Vision | [ZIP, circa 68 MB](https://pub-ab81a5ce91624340aceebc8f8f644e48.r2.dev/TV-Calibrator-Dolby-Vision-Patterns.zip) | Per le TV LG, Sony e le altre con Dolby Vision, da USB o da un lettore multimediale |

Queste servono all'app: sono grigi e colori da misurare. Per livello del nero, livello del bianco e nitidezza usa [le immagini di prova qui sopra](#immagini-di-prova-per-nero-e-nitidezza).

### Consigli per l'app

1. Fai prima l'[avvio rapido](../QUICK-START.md) e le prove a occhio.
2. Lascia accesa la TV per un'ora e fai buio nella stanza.
3. Metti il telefono su un supporto, a **15-30 cm** dallo schermo, puntato dritto al centro. Fai partire ogni video dall'inizio.
4. **Scegli il tipo di pannello giusto** nell'app. Conta più di tutto il resto ([perché](#codice-sorgente)).
5. Annota i tuoi valori, poi fai il **bilanciamento del bianco a 2 punti**. Passa ai 10 o 20 punti e ai colori solo se l'app mostra errori evidenti.
6. Alla fine misura di nuovo. Se i numeri ballano, fermati e rimetti i valori di prima.
7. Guarda un film che conosci, con della pelle e con nuvole grigie o cemento. Dai qualche minuto agli occhi. Se dopo vedi ancora una tinta, torna indietro.
8. Su quasi tutte le TV SDR, HDR10 e Dolby Vision hanno impostazioni separate: ripeti per quelli che usi.

### Codice sorgente

Il 30 dicembre 2026 abbiamo letto la versione 1.1, senza eseguirla. Nell'App Store c'era già la 1.2, il cui codice quel giorno non era pubblico.

✅ Il codice è pubblico su [github.com/slidebean/tv-calibrator](https://github.com/slidebean/tv-calibrator), con licenza CC BY-NC 4.0: si può riusare citando l'autore, ma non a scopo commerciale.

- **Come misura.** Legge i dati grezzi (RAW) dal centro dell'immagine, con messa a fuoco e sensibilità (ISO) bloccate, così cambia solo il tempo di esposizione. Poi applica una correzione ricavata per quel telefono con un colorimetro Calibrite Display Plus HL ([HOW-IT-WORKS](https://github.com/slidebean/tv-calibrator/blob/main/docs/HOW-IT-WORKS.md)).
- **Quanto è precisa.** Le correzioni pubblicate riportano un ΔE medio di 0,85 per l'iPhone 15 Pro e di 0,95 per l'iPhone 18 Pro. ⚠️ Però sulle stesse tre TV usate per ricavarle: una LG C5 OLED, una Mini-LED e una micro RGB. Per le altre TV non è pubblicato nessun errore.
- **Quali pannelli conosce.** Gli OLED di tipo LG (WOLED), gli LCD e i Mini-LED con quantum dot, e le retroilluminazioni RGB. Non c'è una correzione specifica per i QD-OLED né per i normali LCD. Un commento nel codice mostra che cosa può fare il tipo sbagliato: con una correzione ricavata su una TV Mini-LED, un iPhone ha letto una TV micro RGB con un errore di circa 11 ΔE.
- **Il margine di errore che dichiara.** Quando telefono e pannello hanno tutti e due una correzione, l'app indica un margine da circa 1 a 2,5 ΔE. In tutti gli altri casi avverte che le differenze sotto circa 3 ΔE potrebbero non essere reali. Quindi fermati quando sei vicino: inseguire l'ultimo punto è inseguire il rumore.
- **Quali telefoni.** Il codice contiene correzioni per due modelli. Le note della versione 1.2 aggiungono iPhone 13, 17 e 17 Pro. Gli altri usano quella dell'iPhone 18 Pro, e l'app definisce approssimative le loro letture.

### Limiti noti

- **Fotocamera e pannello.** La correzione funziona meglio sui pannelli simili a quelli su cui è stata ricavata. Vale anche per i [colorimetri professionali](#calibrazione-con-una-sonda), che hanno bisogno a loro volta di una correzione per ogni tecnologia.
- **Immagini su YouTube.** La compressione può spostare un po' livelli e colori. Per il bilanciamento del bianco va bene, e i file da scaricare evitano il problema.
- **Android.** L'app è solo per iPhone. ❓ Non abbiamo trovato un equivalente per Android con un metodo pubblicato. Per le TV Samsung c'è lo strumento del produttore, qui sotto.

## Altre soluzioni con il telefono

**Calibrazione intelligente di Samsung** (Smart Calibration, nell'app SmartThings) regola la TV da sola, usando un telefono Galaxy o un iPhone.

- ✅ Funziona sulle TV Samsung dal 2022 al 2026. *Basic* richiede da 15 a 30 secondi, *Professional* circa 5-8 minuti su alcuni modelli. Il telefono va tenuto a 1-3 cm dallo schermo. Il risultato viene salvato come nuova modalità, *Movie (Calibrated)*, e si può azzerare ([Samsung](https://www.samsung.com/au/support/tv-audio-video/how-to-use-smart-calibration-on-your-samsung-tv/)).
- ✅ L'unica prova indipendente che abbiamo trovato è negativa. Wybierz.tv ha provato sei combinazioni di TV e telefono su una QN85B, una S90C e una QN92C. Nessuna ha superato la Filmmaker Mode, anche se i risultati erano migliori della modalità *Standard* di fabbrica. I telefoni erano un iPhone 13 Pro e un Galaxy S23. Sulla QN92C l'errore reale arrivava a 13, mentre l'app dichiarava da 1 a 2 ([Wybierz.tv](https://www.choose.tv/au/youtube/smart-calibration-of-samsung-tv-in-smart-things_ACX)).
- 💬 Il nostro consiglio: parti dalla Filmmaker Mode. Se provi lo strumento, confronta *Movie (Calibrated)* con la Filmmaker Mode su un film che conosci, e tieni la modalità calibrata solo se è chiaramente migliore. ❓ TV e versioni dell'app più recenti potrebbero fare meglio; non abbiamo trovato prove.

**Color Balance di Apple TV** (2021) usa un iPhone con Face ID. Corregge il segnale che esce dal **box Apple TV**, non la TV, e non funziona in Dolby Vision ([MacRumors](https://www.macrumors.com/how-to/use-apple-tv-iphone-color-balance-feature/)).

- ✅ I risultati sono contrastanti. Nelle misure di HDTVTest ha migliorato una LG C9, ha migliorato una Samsung Q80T rendendola però bluastra, e ha peggiorato una Sony X900H e un monitor da studio. Partendo da una cattiva modalità *Standard* ha migliorato tutte e tre le TV, ma ha aggiunto bande visibili nelle zone sfumate ([AFTVnews](https://www.aftvnews.com/apple-tvs-new-screen-calibration-feature-can-make-the-color-accuracy-and-image-quality-worse/), [MacRumors](https://www.macrumors.com/2021/05/18/apple-tv-color-balance-quality-colors-worse), [Engadget](https://www.engadget.com/apple-tv-color-balance-calibration-tests-101007281.html)).
- Non usarlo su una TV già calibrata. Una modalità fedele sulla TV è un rimedio migliore di una correzione nel box.
- ❓ La [guida attuale](https://support.apple.com/guide/tv/calibrate-video-and-audio-atvb228b7711/tvos) di Apple descrive solo *Zoom e overscan* (Zoom and Overscan) e *Barre colore* (Color Bars). Non abbiamo potuto controllare su un dispositivo se Color Balance c'è ancora.

## Calibrazione con una sonda

Il **colorimetro** è un piccolo sensore che si appende davanti allo schermo. Un programma mostra una serie di immagini, legge il sensore e disegna gli errori. Tu li correggi nel menu della TV.

| Ti serve | Opzioni (prezzi controllati il 30 dicembre 2026) |
|---|---|
| Colorimetro | [Calibrite Display Plus HL](https://calibrite.com/us/product/display-plus-hl/), fino a 10.000 nit: prezzo di listino 339 dollari, in offerta a 259. Vanno bene anche i vecchi i1Display Pro |
| Programma gratuito | [HCFR](https://github.com/arthur-liberman/hcfr-code) per Windows, pensato per proiettori e schermi usati per i video; ultima versione gennaio 2022. Una [versione per macOS](https://github.com/tocinillo/hcfr-macos) non ufficiale è stata aggiornata a novembre 2026. [DisplayCAL](https://github.com/eoyilmaz/displaycal-py3), nella versione della comunità, è attivo e pensato soprattutto per gli schermi dei computer |
| Programma a pagamento | [Calman Home](https://store.portrait.com/consumer-software.html): 249 dollari per una marca di TV (LG, Panasonic, Samsung, Sony o Philips). Sulle TV supportate [fa le correzioni da solo](https://www.portrait.com/calman-home/). [ColourSpace](https://lightillusion.com/colourspace.html): licenze per la casa, il prezzo si vede solo ordinando |
| Immagini di prova | File su USB, un generatore di immagini o quello integrato in alcune TV. Per misurare evita YouTube |
| Una guida | [RTINGS: come calibrare](https://www.rtings.com/tv/learn/how-to-calibrate-your-tv). ⚠️ Il 30 dicembre 2026 serviva un accesso gratuito |

⚠️ Un video divulgativo dice che il programma più economico costa circa 1000 dollari ([video 26:00](https://youtu.be/Ki1QMLMkt0A?t=1560)). Esistono programmi gratuiti, e una licenza per una marca costa 249 dollari.

**Prima di misurare:**

1. **Fai scaldare la TV per un'ora.** ✅ Nella prova di un produttore un LCD ha impiegato più di 50 minuti per stabilizzarsi, e un LCD a LED 70 ([Portrait Displays](https://www.portrait.com/resource-center/display-warm-up-rates/)).
2. **Spegni ciò che cambia da solo:** risparmio energetico, sensore di luce, contrasto dinamico e tone mapping dinamico.
3. **Usa un riquadro piccolo**, circa il 10 % dello schermo, su nero. Con lo schermo tutto bianco un OLED [si abbassa da solo](https://tftcentral.co.uk/articles/oled-dimming-confusion-apl-abl-asbl-tpc-and-gsr-explained), e misureresti il limitatore.
4. **Scegli la correzione per il tuo tipo di pannello** nel programma.
5. Prima misura, poi cambia. Se la media è già sotto 3, potresti non avere niente da guadagnare.

<details markdown="1">
<summary>Per esperti: perché un colorimetro ha bisogno di una correzione</summary>

- ✅ Un colorimetro guarda attraverso filtri colorati che imitano solo in modo approssimativo la risposta dell'occhio. L'errore dipende dallo spettro del pannello e cresce con gli schermi a gamut ampio ([ArgyllCMS](https://www.argyllcms.com/doc/WideGamutColmters.html)). Uno spettrometro misura direttamente lo spettro, quindi non ha bisogno di questa correzione.
- **Due tipi di correzione.** Una *matrice* (CCMX) si ricava misurando uno schermo con tutti e due gli strumenti, e vale per quella coppia. Un *campione spettrale* (CCSS, o EDR nei programmi dei produttori) contiene lo spettro di un tipo di pannello e funziona con ogni colorimetro che ha in memoria le curve dei suoi filtri. Puoi creare l'una o l'altro con [ccxxmake](https://www.argyllcms.com/doc/ccxxmake.html).
- **I professionisti correggono il colorimetro** con uno spettrometro proprio sulla TV che stanno calibrando ([Light Illusion](https://lightillusion.com/probe_matching.html)). Wybierz.tv lo fa anche con un colorimetro di riferimento.
- **Numeri uguali possono non sembrare uguali.** ✅ In uno studio con 50 osservatori, un OLED allineato a un LCD con le funzioni standard CIE 1931 appariva giallo-verde accanto all'altro ([Wu e altri, 2021](https://doi.org/10.1364/OE.418675)). Per questo alcuni calibratori puntano, sugli OLED, a un bianco leggermente diverso. Portrait Displays indica x 0,3067, y 0,318 invece di 0,3127, 0,329 ([metodo](https://www.portrait.com/resource-center/white-oled-rgb-oled-perceptual-matching/)). ⚠️ È una scelta, non fa parte degli standard video. Se non confronti due schermi affiancati, il normale D65 va bene.
- **I pannelli WOLED** aggiungono un subpixel bianco, quindi rosso, verde e blu non si sommano in modo semplice. Un modello che lo dà per scontato con questi pannelli sbaglia ([Ashraf e altri, 2023](https://www.cl.cam.ac.uk/~rkm38/pdfs/ashraf2023_oled_calibration.pdf)).

</details>

### Calibrazione dell'HDR

Fai prima l'SDR. In HDR di solito si corregge il bilanciamento del bianco e ci si ferma lì.

- La TV comprime le alte luci con il suo [tone mapping](04-hdr.md#tone-mapping), e la maggior parte delle TV non permette di spegnerlo. Una correzione nella parte alta finisce per scontrarsi con quell'elaborazione ([Light Illusion](https://lightillusion.com/hdr_calibration.html)).
- L'obiettivo dell'HDR (Rec.2020, fino a 10.000 nit) è fuori dalla portata di qualsiasi TV. Si controlla che la curva segua il PQ fino al punto in cui la TV comincia a comprimere.
- Il Dolby Vision ha una sua procedura, che dipende dal produttore. Quella vecchia usava un file di riferimento per ogni modello di TV. È stata abbandonata perché due TV dello stesso modello sono troppo diverse tra loro ([Light Illusion](https://lightillusion.com/hdr_calibration.html)). È anche il miglior argomento contro il copiare le impostazioni altrui.

## Calibrazione professionale

Un professionista porta un colorimetro di riferimento, uno spettrometro per correggerlo e l'esperienza con i menu della tua marca. **ISF** e **THX** sono i due certificati che incontrerai più spesso.

| Dove | Prezzo visto il 30 dicembre 2026 | Che cosa ottieni |
|---|---|---|
| Canada, [calibratore indipendente](https://movideocalibrations.schedulista.com/) | 395 $ (ISF), da 495 a 595 $ (THX); valuta non indicata | Una TV, SDR e HDR |
| Stati Uniti, [Sound & Vision](https://www.soundandvision.com/content/calibrate-your-tv) | "Raramente meno di 300 dollari qualche anno fa" | La stima di un giornalista, non un listino |
| Italia, [MediaWorld](https://www.mediaworld.it/it/service/calibrazione-tv) | 89,99 € in negozio, da 129,99 a 139,99 € a domicilio | Un servizio del negozio |
| Francia, [Darty](https://leclaireur.fnac.com/article/676590-coupe-du-monde-comment-calibrer-votre-tv-chez-darty/) | 99 € | Solo alcuni modelli OLED |

⚠️ Un servizio in negozio da 90 € e una visita da 500 dollari non sono lo stesso lavoro. Chiedi tre cose: quale strumento e quale programma usano, se fanno anche HDR e Dolby Vision, e se ti danno un rapporto con le misure di **prima e dopo**.

💬 Ha senso per una TV costosa in una stanza buia. Con una TV economica è meglio mettere quei soldi nella prossima TV o nell'audio. Le TV recenti di fascia alta sono spesso già fedeli nella loro modalità migliore ([Tom's Guide](https://www.tomsguide.com/tvs/is-a-professional-tv-calibration-worth-it-read-this-first)).

## Ogni quanto

- **TV nuova:** usala per qualche settimana prima di misurare, così si assesta 💬 ([Sound & Vision](https://www.soundandvision.com/content/calibrate-your-tv)).
- **A occhio (livello 1):** ripeti dopo un aggiornamento del firmware, dopo un ripristino o se qualcosa sembra sbagliato. Gli aggiornamenti possono cambiare una modalità immagine. 💬
- **Con uno strumento o il telefono:** in casa una volta all'anno basta e avanza. 💬 Lo stesso articolo dice che dopo qualche mese le impostazioni possono non essere più perfette, e che non c'è da preoccuparsene.
- **Conserva una foto delle impostazioni.** Così un ripristino ti costa cinque minuti.

❓ Non abbiamo trovato misure pubblicate, a lungo termine, di come cambia il colore sulle TV attuali.

## Ordine consigliato

1. Impostazioni di base ([avvio rapido](../QUICK-START.md)).
2. [Nero, bianco e nitidezza](#immagini-di-prova-per-nero-e-nitidezza) con le immagini di prova.
3. Bilanciamento del bianco a 2 punti, con un telefono o uno strumento.
4. 10 o 20 punti e gamma, se le letture mostrano errori.
5. Colori (CMS), solo con le letture e solo se gli errori sono evidenti.
6. Lo stesso per HDR10 e Dolby Vision, per quanto la TV lo permette.
7. Un film che conosci, qualche minuto per gli occhi e una foto delle impostazioni finali.
