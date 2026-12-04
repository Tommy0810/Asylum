"""Crea le tabelle del database e inserisce i dati iniziali.

Uso (dalla cartella backend):
    python init_db.py            crea le tabelle e inserisce i dati (se il database e' vuoto)
    python init_db.py --reset    cancella tutte le tabelle e le ricrea da zero

Dati VERIFICATI (fonti pubbliche, vedi docs/fonti-museo.md): nomi e temi delle cinque sale,
tariffe deliberate dal Comune di Milazzo (giugno 2026), scheda del Palischermo San Tommaso.
Dati DIMOSTRATIVI: tutte le altre schede del catalogo (is_demo = true, codici DEMO-...),
i visitatori (e-mail @example.com), le prenotazioni e i feedback.
"""
import random
import sys
from datetime import date, timedelta

from sqlalchemy import select

from app.config import ADMIN_EMAIL, ADMIN_PASSWORD, VISITOR_PASSWORD
from app.database import Base, SessionLocal, engine
from app.models import Booking, Category, CulturalItem, Feedback, Room, Tariff, Ticket, User
from app.routers.bookings import TIME_SLOTS, group_discount
from app.security import hash_password

DEMO_VISITOR_EMAIL = "visitatore@asylum.example"

ROOMS = [
    ("Sala Mezzaluna", "Spazio polifunzionale dedicato a eventi, mostre e laboratori."),
    ("Sala Educa e Spera", "Divulgazione, recupero di elementi storici, educazione ambientale e "
     "sensibilizzazione sulla tutela degli ecosistemi marini."),
    ("Sala Memoria Mare", "Ricostruzione della storia marinara di Milazzo e delle tradizioni legate "
     "ai mestieri del mare."),
    ("Sala Culla del Mito", "La dimensione simbolica e mitologica del mare."),
    ("Sala Immersioni", "Visori che simulano un'immersione nei fondali dell'Area Marina Protetta "
     "di Capo Milazzo."),
]

CATEGORIES = ["Imbarcazioni", "Attrezzi da pesca", "Strumenti di navigazione", "Arte e mito", "Ambiente marino"]

# (titolo, categoria, sala, descrizione) - schede DIMOSTRATIVE
DEMO_ITEMS = [
    ("Modello di barca da pesca", "Imbarcazioni", "Sala Memoria Mare",
     "Modello in scala per illustrare le tecniche costruttive delle barche da pesca."),
    ("Rete da posta", "Attrezzi da pesca", "Sala Memoria Mare",
     "Rete fissa calata in mare, esempio delle tecniche di pesca tradizionali."),
    ("Nassa in giunco", "Attrezzi da pesca", "Sala Memoria Mare",
     "Trappola per pesci e crostacei intrecciata a mano."),
    ("Ancora a quattro marre", "Imbarcazioni", "Sala Memoria Mare",
     "Ancora tipica delle piccole imbarcazioni."),
    ("Bussola nautica", "Strumenti di navigazione", "Sala Memoria Mare",
     "Strumento per l'orientamento nella navigazione costiera."),
    ("Le sirene dello Stretto", "Arte e mito", "Sala Culla del Mito",
     "Installazione dedicata alle figure mitologiche legate al mare."),
    ("Ulisse e il mare di Sicilia", "Arte e mito", "Sala Culla del Mito",
     "Pannello illustrato sui miti del Mediterraneo."),
    ("La Posidonia oceanica", "Ambiente marino", "Sala Educa e Spera",
     "Scheda divulgativa sul ruolo delle praterie di posidonia."),
    ("Tour virtuale dei fondali", "Ambiente marino", "Sala Immersioni",
     "Esperienza con visori nei fondali di Capo Milazzo."),
    ("Locandine delle mostre", "Arte e mito", "Sala Mezzaluna",
     "Raccolta dei materiali delle attivita' temporanee."),
]

TARIFFS = [
    ("Intero", 4.00, None),
    ("Gratuito residenti a Milazzo", 0, "Residenti nel Comune di Milazzo"),
    ("Gratuito under 18", 0, "Minori di 18 anni"),
    ("Gratuito over 70", 0, "Persone con piu' di 70 anni"),
]

NAMES = ["Giuseppe", "Maria", "Antonio", "Giovanna", "Salvatore", "Rosa", "Francesco", "Anna", "Carmelo",
         "Francesca", "Giulia", "Luca", "Chiara", "Marco", "Elena", "Davide", "Sara", "Tommaso"]
SURNAMES = ["Russo", "Lo Presti", "Sottile", "Imbesi", "Gitto", "Crisafulli", "Pino", "Arena", "Ferrara",
            "Greco", "Bruno", "Marino", "Costa", "Rizzo", "Puglisi", "Messina"]
