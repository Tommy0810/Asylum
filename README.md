# ASYLUM DIGITAL

Prototipo di piattaforma digitale per l'**ASylum – Museo delle Arti Marinare** di Milazzo (ME).

Project Work – Corso di Laurea in Informatica per le Aziende Digitali (L-31), Universita' Telematica
Pegaso. Tema 1 *La digitalizzazione dell'impresa*, traccia PW 22 *Digitalizzazione dei processi
aziendali in un'impresa culturale*.

> Prototipo didattico, non e' il sito ufficiale del museo. Sale, orari e tariffe provengono da fonti
> pubbliche (vedi [`docs/fonti-museo.md`](docs/fonti-museo.md)); schede del catalogo, visitatori,
> prenotazioni e feedback sono dati di prova. Le foto del museo sono state fornite per il progetto
> (diritti dei rispettivi autori).

![Home](docs/screenshots/01-home.png)

## Funzionalita'

- **Sito pubblico**: home, pagina del museo (storia, orari, tariffe), prenotazione della visita con posti liberi e calcolo del totale, registrazione, login, area
  personale con le prenotazioni e la valutazione della visita.
- **Area amministrativa**: dashboard con indicatori e grafici, gestione delle prenotazioni
  (conferma/annullamento), gestione del catalogo, elenco dei visitatori e dei feedback.

## Tecnologie

| Parte | Tecnologie |
|---|---|
| Front-end | HTML5, CSS3, JavaScript (Fetch API), Chart.js |
| Back-end | Python, FastAPI, SQLAlchemy, Pydantic, JWT, bcrypt |
| Database | PostgreSQL |
| Strumenti | Git, Swagger (documentazione API), pytest |

## Prova rapida con Docker (consigliata)

Basta avere installato [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows,
macOS o Linux): non servono Python, PostgreSQL ne' il file `.env`.

1. Scaricare il progetto (pulsante *Code → Download ZIP* su GitHub, oppure `git clone`) ed estrarlo.
2. Aprire un terminale nella cartella del progetto ed eseguire:

```bash
docker compose up
```

3. Attendere il messaggio `Uvicorn running on http://0.0.0.0:8000` (al primo avvio serve qualche
   minuto per scaricare le immagini) e aprire <http://localhost:8000>.

| Account di prova | E-mail | Password |
|---|---|---|
| Amministratore | `amministratore@asylum.example` | `amministratore` |
| Visitatore | `visitatore@asylum.example` | `visitatore` |

Al primo avvio vengono create le tabelle e inseriti i dati dimostrativi. Per fermare il prototipo:
`Ctrl+C`. Per cancellare anche il database e ripartire da zero:

```bash
docker compose down -v
```

> Le password in `docker-compose.yml` sono valori dimostrativi, validi solo per la prova in locale.

## Installazione su Windows (senza Docker)

Prerequisiti: [Python 3.11+](https://www.python.org/downloads/) (spuntare *Add python.exe to PATH*) e
[PostgreSQL](https://www.postgresql.org/download/windows/).

**1. Database.** Aprire `database/create_database.sql`, sostituire `PASSWORD_DATABASE` con una password
a scelta ed eseguirlo con *SQL Shell (psql)* o con pgAdmin:

```bash
psql -U postgres -f database/create_database.sql
```

**2. Configurazione.** Copiare `.env.example` in `.env` e completarlo: password del database,
`SECRET_KEY` (una stringa casuale) e `ADMIN_PASSWORD`.

**3. Installazione e dati iniziali.**

```bash
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
```

Lo script crea l'ambiente virtuale Python (`.venv`), installa le librerie e lancia `init_db.py`, che
crea le tabelle e inserisce i dati iniziali.

**4. Avvio.**

```bash
powershell -ExecutionPolicy Bypass -File scripts\start.ps1
```

| Indirizzo | Pagina |
|---|---|
| <http://localhost:8000> | Sito pubblico |
| <http://localhost:8000/admin/index.html> | Area amministrativa |
| <http://localhost:8000/docs> | Documentazione delle API (Swagger) |

Accesso amministratore: `ADMIN_EMAIL` e `ADMIN_PASSWORD` del file `.env`. Visitatore di prova:
`visitatore@asylum.example` con la password `VISITOR_PASSWORD` (se non indicata, la stessa
dell'amministratore).

### Installazione manuale (alternativa)

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

```bash
pip install -r backend\requirements-dev.txt
```

```bash
cd backend
```

```bash
python init_db.py
```

```bash
uvicorn app.main:app --reload
```

## Test

Dalla cartella `backend`, con l'ambiente virtuale attivo:

```bash
pytest
```

I test usano il database indicato in `TEST_DATABASE_URL`, che viene cancellato e ricreato a ogni test.

## Documentazione

- [Documentazione del prototipo](docs/documentazione.md): processi, architettura, modello dei dati,
  casi d'uso, API, sicurezza, test, limiti e sviluppi futuri
- [Diagrammi](docs/diagrammi/) (sorgenti Mermaid e immagini PNG)
- [Fonti sul museo](docs/fonti-museo.md)
- [Screenshot](docs/screenshots/)
