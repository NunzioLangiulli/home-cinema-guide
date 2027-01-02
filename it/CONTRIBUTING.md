# Contribuire

L'obiettivo di questo progetto è dare informazioni **accurate e verificabili**. Ogni contributo segue tre regole.

## 1. Ogni affermazione ha una fonte

- Preferisci, in quest'ordine: **standard** (ITU, SMPTE, CIE, EBU) → **documenti ufficiali** (UHD Alliance, Dolby, produttori) → **misure indipendenti** (RTINGS, HDTVTest, riviste con un laboratorio) e **studi pubblicati** → **video e articoli divulgativi**. Un'affermazione che si basa solo su un divulgatore riceve 🎬, non ✅.
- Per i video, indica il **minuto esatto** con un link diretto: `https://youtu.be/ID?t=SECONDS`.
- Se non trovi una fonte puoi aggiungere lo stesso l'informazione, con l'etichetta ❓, e spiegare che cosa manca.
- Quando usi una fonte nuova, aggiungila alla [bibliografia](sources/bibliography.md) con una breve **valutazione** che risponde alle cinque domande in cima a quella pagina (tipo, indipendenza, metodo, data e ambito, che cosa hai letto davvero). Il metro è uguale per tutti: standard, produttori, riviste e video.

## 2. Usa le etichette

