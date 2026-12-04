# ASYLUM DIGITAL – Documentazione del prototipo

Prototipo per il Project Work PW 22 (Universita' Telematica Pegaso, L-31): *Digitalizzazione dei
processi aziendali in un'impresa culturale*. Impresa scelta: **ASylum – Museo delle Arti Marinare**
di Milazzo (ME).

## 1. Processi digitalizzati

La traccia chiede di digitalizzare "uno o piu' processi aziendali significativi". Il prototipo ne
copre tre, piu' la gestione degli utenti e un cruscotto di monitoraggio:

| Processo | Prima (gestione tradizionale) | Con il prototipo |
|---|---|---|
| **Prenotazione delle visite e biglietti** | Telefonate o e-mail, agenda cartacea, rischio di superare la capienza, calcolo manuale di gratuita' e sconti | Il visitatore sceglie data e orario, vede i posti liberi, il sistema calcola il totale (con sconto gruppi) e rifiuta le prenotazioni oltre la capienza; il personale conferma o annulla |
| **Catalogo digitale** | Schede cartacee consultabili solo in sede | Schede digitali collegate a categoria e sala, gestite dall'area amministrativa (inserimento, modifica, eliminazione) e disponibili tramite API |
| **Raccolta dei feedback** | Registro dei visitatori | Valutazione da 1 a 5 con commento; elenco e voto medio nell'area amministrativa |
| Utenti | — | Registrazione e login dei visitatori; ruolo amministratore |
| Monitoraggio | Conteggi manuali | Dashboard con indicatori e grafici calcolati dal database |

## 2. Architettura

![Architettura](diagrammi/architettura.png)

Architettura client–server su tre livelli:

- **Front-end**: pagine HTML5, CSS3 e JavaScript. Il JavaScript usa la **Fetch API** per chiamare le
  API e mostra i dati ricevuti in formato JSON. I grafici della dashboard usano **Chart.js**.
- **Back-end**: applicazione **Python** con **FastAPI**. Riceve le richieste HTTP, controlla i dati
  con **Pydantic**, applica le regole (capienza, prezzi, permessi) e legge/scrive il database con
  **SQLAlchemy**.
- **Database**: **PostgreSQL** con 8 tabelle.

Lo stesso server FastAPI invia anche le pagine del sito: basta un solo comando per avviare tutto.

### Collegamento con l'architettura dei calcolatori

- **Elaborazione**: il calcolo del totale e il controllo dei posti avvengono sul server (il totale
  mostrato nel browser e' solo un'anteprima); le somme e i conteggi della dashboard sono eseguiti
  direttamente dal database (`SUM`, `COUNT`, `GROUP BY`).
- **Memorizzazione**: i dati permanenti sono nel database (memoria di massa); il browser conserva in
  `localStorage` solo il token di accesso.
- **Comunicazione**: client e server comunicano con il protocollo HTTP scambiando messaggi JSON;
  ogni richiesta e' indipendente (il server riconosce l'utente dal token JWT inviato nell'header).

### Struttura del codice

```
backend/
  app/
    main.py          avvio dell'applicazione e collegamento delle route
    config.py        lettura del file .env
    database.py      connessione a PostgreSQL
    models.py        tabelle del database
    schemas.py       validazione dei dati (Pydantic)
    security.py      password (bcrypt) e token JWT
    routers/         API: auth, catalog, bookings, feedback, admin
  init_db.py         crea le tabelle e inserisce i dati iniziali
  tests/test_api.py  test automatici
frontend/
  *.html             sito pubblico (home, museo, prenota, login, registrazione, area personale)
  admin/*.html       area amministrativa (dashboard, prenotazioni, catalogo, visitatori, feedback)
  css/, js/          stili e script (un file per pagina + api.js con le funzioni comuni)
  assets/img/        foto del museo
database/            script di creazione del database e struttura delle tabelle
```

## 3. Modello dei dati

![Diagramma ER](diagrammi/er.png)

| Tabella | Contenuto |
|---|---|
| `users` | utenti (ruolo `admin` o `visitor`), password salvata come hash |
| `rooms` | le cinque sale del museo |
| `categories` | categorie del catalogo |
| `cultural_items` | schede del catalogo, collegate a categoria e sala |
| `tariffs` | tariffe dei biglietti |
| `bookings` | prenotazioni (data, orario, persone, totale, stato) |
| `tickets` | biglietti di ogni prenotazione: quantita' per tariffa e prezzo applicato |
| `feedback` | valutazioni dei visitatori |

Scelte principali: la tabella `tickets` collega prenotazioni e tariffe (relazione molti-a-molti) e
conserva il prezzo al momento della prenotazione; i vincoli `CHECK` impediscono valori non validi
(es. voto fuori da 1–5, numero di persone pari a zero, stato sconosciuto); l'e-mail degli utenti e
il codice inventario sono `UNIQUE`.

## 4. Casi d'uso

![Casi d'uso](diagrammi/casi-uso.png)

## 5. Regole del processo di prenotazione

![Sequenza della prenotazione](diagrammi/sequenza-prenotazione.png)

- Fasce orarie: 9, 10, 11, 12, 16, 17, 18, 19 (dagli orari 9–13 e 16–20 riportati dalla stampa).
- Capienza: 30 persone per fascia (valore dimostrativo). Le prenotazioni annullate non occupano posti.
- Si puo' prenotare da oggi fino a 90 giorni.
- Prezzo: somma dei biglietti (intero 4 €, gratuita' per residenti, under 18 e over 70); sconto del
  20% per gruppi da 10 a 24 persone e del 30% da 25 persone (delibera del Comune di Milazzo, giugno 2026).
- Stati: `in_attesa` alla creazione → `confermata` o `annullata` dall'amministratore; il visitatore puo'
  annullare le proprie prenotazioni non ancora passate.
- Il pagamento non avviene online: si paga in biglietteria.

## 6. API REST

Documentazione interattiva generata da FastAPI: <http://localhost:8000/docs>.

| Metodo | Endpoint | Descrizione | Accesso |
|---|---|---|---|
| `POST` | `/api/auth/register` | Registrazione visitatore | pubblico |
| `POST` | `/api/auth/login` | Login, restituisce il token | pubblico |
| `GET` | `/api/auth/me` | Dati dell'utente collegato | utente |
| `GET` | `/api/rooms` | Sale del museo | pubblico |
| `GET` | `/api/categories` | Categorie | pubblico |
| `GET` | `/api/items?search=&category_id=&room_id=` | Schede del catalogo con filtri | pubblico |
| `GET` | `/api/items/{id}` | Dettaglio di una scheda | pubblico |
| `GET` | `/api/tariffs` | Tariffe | pubblico |
| `GET` | `/api/availability?visit_date=` | Posti liberi per fascia | pubblico |
| `POST` | `/api/bookings` | Nuova prenotazione | utente |
| `GET` | `/api/bookings/mine` | Prenotazioni dell'utente | utente |
| `POST` | `/api/bookings/{id}/cancel` | Annullamento | utente (proprietario) |
| `POST` | `/api/feedback` | Invio valutazione | utente |
| `GET` | `/api/admin/dashboard` | Indicatori e dati dei grafici | admin |
| `GET` | `/api/admin/bookings?status=` | Tutte le prenotazioni | admin |
| `PATCH` | `/api/admin/bookings/{id}` | Cambio di stato | admin |
| `GET` | `/api/admin/visitors` | Visitatori registrati | admin |
| `POST` / `PUT` / `DELETE` | `/api/admin/items[/{id}]` | Gestione del catalogo | admin |
| `GET` / `DELETE` | `/api/admin/feedback[/{id}]` | Elenco ed eliminazione feedback | admin |

Esempio di prenotazione:

```http
POST /api/bookings
Authorization: Bearer <token>
Content-Type: application/json

{"visit_date": "2026-12-10", "time_slot": "10:00",
 "tickets": [{"tariff_id": 1, "quantity": 10}, {"tariff_id": 3, "quantity": 2}]}
```

Risposta `201`: prenotazione con 12 persone e totale 32,00 € (10 × 4 € = 40 € meno lo sconto del 20%).
Se i posti non bastano la risposta e' `409` con il messaggio "Posti non sufficienti: ne restano N".

## 7. Sicurezza

- Password salvate solo come hash **bcrypt**.
- Accesso con token **JWT** firmato e con scadenza (2 ore).
- Le API amministrative rispondono solo a utenti con ruolo `admin` (401 senza login, 403 per i visitatori).
- I dati in ingresso sono validati da Pydantic; le query sono costruite da SQLAlchemy con parametri
  (protezione dalla SQL injection).
- Nel browser i testi provenienti dal database vengono inseriti come testo e non come HTML
  (funzione `escapeHtml`).
- Password del database e chiave segreta sono nel file `.env`, escluso dal repository.

## 8. Test

### Test automatici (pytest)

17 test in `backend/tests/test_api.py`, eseguiti su un database separato. Risultato: **17 superati**.

| Test | Cosa verifica |
|---|---|
| `test_register_and_login` | registrazione e login |
| `test_password_is_not_saved_in_clear` | la password e' salvata come hash bcrypt |
| `test_wrong_password_and_duplicate_email` | password errata (401) ed e-mail gia' registrata (409) |
| `test_short_password_is_rejected` | validazione della password |
| `test_catalog_search_and_filters` | ricerca nel catalogo e scheda inesistente (404) |
| `test_booking_requires_login` | serve il login per prenotare |
| `test_booking_total` | calcolo del totale con biglietto gratuito |
| `test_group_discount` | sconti gruppi del 20% e del 30% |
| `test_slot_capacity` | blocco oltre la capienza e posti residui |
| `test_invalid_date_and_slot` | data passata e orario inesistente rifiutati |
| `test_cancel_own_booking_only` | si possono annullare solo le proprie prenotazioni |
| `test_feedback` | invio della valutazione e voto non valido |
| `test_admin_area_is_protected` | area admin vietata a ospiti e visitatori |
| `test_admin_confirms_booking_and_dashboard` | conferma e aggiornamento della dashboard |
| `test_admin_catalog_crud` | inserimento, modifica ed eliminazione di una scheda |
| `test_tests_use_the_test_database` | i test usano il database di prova e non quello reale |
| `test_errors_that_used_to_return_500` | password troppo lunga, account senza password, codice inventario duplicato in modifica: risposte 422/401/409 invece di errore 500 |

### Test funzionali nel browser

Scenario eseguito sull'applicazione avviata, con screenshot in `docs/screenshots/`:

| # | Scenario | Esito | Screenshot |
|---|---|---|---|
| 1 | Home page con le foto del museo | superato | 01-home |
| 2 | Pagina del museo con storia, orari e tariffe | superato | 02-museo |
| 3 | Registrazione di un visitatore | superato | 05-registrazione |
| 4 | Prenotazione: 10 interi + 2 gratuiti → totale 32,00 € | superato | 06-prenotazione |
| 5 | La prenotazione compare nell'area personale; invio del feedback | superato | 07-area-personale |
| 6 | L'area admin senza login rimanda alla pagina di accesso | superato | — |
| 7 | Dashboard con indicatori e grafici | superato | 08-admin-dashboard |
| 8 | Conferma della prenotazione da parte dell'amministratore | superato | 09-admin-prenotazioni |
| 9 | Inserimento ed eliminazione (con conferma) di una scheda | superato | 10-admin-catalogo |
| 10 | Elenco visitatori e feedback | superato | 11, 12 |
| 11 | Visualizzazione su smartphone senza scorrimento orizzontale | superato | 13, 14 |

## 9. Limiti e sviluppi futuri

- **Dati**: le schede del catalogo, i visitatori, le prenotazioni e i feedback sono dimostrativi;
  andrebbero sostituiti con l'inventario e i dati reali del museo (vedi `docs/fonti-museo.md`).
- **Concorrenza**: il controllo dei posti non gestisce due richieste esattamente simultanee
  sull'ultimo posto; in produzione servirebbe un blocco a livello di database.
- **Pagamenti**: si potrebbe integrare un pagamento online (es. PagoPA o un circuito di carte).
- **Notifiche**: invio di un'e-mail di conferma della prenotazione.
- **Lingue**: versione in inglese per i turisti.
- **Analytics e intelligenza artificiale**: statistiche piu' avanzate sull'affluenza, suggerimenti di
  percorso o un assistente virtuale.
- **Cloud e sicurezza**: pubblicazione su un server con HTTPS, backup automatici, autenticazione a due
  fattori per l'amministratore.
