# Fonti sul museo e distinzione tra dati verificati e progettati

Questo documento separa in modo esplicito le **informazioni verificate** sul museo
(con la relativa fonte) dalle **funzionalità e dai dati progettati** per il prototipo.

> Ultimo aggiornamento della ricerca: 1 dicembre 2026.
> Il sito ufficiale indicato dal committente (`https://www.asylummuseo.it/`) **non è stato
> raggiungibile** dall'ambiente di sviluppo (errore DNS): tutte le informazioni seguenti
> provengono da fonti pubbliche secondarie (Comune di Milazzo, Regione Siciliana, stampa locale)
> e **devono essere confermate dal museo** prima di un utilizzo ufficiale.

## 1. Informazioni verificate su fonti pubbliche

| Informazione | Valore riportato | Fonti |
|---|---|---|
| Denominazione | ASylum – Museo delle Arti Marinare | Stampa locale sull'inaugurazione (24live.it, MessinaToday, OraWebTV, Tempostretto, Scomunicando, AMnotizie) |
| Sede | Ex Asilo Calcagno, borgo marinaro di Vaccarella, Milazzo (ME) | Regione Siciliana (2022); stampa locale (2026) |
| Storia dell'edificio | Edificio dei primi del Novecento, inutilizzato per decenni (circa 70 anni secondo alcune fonti); finanziamento regionale di circa 1 milione di euro per la riconversione in museo delle tradizioni marinare | Regione Siciliana, comunicato 2022; Terminal Milazzo; stampa locale |
| Inaugurazione | 29 aprile 2026, alla presenza del sindaco e del direttore artistico | Stampa locale (maggio 2026) |
| Numero di sale | Cinque sale tematiche (una fonte parla di sei) | OraWebTV, The Messineser, MessinaToday |
| Sala Mezzaluna | Spazio polifunzionale per eventi, mostre e laboratori | Stampa locale |
| Sala Educa e Spera | Divulgazione, recupero di elementi storici, educazione ambientale, tutela degli ecosistemi marini | Stampa locale |
| Sala Memoria Mare | Ricostruzione della storia marinara di Milazzo e delle tradizioni legate ai mestieri del mare | Stampa locale |
| Sala Culla del Mito | Dimensione simbolica e mitologica del mare | Stampa locale |
| Sala Immersioni | Visori che simulano un'immersione nei fondali dell'Area Marina Protetta di Capo Milazzo | Stampa locale; IlSicilia.it |
| Orari | Tutti i giorni 9:00–13:00 e 16:00–20:00 | The Messineser (2026) |
| Tariffe | Biglietto intero 4 €; gratuito per residenti a Milazzo, minori di 18 anni e over 70; gruppi 10–24 persone −20%, da 25 persone −30%. Introdotte **in via sperimentale** con delibera di Giunta (giugno 2026) | Comune di Milazzo; MessinaToday; ViviMilazzo |
| Ingresso alla data di apertura | Gratuito (comunicato di maggio 2026, superato dalla delibera di giugno) | Stampa locale |
| Palischermo San Tommaso | Inaugurazione della nuova sede espositiva in uno spazio esterno dell'Asylum annunciata per il 25 novembre 2026, ore 18:30 | Comune di Milazzo (23/11/2026); Oggi Milazzo |

### Informazioni NON trovate o non verificate

- Telefono ed e-mail ufficiali del museo (nel sistema sono lasciati vuoti).
- Ente gestore e modalità di gestione.
- Inventario reale delle collezioni e schede degli oggetti.
- Planimetria e collocazione esatta delle sale ai piani.
- Regolamento definitivo del museo (la delibera tariffaria è sperimentale).

## 2. Come il prototipo rappresenta questa distinzione

| Elemento | Trattamento nel prototipo |
|---|---|
| Sale, orari, tariffe | Dati delle fonti pubbliche elencate in questo documento; vanno confermati dal museo prima di un uso reale |
| Schede del catalogo | Gestite solo nell'area amministrativa; dimostrative (codici `DEMO-...`), tranne il Palischermo San Tommaso |
| Visitatori, prenotazioni, feedback | Dati di prova (e-mail `@example.com`) |
| Immagini | Solo foto del museo fornite per il progetto |

### Immagini del museo

Le fotografie del museo (facciata dell'ex Asilo infantile Calcagno, sala con proiezioni immersive,
spazi espositivi durante una mostra fotografica) e la foto d'archivio del Palischermo San Tommaso sono
state fornite dallo studente per il progetto e sono in `frontend/assets/img/museo/`. I diritti
appartengono ai rispettivi autori: prima di pubblicare il sito o di distribuire il repository e'
necessario verificare di avere l'autorizzazione a usarle (ad esempio chiedendola al museo o
all'autore delle foto).

## 3. Elenco delle fonti consultate

- Regione Siciliana – "Milazzo, la Regione finanzia l'ex asilo Calcagno: diventerà museo delle tradizioni marinare" (regione.sicilia.it).
- Comune di Milazzo – "Museo delle Arti Marinare Asylum: la Giunta approva l'istituzione del biglietto di ingresso e le nuove tariffe" (comune.milazzo.me.it, giugno 2026).
- Comune di Milazzo – "Mercoledì 25 novembre l'inaugurazione della nuova sede del Palischermo San Tommaso all'Asylum" (milazzoincomune.it, 23/11/2026).
- 24live.it – "Milazzo, inaugurato l'ASylum – Museo delle Arti Marinare: memoria e innovazione nel cuore di Vaccarella" (04/05/2026).
- The Messineser – "Asylum – Museo delle Arti Marinare: le sale espositive e gli orari di apertura".
- OraWebTV – "Milazzo. Inaugurato ASylum – Museo delle Arti Marinare … cinque sale espositive …".
- MessinaToday – "Memoria storica e innovazione, inaugurato il museo delle arti marinare Asylum" e "Al Museo Asylum introdotto il biglietto d'ingresso".
- Milazzo24, Tempostretto, IlSicilia.it, Terminal Milazzo, ViviMilazzo, Oggi Milazzo.