CITIES = ["Milazzo", "Milazzo", "Messina", "Barcellona P.G.", "Catania", "Palermo", "Roma", "Milano"]
COMMENTS = {5: "Esperienza bellissima, la sala Immersioni e' emozionante.", 4: "Molto interessante, la consiglio.",
            3: "Visita piacevole ma breve.", 2: "Mancano informazioni in inglese.", 1: "Difficile trovare l'ingresso."}


def insert_data(db):
    rnd = random.Random(2026)

    db.add(User(first_name="Amministratore", last_name="Museo", email=ADMIN_EMAIL,
                password_hash=hash_password(ADMIN_PASSWORD), role="admin"))

    rooms = {}
    for i, (name, description) in enumerate(ROOMS, start=1):
        rooms[name] = Room(name=name, description=description, position=i)
        db.add(rooms[name])
    categories = {name: Category(name=name) for name in CATEGORIES}
    db.add_all(categories.values())
    db.flush()

    db.add(CulturalItem(
        title="Palischermo San Tommaso", inventory_code="ASY-001",
        image="/assets/img/museo/palischermo-san-tommaso.jpg",
        category_id=categories["Imbarcazioni"].id,
        description="Imbarcazione storica. Il Comune di Milazzo ha annunciato per il 25 novembre 2026 "
                    "l'inaugurazione della sua nuova sede in uno spazio esterno dell'Asylum.",
    ))
    for n, (title, category, room, description) in enumerate(DEMO_ITEMS, start=1):
        db.add(CulturalItem(
            title=title, inventory_code=f"DEMO-{n:03d}",
            description=description + " (Scheda dimostrativa.)", is_demo=True,
            category_id=categories[category].id, room_id=rooms[room].id,
        ))

    tariffs = [Tariff(name=n, price=p, note=note) for n, p, note in TARIFFS]
    db.add_all(tariffs)

    visitors = []
    for i in range(30):
        first, last = rnd.choice(NAMES), rnd.choice(SURNAMES)
        visitors.append(User(first_name=first, last_name=last, email=f"visitatore{i + 1}@example.com",
                             password_hash="!", city=rnd.choice(CITIES)))
    visitors.append(User(first_name="Giulia", last_name="Marino", email=DEMO_VISITOR_EMAIL,
                         password_hash=hash_password(VISITOR_PASSWORD), city="Messina"))
    db.add_all(visitors)
    db.flush()

    # prenotazioni dall'apertura del museo (29/04/2026) fino a tre settimane da oggi
    today = date.today()
    day = date(2026, 4, 29)
    while day <= today + timedelta(days=21):
        for _ in range(rnd.randint(0, 3 if day.weekday() >= 5 else 2)):
            full = rnd.randint(1, 4)
            free = rnd.choice([0, 0, 1, 2])
            people = full + free
            booking = Booking(
                user_id=rnd.choice(visitors).id, visit_date=day, time_slot=rnd.choice(TIME_SLOTS),
                people=people, total=round(4 * full * (100 - group_discount(people)) / 100, 2),
                status=rnd.choice(["confermata"] * 8 + ["annullata"]) if day < today
                else rnd.choice(["confermata", "in_attesa", "in_attesa"]),
            )
            booking.tickets.append(Ticket(tariff_id=tariffs[0].id, quantity=full, unit_price=4))
            if free:
                booking.tickets.append(Ticket(tariff_id=tariffs[2].id, quantity=free, unit_price=0))
            db.add(booking)
        day += timedelta(days=1)

    for _ in range(40):
        rating = rnd.choice([5, 5, 5, 4, 4, 4, 3, 2, 1])
        db.add(Feedback(user_id=rnd.choice(visitors).id, rating=rating, comment=COMMENTS[rating]))

    db.commit()
    print("Dati inseriti.")
    print(f"Amministratore: {ADMIN_EMAIL}")
    print("Visitatore di prova:", DEMO_VISITOR_EMAIL)
    print("Password: ADMIN_PASSWORD e VISITOR_PASSWORD (file .env oppure docker-compose.yml)")


if __name__ == "__main__":
    if len(ADMIN_PASSWORD) < 8:
        sys.exit("Imposta ADMIN_PASSWORD (almeno 8 caratteri) nel file .env")
    if "--reset" in sys.argv:
        Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with SessionLocal() as session:
        if session.scalar(select(User).limit(1)):
            print("Il database contiene gia' dei dati (usa --reset per ricrearlo).")
        else:
            insert_data(session)
