# Copiare e riprodurre i file

> Come portare i file di prova sulla TV o sul box, quale lettore usare, e come tenere un video sullo schermo mentre cambi un'impostazione. Le prove sono spiegate in [File di prova](../16-test-files.md), le etichette nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. **[Scarica lo ZIP](https://nunziolangiulli.github.io/home-cinema-guide/assets/test-pack/home-cinema-test-pack.zip)** ed estrai i file.
2. Copia la cartella su una chiavetta USB, o mandala via Wi-Fi nella memoria del box. La memoria è il posto migliore.
3. Apri i file con il lettore che usi per i film, e attiva il suo adattamento della frequenza e la ripetizione.

## Copiare i file

| Modo | Adatto a | Come si fa |
|---|---|---|
| **Chiavetta USB** | Qualsiasi TV | Formattala in FAT32 (funziona quasi ovunque) o exFAT (TV e box recenti). Copia la cartella, inserisci la chiavetta, apri il lettore multimediale |
| **LocalSend** | Google TV e box Android | App gratuita. Installala sul telefono o sul computer **e** sulla TV, sulla stessa rete Wi-Fi. Scegli *Invia › Cartella* (Send › Folder) e seleziona la TV |
| **Rete** | TV e box con Kodi o un lettore simile | Condividi la cartella da un computer e aprila nel lettore |
| **Link** | Box con un browser o con l'app *Downloader* | Scrivi l'indirizzo di un singolo file |

**Perché la memoria interna è meglio.** Una chiavetta lenta può far andare a scatti un video, e daresti la colpa al codec. ✅ LocalSend salva nella memoria interna della TV, se non scegli un'altra cartella ([LocalSend, richiesta 1299](https://github.com/localsend/localsend/issues/1299)). Il pacchetto pesa circa 217 MB da scaricare e 337 MB dopo l'estrazione.

❓ Sulle TV LG e Samsung non abbiamo trovato un modo ufficiale di copiare video nella memoria interna. Lì usa una chiavetta: i nostri file sono piccoli, e quasi tutte sono abbastanza veloci.

⚠️ **Non mandare i file con WhatsApp, come foto su Telegram o tramite un sito di video.** Li comprimono di nuovo e tolgono l'HDR. Non va bene nemmeno la duplicazione dello schermo.

## App per la riproduzione

Il lettore conta quanto la TV.

- **Hai fretta e usi un box Google TV?** Usa Just Player per i dieci passi, con *Corrispondenza automatica della frequenza dei fotogrammi* e la ripetizione attive. Usa Kodi per i formati audio. 💬
- **Il lettore multimediale della TV** è quello giusto per i formati della TV.
- **Su un box Android, Kodi** è un buon inizio: decodifica in hardware, inoltra l'audio ed è gratuito. Attiva *Consenti passaggio senza conversione* (Allow passthrough) e i formati della tua soundbar ([impostazioni](../15-audio-formats.md#se-il-formato-non-arriva)), e *Regola la frequenza di aggiornamento dello schermo* (Adjust display refresh rate) per i file del movimento: *All'avvio / arresto*.
- **VLC** apre quasi tutto, ma può decodificare con il processore, senza il chip video. Un file che funziona in VLC può comunque non essere supportato dalla TV o dal box. Per i file del movimento attiva *Verifica frequenza di aggiornamento schermo*. 💬
- **Just Player** è un piccolo lettore gratuito per box Android. Resta aperto quando un video finisce, e poi propone il file successivo della cartella.
- **Netflix, YouTube e le altre app** hanno un lettore proprio. Se un formato funziona qui, la TV lo sa leggere; l'app deve comunque offrirlo.

## Consigli per la riproduzione

Ogni video dura abbastanza da leggerlo e cambiare un'impostazione: da uno a tre minuti dove c'è qualcosa da regolare, da mezzo minuto a un minuto dove basta guardare o ascoltare. Quattro abitudini ti evitano di farli ripartire:

- **Per le impostazioni della TV usa il telecomando della TV:** il menu si apre sopra il video. Per quelle del box devi uscire dal video e farlo ripartire.
- **Metti in pausa solo le immagini ferme:** da 0.1 a 0.5, da 1.3 a 1.5, da 2.1 a 2.4, 2.7, 2.9, 2.10 e da 5.1 a 5.4. Negli altri la prova è il cambiamento o il movimento. ❓ Su alcune TV e su alcuni box i comandi coprono il testo, o parte il salvaschermo: allora fai ripetere il video.
- **Fai ripetere il video.** In quasi tutti la fine si collega all'inizio, quindi la ripartenza si nota appena.
- **Aspetta l'immagine.** Quando cambia il formato, la TV può restare nera per qualche secondo. I video mostrano tutto dalla prima immagine all'ultima, quindi perdi poco.

| Lettore | Ripetizione | Quando un video finisce | Conviene attivare |
|---|---|---|---|
| **[Just Player](https://github.com/moneytoo/Player)** | Tieni premuto l'ingranaggio per aprire le impostazioni, attiva *Attiva/diattiva la ripetizione* (scritto così nell'app), riavvia l'app: compare il pulsante per ripetere | Resta aperto | *Corrispondenza automatica della frequenza dei fotogrammi* (Auto frame rate matching): di serie è spenta |
| **[VLC](https://docs.videolan.me/vlc-user/android/3.X/en/video/video_player.html)** | *Ripeti*, nelle opzioni del lettore | Torna all'elenco ❓ | *Verifica frequenza di aggiornamento schermo* (Match display refresh rate), nelle impostazioni *Video*: di serie è spenta. Dalla versione 3.5.4 |
| **Kodi** | Nella finestra della playlist, non fra i pulsanti del video | Torna all'elenco | *Ritardo dopo cambio frequenza di aggiornamento*, circa 5 secondi, se l'inizio è sempre nero (livello delle impostazioni *Avanzato* o *Esperto*) |

❓ Lo abbiamo letto nei documenti e nel codice dei tre lettori; non lo abbiamo provato su una TV.
