"""Prenotazioni delle visite e calcolo del prezzo dei biglietti."""
from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Booking, Tariff, Ticket, User
from app.schemas import BookingIn, BookingOut, TariffOut
from app.security import get_current_user

router = APIRouter(prefix="/api", tags=["Prenotazioni"])

# Fasce orarie ricavate dagli orari riportati dalla stampa (9-13 e 16-20)
TIME_SLOTS = ["09:00", "10:00", "11:00", "12:00", "16:00", "17:00", "18:00", "19:00"]
# Numero massimo di persone per fascia oraria (valore dimostrativo)
SLOT_CAPACITY = 30


def group_discount(people: int) -> int:
    """Sconto per gruppi in percentuale (delibera del Comune di Milazzo, giugno 2026)."""
    if people >= 25:
        return 30
    if people >= 10:
        return 20
    return 0


def booked_people(db: Session, visit_date: date, time_slot: str) -> int:
    """Persone gia' prenotate in una fascia (le prenotazioni annullate non contano)."""
    total = db.scalar(
        select(func.sum(Booking.people)).where(
            Booking.visit_date == visit_date,
            Booking.time_slot == time_slot,
            Booking.status != "annullata",
        )
    )
    return total or 0


@router.get("/tariffs", response_model=list[TariffOut])
def list_tariffs(db: Session = Depends(get_db)):
    return db.scalars(select(Tariff).order_by(Tariff.id)).all()


@router.get("/availability")
def availability(visit_date: date, db: Session = Depends(get_db)):
    """Posti liberi per ogni fascia oraria di una data."""
    return [
        {"time_slot": slot, "free": max(SLOT_CAPACITY - booked_people(db, visit_date, slot), 0)}
        for slot in TIME_SLOTS
    ]


@router.post("/bookings", response_model=BookingOut, status_code=201)
def create_booking(data: BookingIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Crea una prenotazione: controlla data, fascia e posti, poi calcola il totale."""
    if data.visit_date < date.today() or data.visit_date > date.today() + timedelta(days=90):
        raise HTTPException(status_code=400, detail="Scegli una data entro i prossimi 90 giorni")
    if data.time_slot not in TIME_SLOTS:
        raise HTTPException(status_code=400, detail="Fascia oraria non valida")

    tickets = [t for t in data.tickets if t.quantity > 0]
    people = sum(t.quantity for t in tickets)
    if people == 0:
        raise HTTPException(status_code=400, detail="Indica almeno un biglietto")

    free = SLOT_CAPACITY - booked_people(db, data.visit_date, data.time_slot)
    if people > free:
        raise HTTPException(status_code=409, detail=f"Posti non sufficienti: ne restano {free}")

    booking = Booking(user_id=user.id, visit_date=data.visit_date, time_slot=data.time_slot, people=people)
    subtotal = 0.0
    for t in tickets:
        tariff = db.get(Tariff, t.tariff_id)
        if tariff is None:
            raise HTTPException(status_code=400, detail="Tariffa non valida")
        booking.tickets.append(Ticket(tariff_id=tariff.id, quantity=t.quantity, unit_price=tariff.price))
        subtotal += float(tariff.price) * t.quantity
    booking.total = round(subtotal * (100 - group_discount(people)) / 100, 2)

    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@router.get("/bookings/mine", response_model=list[BookingOut])
def my_bookings(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.scalars(
        select(Booking).where(Booking.user_id == user.id).order_by(Booking.visit_date.desc())
    ).all()


@router.post("/bookings/{booking_id}/cancel", response_model=BookingOut)
def cancel_booking(booking_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    booking = db.get(Booking, booking_id)
    if booking is None or booking.user_id != user.id:
        raise HTTPException(status_code=404, detail="Prenotazione non trovata")
    if booking.visit_date < date.today():
        raise HTTPException(status_code=400, detail="Non puoi annullare una visita gia' passata")
    booking.status = "annullata"
    db.commit()
    db.refresh(booking)
    return booking