✅ verificato · 🎬 riportato · ⚠️ semplificato · ❌ errato · ❓ non verificato · 💬 opinione · ⏳ in attesa ([significato](README.md#etichette-di-affidabilità)).
Quando correggi un'affermazione fatta in un video, **non cancellarla**: lasciala con l'etichetta ❌ e scrivi accanto la versione corretta. Il confronto è parte di ciò che rende utile il sito.

## 3. Tieni separati i fatti e i gusti

"Il D65 è il bianco di riferimento" è un fatto. "Mi piace un po' di nitidezza in più" è un gusto: puoi scriverlo, con 💬.

## I contributi più utili

1. **La tua TV** ([come fare](#aggiungere-o-correggere-una-tv)): modello esatto, anno e foto dei menu dell'immagine.
2. **Risultati prima e dopo** la calibrazione con un'app per il telefono, meglio ancora se li confronti con un colorimetro, quando puoi usarne uno.
3. **Correzioni** a tutto ciò che è segnato con ❓.
4. **Aggiornamenti** quando escono nuove misure o nuovi documenti, per esempio le specifiche della Filmmaker Mode.
5. **Un italiano migliore**: una frase goffa, un nome di menu che sulla tua TV è diverso.

## Aggiungere o correggere una TV

Ogni TV ha un piccolo file in [`tvs/data/`](https://github.com/NunzioLangiulli/home-cinema-guide/tree/main/tvs/data). Da lì nascono le pagine di *Trova la tua TV*.

**Il modo facile:** [apri una segnalazione](https://github.com/NunzioLangiulli/home-cinema-guide/issues) su GitHub con il numero di modello, che trovi sull'etichetta dietro la TV, e le foto dei menu dell'immagine, sottomenu compresi. Controlla che nelle foto non ci sia niente di privato.

**Con una pull request:** copia un file esistente, modificalo, poi esegui `python tools/build_tvs.py` e `python tools/test_build_tvs.py` (Python 3, niente da installare). Le pagine vengono create in inglese e in italiano.

| Campo | Che cosa contiene |
|---|---|
| `models` | I numeri di modello esatti, senza il codice commerciale finale: `QE55S95F`, non `QE55S95FATXXU` |
| `match` | La parte del numero comune a tutta la serie. La ricerca la usa per i pollici non elencati, e avvisa che la corrispondenza non è esatta |
| `exclude` | Facoltativo: numeri che somigliano a questa TV ma ne indicano un'altra. `U8QG` nel file della U8Q evita che chi cerca una U8QG americana finisca lì |
| `path`, `name` | Schermate dei menu e nomi delle impostazioni, scritti come sulla TV |
| `dark`, `bright` | Il valore per una stanza buia e per una luminosa |
| `menu` | Da dove viene il **nome**: vedi sotto |
| `source` | Da dove viene il **valore**: una chiave di `sources`, oppure `guide` per una regola generale di Home Cinema |
| `why` | Il titolo della sezione di *Impostazioni TV* che dà il motivo |

**Due lingue.** Ogni testo può essere una stringa sola, se è uguale nelle due lingue, oppure una coppia: `{"en": "Sharpness", "it": "Nitidezza"}`. `menu` funziona allo stesso modo, perché a volte abbiamo il manuale inglese e non quello italiano: `{"en": "official", "it": "unconfirmed"}`.

**Quanto è sicuro il nome?** `menu` ha quattro valori:

| Valore | Significato | Nella pagina |
|---|---|---|
| `seen` | Letto su una TV vera | Solo il nome |
| `official` | In un documento del produttore che riguarda **questa** TV. Il manuale di un modello simile non basta | Solo il nome |
| `tested` | Non in un documento del genere, ma usato in una prova pubblicata di questa TV, per esempio da RTINGS | Solo il nome, elencato in *Come leggere questa pagina* |
| `unconfirmed` | Nessuno di questi casi | ❓ dopo il nome |

Non copiare mai i numeri del bilanciamento del bianco da un'altra TV e non tirare mai a indovinare un nome: `unconfirmed` è una risposta utile.

**Dove trovare i nomi dei menu:** quasi tutti i produttori li pubblicano. Cerca la guida utente nella pagina di assistenza del modello esatto ([dove guardare, marca per marca](settings/names-by-brand.md#manuali-ufficiali)). Un manuale ti dice nomi e percorsi, non i valori migliori.

Se modifichi la ricerca, in `assets/javascripts/tv.js`, esegui anche `node tools/test_tv_finder.mjs`. Lo script fa la ricerca con numeri di modello veri di ogni marca.

## Le pagine in italiano

Il sito è in inglese e in italiano. La pagina inglese è l'originale. La versione italiana ha lo stesso percorso dentro `it/`, con gli stessi titoli, tabelle, immagini ed etichette, nello stesso ordine.

- **Modificale tutte e due.** Se non te la senti di scrivere in italiano, modifica la pagina inglese e dillo nella pull request: qualcuno la tradurrà.
- `python tools/translations.py` confronta le due versioni ed elenca ciò che manca o è diverso.
- `python tools/translations.py --fix` corregge i link ai titoli nelle pagine italiane. Tu scrivi il `#titolo` inglese, lo script mette quello italiano.
- `python tools/translations.py --mark` registra che la traduzione è aggiornata. Eseguilo per ultimo, e solo dopo aver controllato il testo.

Le pagine delle TV e i grafici in `it/` sono generati: modifica i dati o lo script, non i file.

## Grafici

I grafici li disegna Python, a partire dalle formule degli standard o da misure pubblicate. C'è uno script per argomento in `tools/charts/`; `kit.py` contiene le forme e i colori comuni.

- Ogni testo di un grafico è scritto nelle due lingue: `T("Dark room", "Stanza buia")`.
- `python tools/build_charts.py` scrive i file inglesi e quelli italiani. Aggiungi un argomento, per esempio `audio`, per disegnare solo quello.
- `python tools/test_build_charts.py` controlla i numeri su cui si basano.

## Immagini di prova

Anche le immagini in `assets/patterns/` sono nostre. `python tools/build_patterns.py` le disegna. Aggiungi `--video` per i video, che richiedono [ffmpeg](https://ffmpeg.org/). Poi esegui `python tools/test_build_patterns.py`.

I filmati in `assets/test-pack/` li crea `python tools/build_test_pack.py --make`, che richiede numpy, ffmpeg, [dovi_tool](https://github.com/quietvoid/dovi_tool) e, per il DTS-HD, [dcaxll](https://github.com/tinof/NuvioTV-Fork). Aggiungi una parte del nome, per esempio `hlg`, per creare solo quel filmato. `--zip` li raccoglie in uno ZIP; lo fa da solo il sito, quindi lo ZIP non è nel repository. Poi esegui `python tools/test_build_test_pack.py` con ffmpeg installato: senza, i controlli su formati e ritmo vengono saltati.

Le scritte sullo schermo sono in `tools/test_pack_texts.py`, solo in inglese. Le spiegazioni sono in `wiki/tests/`, una pagina per cartella, con una voce per ogni filmato. Il codice QR di ogni filmato, disegnato da `tools/qr.py`, apre `t/index.html`, che manda il telefono a quella voce. Per questo il numero di un filmato non cambia mai, e un filmato nuovo va in fondo alla sua cartella. `python tools/build_test_stills.py` ricava le immagini di quelle pagine dai filmati finiti.

`tv/index.html` le mostra nel browser di una TV. Le TV tengono browser vecchi per anni, quindi la pagina usa solo quello che un browser del 2018 conosce; `node tools/test_tv_page.mjs` lo controlla. Il resto del sito ha una *Vista TV* per gli stessi browser, in `assets/javascripts/tvmode.js`; `viewer.js`, accanto, apre le immagini a schermo intero.

## Struttura

```
README.md                 indice e principi
QUICK-START.md            che cosa fare, in ordine
settings/                 ogni impostazione spiegata, TV o box, nomi per marca, box e lettori, la tua situazione
wiki/                     concetti (una pagina per argomento); wiki/tests/ spiega i file di prova
tvs/                      una pagina per TV, creata da tvs/data/
sources/                  bibliografia, con una valutazione di ogni fonte
tv/                       immagini di prova per il browser della TV
t/                        dove arrivano i codici QR dei file di prova
it/                       le stesse pagine in italiano
assets/                   grafici, immagini e filmati di prova, stili e script del sito
overrides/                una piccola modifica al modello del sito, per la Vista TV
tools/                    script che creano pagine delle TV, grafici, immagini e filmati di prova, con i loro test
mkdocs.yml, mkdocs.it.yml configurazione del sito (GitHub Pages), una per lingua
.github/workflows/        controllo dei link e pubblicazione del sito
```

## Controlli automatici

Prima di una pull request, esegui i controlli per quello che hai toccato:

| Hai modificato | Esegui |
|---|---|
| Una TV | `python tools/build_tvs.py`, `python tools/test_build_tvs.py` |
| La ricerca delle TV | `node tools/test_tv_finder.mjs` |
| Un grafico | `python tools/build_charts.py`, `python tools/test_build_charts.py` |
| Un'immagine di prova | `python tools/build_patterns.py`, `python tools/test_build_patterns.py` |
| Un filmato di prova | `python tools/build_test_pack.py --make NOME`, `python tools/test_build_test_pack.py` |
| La pagina per il browser della TV | `node tools/test_tv_page.mjs` |
| Il visualizzatore di immagini o la Vista TV | `node tools/test_site_scripts.mjs` |
| Una pagina qualsiasi | `python tools/translations.py` |
| Lo script delle traduzioni | `python tools/test_translations.py` |

I controlli in Python vengono rifatti quando il sito viene pubblicato. Una GitHub Action ([link-check.yml](https://github.com/NunzioLangiulli/home-cinema-guide/blob/main/.github/workflows/link-check.yml)) verifica che i link ad altri siti funzionino ancora. Se un link non funziona più, sostituiscilo con una copia archiviata ([Wayback Machine](https://web.archive.org/)) invece di togliere la fonte.

## Stile

- Parole semplici; spiega i termini tecnici la prima volta che li usi, oppure collegali al [glossario](wiki/00-glossary.md).
- Frasi brevi, un'idea per paragrafo. Tabelle per i confronti.
- Numeri con l'unità e la fonte.
