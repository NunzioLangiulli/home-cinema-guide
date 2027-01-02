# Atmos e altri filmati

> Filmati di altri per quello che i nostri file non coprono: Dolby Atmos, DTS:X, trailer, e file a molti bitrate. Le nostre prove sono spiegate in [File di prova](../16-test-files.md), le etichette nella [pagina iniziale](../../README.md#etichette-di-affidabilità).

## Che cosa fare

1. **Per provare l'Atmos,** scarica da Dolby il filmato con le voci e aprilo come i nostri file. Il display della soundbar deve dire *Dolby Atmos*.
2. **Oppure guarda un film in Atmos** su Netflix o Apple TV: così provi anche l'app.
3. **Per un formato che qui manca,** guarda [l'ultima tabella](#formati-che-mancano-nel-nostro-pacchetto).

## Filmati Atmos e DTS:X

**Dolby Atmos e DTS:X.** I filmati buoni appartengono a Dolby e a DTS, che non permettono ad altri di distribuirli. Quindi ecco i link:

| Formato | Filmato | Come averlo |
|---|---|---|
| **Atmos** | [Voci che nominano ogni diffusore, 1080p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1920x1080p_25fps_h265_6ch_640kbps_ddp_joc.mp4) (32 MB) · [lo stesso in 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (32 MB) | Download diretto da Dolby |
| **Atmos, sincronia** | [Immagine e suono insieme, 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/AVSync_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (15 MB) | Download diretto da Dolby |
| **Atmos in TrueHD** | [Trailer di Dolby](https://www.demolandia.net/cinema/dolby-demo-trailers-hd.html): *Amaze*, *Audiosphere* | Scegli il filmato nella pagina di Demolandia |
| **DTS:X** | [Trailer di DTS](https://www.demolandia.net/cinema/dts-demo-trailers-hd.html): *DTS X Object Emulator* (101 MB), *DTS:X Out of the Box* | Scegli il filmato nella pagina di Demolandia |

⚠️ Dolby permette di usare i suoi filmati solo per le proprie prove, e non di passarli ad altri ([licenza](https://ott.dolby.com/spott_releases/eula.html)). Va bene anche un film in Atmos su Netflix o Apple TV.

**Non possiamo creare un Atmos nostro?** ⚠️ Programmi gratuiti sanno scriverlo, ma TV e soundbar possono rifiutarlo. Il vero Atmos in Dolby Digital Plus contiene una specie di firma, fatta con una chiave segreta. Senza firma, l'autore di uno di questi programmi ha ottenuto il silenzio da un iPhone ([JOCForge](https://github.com/chyinan/JOCForge)), e l'autore di un altro avverte che i decoder di Dolby riproducono gli oggetti solo con quella firma ([ICL Forge](https://github.com/iainchesworthlabs/iclforge)). Una prova che fallisce su una soundbar sana è peggio di nessuna prova.

## Altri filmati di prova

Queste sono le raccolte più usate per questo tipo di prove. ✅ Link controllati il 1 gennaio 2027. Non abbiamo provato tutti i file che contengono.

| Raccolta | Che cosa contiene | Note |
|---|---|---|
| [Kodi samples](https://kodi.wiki/view/Samples) | Quasi tutto: Atmos, TrueHD 7.1, DTS-HD MA e HRA, DTS:X, HDR10+, Dolby Vision, VC-1, 3D | L'elenco di riferimento. I file sono su Mega e Google Drive, raccolti dagli utenti; alcuni vengono da dischi |
| [Jellyfin test videos](https://repo.jellyfin.org/test-videos/) | H.264, HEVC, AV1, HDR10, HLG, Dolby Vision 5 e 8.1, da 3 Mbps fino a un 4K pesantissimo | I migliori per provare **quanti dati** reggono TV e box. Licenza libera (CC BY-SA 4.0) |
| [Demolandia](https://www.demolandia.net/cinema.html) | I trailer di Dolby, DTS e THX mostrati nei cinema e nei negozi; [video 4K](https://www.demolandia.net/4k-video-test.html) dei produttori di TV | Di proprietà dei rispettivi titolari |
| [FF Pictures](https://ff.de/hdr10plus-metadata-test/) | Un minuto di HDR10+ con appunti esagerati | La stessa idea del nostro file A/B, con immagini reali |
| [Netflix Open Content](https://opencontent.netflix.com/) | Cortometraggi in HDR, Dolby Vision e Atmos, in qualità da studio | Licenza libera (CC BY 4.0). File molto grandi, per esperti |
| [Trinnov trailers](https://hub.trinnov.com/trailers) | Trailer in Atmos, DTS:X e Auro-3D | Di un produttore di processori per il cinema |
| [The Digital Theater](https://thedigitaltheater.com/) | Trailer in Atmos, DTS:X e IMAX | Gestito da appassionati |

## Formati che mancano nel nostro pacchetto

| Formato | Dove | Che cosa deve comparire |
|---|---|---|
| **Atmos in Dolby Digital Plus** | I filmati di Dolby [qui sopra](#filmati-atmos-e-dtsx); Kodi samples, sezione sull'Atmos (*EAC3-JOC*) | *Dolby Atmos* |
| **Atmos in TrueHD** | Kodi samples o Demolandia (*Amaze*, *Audiosphere*) | *Dolby Atmos* o *Atmos/TrueHD* |
| **DTS-HD Master Audio, 7.1** | Kodi samples (*channel check*) | *DTS-HD MA* o *DTS-HD Master* |
| **DTS-HD High Resolution** | Kodi samples | *DTS-HD HRA* o *DTS-HD Hi Res* |
| **DTS:X** | Demolandia o Kodi samples (*object emulator*) | *DTS:X* |
