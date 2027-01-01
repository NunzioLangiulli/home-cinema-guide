# Privacy: ACR e smart TV

> Che cosa può raccontare di te una smart TV a chi l'ha prodotta, come fermarla e che cosa dice la legge in Europa e negli Stati Uniti. Ogni fonte è valutata nella [bibliografia](../sources/bibliography.md); le etichette sono spiegate nella [pagina iniziale](../README.md#come-leggere-le-etichette-di-affidabilità).

## Che cosa fare

Scegli fin dove vuoi arrivare. Ogni livello si aggiunge al precedente.

| Impegno | Che cosa fare | Che cosa risolve |
|---|---|---|
| **5 minuti** | Nei menu della TV disattiva il riconoscimento dei contenuti, gli annunci personalizzati, la parola di attivazione vocale e HbbTV | Gran parte del tracciamento del produttore, su molte marche. Le app tracciano [per conto loro](#app) |
| **15 minuti** | Sposta la TV sulla **rete ospiti** del router | La TV non vede più telefoni, computer e dischi di rete |
| **Una volta per tutte** | Tieni la TV **offline** e guarda tutto da un box esterno | La TV non manda più nulla, qualunque cosa dicano i suoi menu |

**Il livello da 5 minuti, passo per passo:**

1. Durante la prima configurazione accetta solo le condizioni indicate come **obbligatorie**. Attenzione ai pulsanti "seleziona tutto".
2. Cerca il **riconoscimento dei contenuti (ACR)** nel menu della privacy e disattivalo. Raramente si chiama così: guarda i [nomi dei menu per marca](../settings/names-by-brand.md#privacy-riconoscimento-dei-contenuti-acr).
3. Disattiva gli **annunci personalizzati**. Se la TV ha un **ID pubblicità**, eliminalo o reimpostalo.
4. Se non usi mai i comandi vocali, disattiva la **parola di attivazione** oppure spegni il microfono con il suo interruttore.
5. In Europa disattiva **HbbTV**, il servizio "premi il tasto rosso" dei canali TV. Perdi i contenuti interattivi dei canali. [Perché](#hbbtv-il-tasto-rosso).
6. Dopo ogni aggiornamento **ricontrolla**. I menu cambiano posto e possono comparire nuove condizioni.

⚠️ **Su Samsung, Vizio e Roku l'interruttore potrebbe non bastare.** Uno studio del 2026 ha trovato traffico di tracciamento anche dopo il rifiuto ([risultati](#disattivarlo-funziona)). Con queste marche valuta il livello offline.

![Tre modi di collegare una TV. Sulla rete principale raggiunge internet e gli altri tuoi dispositivi, sulla rete ospiti solo internet, offline nessuno dei due: al suo posto va online un box collegato alla TV](../assets/charts/tv-network.svg)

Il disegno è semplificato. Due note pratiche:

- **Rete ospiti:** di solito non puoi più trasmettere alla TV da un telefono che sta sulla rete principale. Quando ti serve, collega anche il telefono alla rete ospiti ([CleanYourTV](https://cleanyour.tv/not-android)).
- **TV offline:** stacca il cavo di rete e cancella il Wi-Fi salvato nel menu della TV. Le TV Roku hanno bisogno di internet una volta, per l'attivazione ([CleanYourTV](https://cleanyour.tv/not-android)). Un box come Apple TV, un lettore Google TV o una console ti ridà le app. Ha però le sue impostazioni di privacy: controlla anche quelle. Una TV offline non riceve nemmeno gli aggiornamenti e non ha HbbTV.

## CleanYourTV: il progetto della comunità da seguire

[**CleanYourTV**](https://cleanyour.tv/) ([GitHub](https://github.com/Gathin23/cleanyourtv), licenza MIT) è il nostro riferimento pratico principale. Segui i suoi passaggi per la tua TV: i menu cambiano più in fretta di questa pagina. È nato nell'ottobre 2026 ed elenca configurazioni provate per **568 modelli di TV di 156 marche** (controllato il 30 dicembre 2026).

| La tua TV | Che cosa offre |
|---|---|
| **Samsung, LG, Roku, Vizio, Hisense VIDAA, Fire TV** | Una [guida passo per passo](https://cleanyour.tv/not-android) da seguire con il telecomando. Non si installa nulla e ogni passaggio si può annullare. Tre livelli: menu, rete ospiti, blocco DNS |
| **Android TV e Google TV** (Sony, TCL, Xiaomi, alcune Philips e Hisense…) | Un computer si collega alla TV e spegne le app di tracciamento e pubblicità. Le disattiva, non le cancella, e un comando le riporta indietro |

**Blocco DNS** significa che la tua rete si rifiuta di cercare gli indirizzi dei server di tracciamento noti. Aiuta, ma ferma solo i server in elenco. Gli autori dello studio del 2026 [più sotto](#disattivarlo-funziona) pubblicano un breve [elenco di server ACR](https://github.com/IlgarNEU/Watching-the-Watchers/tree/main/Blocklist). Nel loro laboratorio bloccarli non ha disturbato le TV.

⚠️ **Prima di usare il metodo per Android:**

- Richiede il **debug di rete (ADB)**, una modalità per sviluppatori che permette a un computer di comandare la TV. Il progetto avverte che la connessione non è cifrata e che su alcune TV potrebbe usarla qualsiasi dispositivo della tua rete. **Disattivala quando hai finito.**
- La procedura rapida lascia che un **assistente di programmazione basato sull'IA** esegua comandi sulla tua TV. Prima leggi le [istruzioni che segue](https://github.com/Gathin23/cleanyourtv/blob/main/PROMPT.md) e conserva il backup che crea.
- **Gli aggiornamenti possono riportare le app.** Il progetto ha uno script per controllare. Modificare il software può anche avere effetti sulla garanzia.
- **Attenzione alle copie.** Il progetto dice che cleanyourtv.com, clean-your-tv.net e le app negli store non sono suoi.

💬 Il nostro parere: codice aperto, passaggi reversibili, limiti dichiarati con onestà e il consiglio di non fare il *root* della TV, cioè di non sbloccarne il sistema, ne fanno un buon riferimento. Resta un giovane progetto della comunità, non una verifica indipendente.

## Che cos'è l'ACR

L'**ACR** (*automatic content recognition*, riconoscimento automatico dei contenuti) è una funzione che capisce che cosa stai guardando. L'idea è la stessa dell'app Shazam. La TV riduce un istante di immagine o di suono a un codice breve, l'**impronta**. Un server la confronta con un archivio di programmi noti.

![Come funziona il riconoscimento dei contenuti. La TV trasforma immagine o suono in un'impronta. L'impronta, il codice della TV, l'ora, l'ingresso in uso e il tuo indirizzo internet vanno a un server, che trova il titolo e lo aggiunge a una cronologia di visione](../assets/charts/acr-flow.svg)

Schema semplificato. Che cosa esce dalla TV lo sappiamo dalla [descrizione della stessa LG](https://www.lg.com/global/newsroom/news/statements/statement-understanding-privacy-on-lg-smart-tvs/) e dai [messaggi di una TV Hisense](https://github.com/gwerneckp/vidaa-tv-spyware), letti da un ricercatore. Le altre marche li cifrano, quindi dall'esterno nessuno può leggerne i dettagli.

Tre cose da sapere:

- **Funziona anche sull'HDMI**, su quasi tutte le marche. La TV guarda ciò che mostra, da qualunque parte arrivi: un decoder, una console, un lettore di dischi. La divisione pubblicitaria di Samsung lo vende come riconoscimento "a livello del vetro" ([guida per gli inserzionisti](https://iabcanada.com/wp-content/uploads/2022/09/Samsung-Ads-ACR-Guide-CA.pdf)). In una prova del 2026 solo Roku e Vizio non tracciavano l'HDMI.
- **Non è il microfono.** Alcune marche usano l'immagine, altre il suono che la TV stessa sta riproducendo.
- **L'impronta non contiene il film.** Conta il risultato: un elenco di ciò che si guarda in casa tua, e quando.

<details markdown="1">
<summary>Per esperti: impronte, marche e origini</summary>

- **Immagine o suono?** ✅ Secondo uno studio del 2026, Samsung e Sony (Samba TV) si basano sull'immagine; LG e VIDAA, il sistema di Hisense, sul suono. La TV VIDAA provata era una Supersonic. Con contenuti senza audio il traffico di LG è calato del 97,3 % ([Watching the Watchers](https://watchingthewatchers.github.io/watchingthewatchers/)). Roku dice di campionare i pixel ([pagina di assistenza](https://support.roku.com/article/115005739288)).
- **Ogni quanto?** ✅ Nel 2024 LG mandava dati ogni 15 secondi e Samsung ogni minuto. I loro documenti parlano di un campione ogni 10 ms e ogni 500 ms ([IMC 2024](https://arxiv.org/abs/2409.06203)).
- **Che cosa c'è nel messaggio?** ✅ Su una TV Hisense venduta nel Regno Unito: 72 bit ogni 0,26 secondi circa, spediti ogni 2,7 secondi con il codice del dispositivo, il nome dell'app, l'ingresso e l'ora ([analisi](https://github.com/gwerneckp/vidaa-tv-spyware); una sola TV, senza revisione scientifica).
- ⚠️ Il ***perceptual hashing***, cioè un'immagine ridotta a 32 × 32 punti e a 64 bit, è un esempio didattico di un metodo possibile ([video 03:43](https://youtu.be/t_GK06_3UY8?t=223); [pHash](https://www.phash.org/docs/design.html)). I produttori non pubblicano il loro. Il metodo di Shazam invece è pubblico: [Wang, 2003](https://www.ee.columbia.edu/~dpwe/papers/Wang03-shazam.pdf).
- 🎬 Un video ha misurato circa 1 KB al minuto. ⚠️ Non è un dato generale: la TV LG dello studio del 2024, mentre riceveva i canali dall'antenna, scambiava circa 79 KB al minuto con i server.
- **Origini:** Zeev Neumeier fondò Cognitive Networks, poi diventata Inscape e comprata da Vizio ([TVREV](https://www.tvrev.com/news/zeev-neumeier-inscape-vizio-tv-analytics-interview)). LG usa i server di Alphonso ([IMC 2024](https://arxiv.org/abs/2409.06203)), Sony propone Samba TV. 🎬 Come archivio di riferimento viene citato Gracenote ([video 08:03](https://youtu.be/t_GK06_3UY8?t=483)).

</details>

## Che cosa mostrano le misure

✅ Nel 2024 ricercatori di UCL, UC Davis e Universidad Carlos III hanno registrato il traffico di una Samsung e di una LG, nel Regno Unito e in California ([Anselmi et al., ACM IMC 2024](https://arxiv.org/abs/2409.06203)).

![Kilobyte all'ora scambiati con i server ACR. Nel Regno Unito la TV LG è arrivata a 4.760 con l'antenna e a 4.297 via HDMI, contro circa 265 negli altri casi. La Samsung è arrivata a 750 e 387. Negli Stati Uniti erano tracciati anche i canali gratuiti, con 4.948 sulla LG](../assets/charts/acr-traffic.svg)

Fonte: tabelle 2 e 4 dello studio, con accesso all'account e tracciamento accettato. Per Samsung abbiamo sommato i suoi server ACR. I dati sono contati in entrambe le direzioni; meno kilobyte non vuol dire meno dettagli.

- **Antenna e HDMI** hanno generato il traffico maggiore in entrambi i paesi.
- **I canali gratuiti del produttore** (Samsung TV Plus, LG Channels) erano tracciati negli Stati Uniti, non nel Regno Unito.
- **Netflix, YouTube, schermo condiviso e schermata Home:** molto meno traffico. Gli autori concludono che lì non partono impronte. ⚠️ È una loro deduzione, perché i dati sono cifrati, e piccoli contatti regolari continuavano.
- **Entrare o uscire dall'account** non ha cambiato nulla di sostanziale.

### Disattivarlo funziona?

Dipende dalla marca. Nello studio del 2024 il rifiuto ha fermato ogni contatto con i server ACR. Uno studio più ampio ha poi provato 12 TV vendute negli Stati Uniti, con 30 prove per ogni caso ([Watching the Watchers](https://watchingthewatchers.github.io/watchingthewatchers/), Northeastern University, in corso di pubblicazione a PoPETs 2027).

| Sistema | Dopo il rifiuto |
|---|---|
| LG, Sony (Google TV), Fire TV, VIDAA (usato da Hisense; la TV provata era una Supersonic) | ✅ Il traffico di tracciamento si è fermato |
| **Samsung** | ⚠️ Il traffico c'era ancora in 41 prove su 60 con l'antenna, 18 su 30 con l'HDMI e 30 su 30 con i suoi canali gratuiti |
| **Vizio** | ⚠️ Nessun cambiamento visibile |
| **Roku** | ⚠️ L'interruttore non riguarda il servizio di streaming della stessa Roku |

**Come leggerlo:** il traffico è cifrato, quindi è "compatibile con" un tracciamento, ma non lo dimostra. ⚠️ Samsung e Vizio contestano questa lettura, secondo [articoli di stampa](https://anoni.net/news/en/2026/11/tv-acr/). Le TV erano vendute negli Stati Uniti; ❓ nessuno ha ancora ripetuto la prova su modelli europei.

**Un'altra trappola.** Su una TV Hisense venduta nel Regno Unito, disattivare *Personalised Ads* (annunci personalizzati) non ha fermato le impronte. A fermarle, nel giro di un secondo, è stata la revoca del consenso a *Enhanced Viewing Service* ([analisi](https://github.com/gwerneckp/vidaa-tv-spyware); ne parla anche [Malwarebytes](https://malwarebytes.com/blog/privacy/2026/12/check-this-setting-to-stop-your-hisense-tv-from-sharing-viewing-data)).

<details markdown="1">
<summary>Per esperti: limiti, server e altri risultati</summary>

- **Studio del 2024:** due TV, registrazioni di un'ora. I server ACR sono stati riconosciuti dalle lettere "acr" nel nome. Le TV nel Regno Unito contattavano server ad Amsterdam e Londra, più un server di log Samsung a New York.
- **Studio del 2026:** 12 TV, 10 produttori, 8 sistemi, 5.943 esperimenti. Nessun ACR trovato sulle TV Xumo, Hisense Google TV e TCL Google TV provate, né su una Sony più vecchia. Questo non dice nulla su altri modelli o anni.
- **Che cosa era tracciato nel 2026:** l'antenna su tutti e sette i sistemi con ACR; l'HDMI su Samsung, LG, Sony, Fire TV e VIDAA; Netflix e YouTube su nessuno. Tubi, un servizio gratuito con pubblicità, era tracciato su Samsung, Sony e VIDAA: un'app non è sempre al riparo.
- **VIDAA** mandava i dati senza cifrarli. Un server aperto ha esposto 57 milioni di risultati di oltre un milione di TV in circa tre ore. Ora il server chiede le credenziali di accesso, ma i messaggi non sono ancora cifrati.
- **I canali gratuiti di Vizio** rivelavano in chiaro i titoli dei programmi a un'azienda esterna, con o senza il rifiuto.
- **Nomi:** cinque degli otto sistemi non chiamano l'interruttore "riconoscimento dei contenuti".

</details>

## Gli altri modi in cui una TV ti traccia

### App

Ogni app ha la sua informativa sulla privacy e i suoi tracciatori. L'interruttore dell'ACR non li tocca. ✅ Nel 2019 ricercatori di Princeton hanno esaminato più di 2.000 app: il 69 % di quelle su Roku e l'89 % di quelle su Fire TV contattavano tracciatori noti ([Mohajeri Moghaddam et al., ACM CCS 2019](https://mlab.engineering.nyu.edu/static/ccs-19.pdf); letto il riassunto). Le cifre sono vecchie, il meccanismo no.

### HbbTV, il tasto rosso

Con **HbbTV** i canali europei aprono pagine web sulla tua TV: programmi da rivedere, notizie, giochi. Come sul web, quelle pagine possono contenere tracciatori.

✅ Uno studio su 36 canali di cinque paesi ha scoperto che tutti contattavano almeno un tracciatore, 26 prima di chiedere il consenso ([Tagliaro et al., NDSS 2023](https://www.ndss-symposium.org/wp-content/uploads/2023/02/ndss2023_f102_paper.pdf)). **In Italia 15 dei 20 canali provati lo facevano prima del consenso, e 6 non mostravano alcuna informativa sulla privacy.** I dati sono del 2021-2022.

✅ Uno studio successivo su oltre 350 canali, per lo più in tedesco, ha visto che gli avvisi sul consenso spingono gli spettatori verso "accetta" ([Böttger et al., IEEE/IFIP DSN 2025](https://norbert-pohlmann.com/wp-content/uploads/2025/09/480-Privacy-from-5-PM-to-6-AM-Tracking-and-Transparency-Mechanisms-in-the-HbbTV-Ecosystem-Prof-Norbert-Pohlmann.pdf)). HbbTV ha bisogno di internet: offline non può mandare nulla.

### ID pubblicità

È un numero che identifica la tua TV presso gli inserzionisti, così le app possono riconoscerla. Puoi reimpostarlo o eliminarlo. Su Google TV: Impostazioni › Privacy › Annunci › Elimina ID pubblicità (*Delete advertising ID*) ([Google](https://support.google.com/googletv/answer/13392198?hl=en)). Vedrai ancora annunci, ma non basati su quell'ID.

### Voce e rete di casa

- **Voce:** su LG questa funzione richiede un consenso a parte, e LG dice che di fabbrica è disattivata ([dichiarazione](https://www.lg.com/global/newsroom/news/statements/statement-understanding-privacy-on-lg-smart-tvs/)). ⚠️ Nel settembre 2026 Gamers Nexus ha segnalato sulle TV LG trascrizioni della voce e scansioni della rete di casa ([video](https://www.youtube.com/watch?v=6IFVTcM28KA)). LG nega di registrare in standby e dice che cercare gli altri dispositivi è una funzione normale. Non abbiamo verificato le condizioni della prova.
- **Rete:** una TV può elencare i dispositivi che ha intorno. È per questo che serve la rete ospiti.

## Chi usa i dati, e perché

I dati di visione servono a scegliere la pubblicità da mostrare in casa tua, a misurare se uno spot ha funzionato e a vendere dati di ascolto.

- **Roku guadagna con la pubblicità e i servizi, non con gli apparecchi.** ✅ Gli apparecchi sono in perdita e l'utile viene dalla piattaforma ([relazione annuale 2025](https://image.roku.com/bWFya2V0aW5n/Roku-2025-Form10-K.pdf); [video 20:02](https://youtu.be/t_GK06_3UY8?t=1202)).
- **Samsung li vende anche in Europa.** Nel 2020 la sua divisione pubblicitaria dichiarava oltre 30 milioni di TV "abilitate agli annunci" in sette paesi europei, Italia compresa, e in Russia. Descriveva anche l'ACR, nelle case che avevano dato il consenso ([Samsung Ads Europe](https://images.samsung.com/is/content/samsung/assets/be/p6_gro2/p6_initial_info/pdf/Samsung_Ads_Consumer_QA_EU-FINAL_3.25.20.pdf)).
- **Disattivare l'ACR non cancella il passato.** Roku dice di conservare ciò che ha raccolto mentre la funzione era attiva ([pagina di assistenza](https://support.roku.com/article/115005739288)).
- ⚠️ I margini che a volte si citano per la pubblicità di LG sono la stima di un video, non dati pubblicati ([video 21:41](https://youtu.be/t_GK06_3UY8?t=1301)).
- **Fox sta comprando Roku.** L'accordo, da circa 22 miliardi di dollari, è stato annunciato il 15 giugno 2026 ([Fox Business](https://foxbusiness.com/markets/fox-corporation-announces-22b-acquisition-roku-landmark-streaming-live-tv-deal), di proprietà dell'acquirente). ⚠️ Non è concluso: gli azionisti l'hanno approvato nell'ottobre 2026, il Dipartimento di Giustizia americano lo sta ancora esaminando e la chiusura è prevista nella prima metà del 2027 ([TheWrap](https://www.thewrap.com/industry-news/deals-ma/fox-roku-acquisition-shareholders-approved/)).

## I tuoi diritti in Europa

**Questa sezione dà informazioni generali, non è una consulenza legale.**

### In breve

- **Per tracciarti serve prima il tuo consenso.** Il silenzio o una casella già spuntata non valgono.
- **Puoi dire di no e puoi cambiare idea.** Revocare il consenso deve essere facile quanto darlo.
- **Puoi chiedere i tuoi dati** e chiederne la cancellazione. L'azienda ha un mese per rispondere; nei casi complessi può prendersene altri due.
- **Puoi presentare un reclamo** all'autorità del tuo paese. In Italia è il [Garante per la protezione dei dati personali](https://www.garanteprivacy.it/).

**Come chiedere:** scrivi al contatto privacy indicato nell'informativa della TV. Chiedi una copia dei dati di visione collegati alla tua TV, a chi sono stati comunicati e la loro cancellazione. Indica il numero di serie e l'ID pubblicità, se li trovi.

### Che cosa dice la legge

| Norma | Che cosa dice | In vigore |
|---|---|---|
| [Direttiva ePrivacy, articolo 5, paragrafo 3](https://eur-lex.europa.eu/eli/dir/2009/136/oj) | Per leggere o archiviare informazioni sul tuo dispositivo serve un consenso informato, a meno che l'operazione non sia strettamente necessaria per un servizio che hai chiesto | Sì, attraverso le leggi nazionali. In Italia: articolo 122 del Codice in materia di protezione dei dati personali (Codice privacy) |
| [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | Il consenso deve essere libero, specifico, informato e dato con un'azione chiara (articoli 4 e 7). Diritto di accesso, di cancellazione e di reclamo (articoli 15, 17 e 77) | Sì |
| [Data Act](https://eur-lex.europa.eu/eli/reg/2023/2854/oj) (regolamento sui dati) | Puoi ottenere i dati generati dai tuoi prodotti connessi | Dal 12 settembre 2025 |

⚠️ **Il Data Act probabilmente non copre quello che guardi.** La Commissione usa proprio una TV connessa come esempio: i dati sulla luminosità dello schermo rientrano, il film no ([spiegazione](https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained)). Anche il considerando 16 esclude i dati generati durante la riproduzione dei contenuti. Per la tua cronologia di visione usa il GDPR.

### Che cosa è interpretazione

**La regola sul consenso vale per l'ACR?** Molto probabilmente sì, ma nessun documento europeo che abbiamo trovato lo nomina.

- ✅ Le autorità europee per la protezione dei dati mettono le **TV connesse** tra i dispositivi protetti dalla regola. Aggiungono che anche i dati prodotti su un dispositivo e poi mandati fuori contano come "ottenere l'accesso" ([EDPB, linee guida 2/2023](https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf), punti 17, 52 e 53).
- L'ACR fa esattamente questo. Il passaggio da quei punti all'ACR è **una nostra deduzione**.
- Le linee guida spiegano come le autorità leggono la legge. L'ultima parola spetta ai giudici.

### Che cosa hanno fatto le autorità

| Paese | Decisione | Che cosa significa per una TV |
|---|---|---|
| Paesi Bassi, 2013 | L'autorità accertò che le TV Philips (TP Vision) registravano visione, app e siti web con informazioni scarse e senza un consenso valido ([rapporto, in olandese](https://autoriteitpersoonsgegevens.nl/sites/default/files/downloads/pb/pb_20130822-persoonsgegevens-smart-tv.pdf)) | L'autorità definì delicati i dati di visione: compongono un ritratto dettagliato di una persona |
| Italia, 2015 | Il Garante esaminò un servizio Mediaset su un decoder connesso ([provvedimento](https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/4015426), in italiano) | I dati di visione collegati a un dispositivo sono dati personali, **anche se l'identificativo è mascherato**. Il consenso va ottenuto prima |
| Francia, 2019 | La CNIL pubblicò [consigli sulle TV connesse](https://cnil.fr/fr/televiseurs-connectes-les-conseils-de-la-cnil) (in francese) | Devono dirti le finalità e i partner, e devi poter rifiutare |
| Germania, 2020 | L'autorità per la concorrenza esaminò circa 20 produttori ([comunicato stampa](https://www.bundeskartellamt.de/SharedDocs/Meldung/EN/Pressemitteilungen/2020/01_07_2020_SU_Smart-TVs.html)) | Quasi tutte le informative avevano difetti gravi e violavano il GDPR. Era un'indagine conoscitiva, non una sanzione |
| Italia, 2021 | [Linee guida del Garante su cookie e altri strumenti di tracciamento](https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9677876) (in italiano) | Riguardano anche gli oggetti connessi e il *fingerprinting* "passivo" |

❓ Non abbiamo trovato **nessuna decisione europea o italiana sull'ACR in sé**, fino al 30 dicembre 2026. In Portogallo un'associazione di consumatori ha portato LG in tribunale; la causa è aperta ([teltarif](https://www.teltarif.de/en/lg-klage-verbraucherschutz-lauschangriff/news/107393.html)).

### L'ACR è attivo sulle TV europee?

- **Regno Unito:** sì, misurato su LG e Samsung nel 2024 e su una Hisense nel 2026.
- **UE:** ❓ non abbiamo trovato misure indipendenti su una TV venduta in Italia o altrove nell'UE. LG dice che l'ACR è disattivato di fabbrica e non è disponibile in tutti i mercati, ma non li elenca ([dichiarazione](https://www.lg.com/global/newsroom/news/statements/statement-understanding-privacy-on-lg-smart-tvs/)).
- **Philips:** l'informativa sulle TV Android dice che l'ACR è disattivato di fabbrica e gestito da un'azienda esterna, Inscape ([TP Vision, in italiano](https://www.tpvision.com/pdf/androidtv/Privacy%20e%20Smart%20TV%20%28Italian%29.pdf), aprile 2018). ❓ Non sappiamo se sia ancora così.

Quindi controlla i menu anche se vivi nell'UE. Se l'interruttore c'è, spegnilo.

<details markdown="1">
<summary>Per esperti: dettagli e che cosa può cambiare</summary>

- **I termini della legge:** "apparecchiatura terminale" indica qualsiasi dispositivo collegato a una rete pubblica. La regola protegge le *informazioni*, personali o no. Il GDPR si aggiunge quando i dati si possono collegare a una persona; il considerando 30 cita gli identificativi dei dispositivi e gli indirizzi IP.
- **Garante 2015 (n. 241):** applicare un hash all'identificativo di rete non rende anonimi i dati, perché la stessa TV si può ancora distinguere dalle altre. Il provvedimento chiedeva una revoca facile dal menu, un consenso separato per il marketing e una conservazione per 12 mesi, più altri 3.
- **Paesi Bassi:** il rapporto riguarda la legge di allora, prima del GDPR. L'azienda cambiò l'informativa durante l'indagine. L'autorità continua a dire che una casella già spuntata non è un consenso ([pagina sulle smart TV](https://www.autoriteitpersoonsgegevens.nl/en/themes/internet-and-smart-devices/internet-of-things/smart-tv)).
- **Digital Omnibus:** nel novembre 2025 la Commissione ha proposto di modificare queste regole. Nell'ottobre 2026 il Consiglio ha concordato la sua posizione, con nuovi casi in cui il consenso non serve. Il Parlamento non ha ancora concluso i lavori, quindi **per ora non è cambiato nulla** ([Parlamento europeo](https://www.europarl.europa.eu/legislative-train/theme-a-new-plan-for-europe-s-sustainable-prosperity-and-competitiveness/file-digital-package), controllato il 30 dicembre 2026).

</details>

## Che cosa è successo negli Stati Uniti

Gli Stati Uniti non hanno una legge federale generale sulla privacy come il GDPR. Le cause si basano sulle norme che vietano di ingannare i consumatori.

| Quando | Che cosa è successo |
|---|---|
| 2015 | ProPublica rivela che le TV Vizio tracciano la visione [in modo predefinito](https://www.propublica.org/article/own-a-vizio-smart-tv-its-watching-you) |
| Febbraio 2017 | ✅ Vizio paga **2,2 milioni di dollari** per chiudere con un accordo le accuse del New Jersey e della FTC, l'agenzia federale che tutela i consumatori. Secondo l'accusa, raccoglieva dati di visione secondo per secondo da circa 11 milioni di TV e li vendeva con dettagli come età e reddito. Ora deve chiedere un consenso esplicito ([FTC](https://www.ftc.gov/news-events/news/press-releases/2017/02/vizio-pay-22-million-ftc-state-new-jersey-settle-charges-it-collected-viewing-histories-11-million)) |
| 15 dicembre 2025 | Il Texas fa causa a Samsung, LG, Sony, Hisense e TCL per l'ACR ([procuratore generale del Texas](https://www.texasattorneygeneral.gov/news/releases/attorney-general-paxton-sues-five-major-tv-companies-including-some-ties-ccp-spying-texans)) |
| Dicembre 2025 | Un giudice vieta in via provvisoria a Hisense di raccogliere i dati di visione, con un provvedimento d'urgenza (*temporary restraining order*) ([Willkie](https://complianceconcourse.willkie.com/articles/texas-ag-obtains-tro-to-prevent-hisense-from-collecting-consumers-viewing-information-through-its-smart-tvs/)). La stessa richiesta contro LG e TCL è respinta ([Bloomberg](https://news.bgov.com/privacy-and-data-security/lg-tcl-get-early-wins-in-paxtons-illegal-tv-spying-litigation)) |
| Gennaio 2026 | Un provvedimento d'urgenza simile contro Samsung è revocato il giorno dopo ([Fox 4](https://www.fox4news.com/news/texas-court-vacates-restraining-order-against-samsung)) |
| Febbraio 2026 | Samsung chiude la causa con un accordo: dovrà ottenere un consenso esplicito prima di raccogliere dati ACR in Texas ([procuratore generale del Texas](https://www.texasattorneygeneral.gov/news/releases/attorney-general-paxton-secures-major-agreement-samsung-ensure-texans-are-protected-smart-tvs)) |
| Maggio 2026 | Anche LG chiude la causa con un accordo: un avviso chiaro sullo schermo, il consenso e la possibilità di rifiutare ([Fox 7](https://www.fox7austin.com/news/lg-smart-tv-acr-data-collection-texas-settlement), [procuratore generale del Texas](https://www.texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-secures-major-agreement-lg-protect-texans-privacy-and-stop-data-being)) |

**Ancora aperti:**

- **Sony e Hisense:** non abbiamo trovato accordi fino al 30 dicembre 2026.
- **TCL:** ⚠️ un video dice che TCL è uscita dalla causa perché il Texas non aveva giurisdizione nei suoi confronti ([video 17:16](https://youtu.be/t_GK06_3UY8?t=1036)). Un [sito che segue le cause](https://settlementinsight.com/tcl-tv-lawsuit), che cita Bloomberg Law, va nella stessa direzione per la società nordamericana di TCL, dopo un'udienza del 27 marzo 2026. ❓ Non abbiamo visto la decisione del tribunale.
- Il sito del procuratore generale del Texas blocca la lettura automatica. Abbiamo quindi letto i suoi comunicati solo negli estratti dei motori di ricerca.

<details markdown="1">
<summary>Per esperti: la clausola arbitrale di LG</summary>

✅ Negli Stati Uniti la garanzia LG affida le controversie sul prodotto a un arbitrato vincolante ed esclude le azioni collettive. Chi compra può rifiutare la clausola entro 30 giorni dall'acquisto ([LG USA](https://www.lg.com/us/arbitration)).

⚠️ La stampa parla di una clausola simile nelle condizioni d'uso della TV stessa ([Decrypt](https://decrypt.co/377637/lg-tv-might-be-listening-even-when-off)). Un estratto delle pagine di assistenza LG, letto in un motore di ricerca, conferma che la parte di quelle condizioni sull'arbitrato è cambiata il 28 agosto 2026. ❓ Non siamo riusciti ad aprire il testo. Riguarda chi compra negli Stati Uniti.

</details>

## Luoghi comuni, controllati

| Affermazione | Verdetto |
|---|---|
| "Con un box esterno la TV non vede quello che guardo" | ❌ Solo se la TV è offline. Su quasi tutte le marche l'ACR funziona anche via HDMI |
| "La TV manda schermate al produttore" | ⚠️ Gli studi parlano di impronte, non di immagini. Il risultato è comunque la tua cronologia di visione |
| "Se disattivo gli annunci personalizzati, il tracciamento si ferma" | ❌ Sono interruttori separati. Su una Hisense provata le impronte continuavano |
| "Una volta spento, l'ACR è spento" | ⚠️ Vero su quattro sistemi dello studio del 2026. Non su Samsung, Vizio o Roku |
| "In Europa il GDPR blocca tutto questo" | ⚠️ Impone il consenso, non blocca. Alcuni canali HbbTV tracciavano già prima di chiederlo |
| "Una rete ospiti ferma il tracciamento" | ❌ Nasconde gli altri tuoi dispositivi. La TV raggiunge comunque internet |
