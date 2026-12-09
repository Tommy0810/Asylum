# ASYLUM

Prototipo di una piattaforma digitale per il museo delle arti marinare **ASylum** di Milazzo (ME)

Project Work – Corso di Laurea in Informatica(L-31), Universita' Telematica
Pegaso. 
Tema 1 *La digitalizzazione dell'impresa*, traccia PW 22 *Digitalizzazione dei processi
aziendali in un'impresa culturale*.

## Funzionalita'

- **Sito pubblico**: home, pagina del museo (storia, orari, tariffe), prenotazione della visita con posti liberi e calcolo del totale, registrazione, login, area
  personale con le prenotazioni e possibilità di valutare e recensire la visita.
- **Area di gestione**: dashboard con indicatori e grafici, gestione delle prenotazioni
  (conferma/annullamento), gestione del catalogo, elenco dei visitatori e dei feedback.

## Tecnologie

| Parte | Tecnologie e linguaggi |
|---|---|
| Front-end | HTML5, CSS3, JavaScript, Chart.js |
| Back-end | Python, FastAPI, SQLAlchemy, Pydantic, JWT, bcrypt |
| Database | PostgreSQL |
| Strumenti | Git, Swagger (documentazione API), pytest |

## Prova con Docker

Basta avere installato [Docker Desktop](https://www.docker.com/products/docker-desktop/)

1. Scaricare il progetto ed estrarlo.
2. Aprire un terminale nella cartella del progetto(scrivere "cd" seguito dal percorso della cartella) ed eseguire:

```bash
docker compose up
```

3. Attendere il messaggio `Uvicorn running on http://0.0.0.0:8000` (al primo avvio serve qualche
   minuto per scaricare tutto) e aprire <http://localhost:8000>.

   Ci saranno due tipi di account da poter utilizzare:

| Account di prova | E-mail | Password |
|---|---|---|
| Amministratore | `amministratore@asylum.example` | `amministratore` |
| Visitatore | `visitatore@asylum.example` | `visitatore` |
