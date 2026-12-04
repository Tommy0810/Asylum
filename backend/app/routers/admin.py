"""Area amministrativa: dashboard, prenotazioni, visitatori, catalogo e feedback.

Tutti gli endpoint richiedono un utente con ruolo "admin".
"""
from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import extract, func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Booking, Category, CulturalItem, Feedback, Room, User
from app.schemas import BookingAdminOut, FeedbackOut, ItemIn, ItemOut, StatusIn, UserOut
from app.security import get_admin

router = APIRouter(prefix="/api/admin", tags=["Amministrazione"], dependencies=[Depends(get_admin)])

MONTHS = ["Gen", "Feb", "Mar", "Apr", "Mag", "Giu", "Lug", "Ago", "Set", "Ott", "Nov", "Dic"]


def count_bookings(db: Session, status: str) -> int:
    return db.scalar(select(func.count(Booking.id)).where(Booking.status == status))


@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    """Indicatori e dati per i grafici, calcolati dal database."""
    year = date.today().year

    # prenotazioni (non annullate) e visitatori per mese dell'anno in corso
    monthly = db.execute(
        select(extract("month", Booking.visit_date), func.count(Booking.id), func.sum(Booking.people))
        .where(extract("year", Booking.visit_date) == year, Booking.status != "annullata")
        .group_by(extract("month", Booking.visit_date))
    ).all()
    by_month = {int(m): (n, p) for m, n, p in monthly}

    ratings = dict(db.execute(select(Feedback.rating, func.count(Feedback.id)).group_by(Feedback.rating)).all())
    average = db.scalar(select(func.avg(Feedback.rating)))

    return {
        "visitors": db.scalar(select(func.count(User.id)).where(User.role == "visitor")),
        "bookings": db.scalar(select(func.count(Booking.id))),
        "confirmed": count_bookings(db, "confermata"),
        "pending": count_bookings(db, "in_attesa"),
        "cancelled": count_bookings(db, "annullata"),
        "items": db.scalar(select(func.count(CulturalItem.id))),
        "rating_average": round(float(average), 1) if average else None,
        "months": MONTHS,
        "bookings_per_month": [by_month.get(m, (0, 0))[0] for m in range(1, 13)],
        "people_per_month": [int(by_month.get(m, (0, 0))[1] or 0) for m in range(1, 13)],
        "ratings": [ratings.get(r, 0) for r in range(1, 6)],
    }


# ---------- Prenotazioni ----------
@router.get("/bookings", response_model=list[BookingAdminOut])
def all_bookings(status: str | None = None, db: Session = Depends(get_db)):
    query = select(Booking).order_by(Booking.visit_date.desc(), Booking.time_slot)
    if status:
        query = query.where(Booking.status == status)
    return db.scalars(query).all()


@router.patch("/bookings/{booking_id}", response_model=BookingAdminOut)
def change_status(booking_id: int, data: StatusIn, db: Session = Depends(get_db)):
    """Conferma o annulla una prenotazione."""
    booking = db.get(Booking, booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="Prenotazione non trovata")
    booking.status = data.status
    db.commit()
    db.refresh(booking)
    return booking


# ---------- Visitatori ----------
@router.get("/visitors")
def visitors(db: Session = Depends(get_db)):
    """Visitatori registrati con il numero di prenotazioni effettuate."""
    rows = db.execute(
        select(User, func.count(Booking.id))
        .outerjoin(Booking, Booking.user_id == User.id)
        .where(User.role == "visitor")
        .group_by(User.id)
        .order_by(User.last_name)
    ).all()
    return [{**UserOut.model_validate(u).model_dump(), "bookings": n} for u, n in rows]


# ---------- Catalogo ----------
def check_references(data: ItemIn, db: Session):
    if db.get(Category, data.category_id) is None:
        raise HTTPException(status_code=400, detail="Categoria non valida")
    if data.room_id and db.get(Room, data.room_id) is None:
        raise HTTPException(status_code=400, detail="Sala non valida")


@router.post("/items", response_model=ItemOut, status_code=201)
def create_item(data: ItemIn, db: Session = Depends(get_db)):
    check_references(data, db)
    if db.scalar(select(CulturalItem).where(CulturalItem.inventory_code == data.inventory_code)):
        raise HTTPException(status_code=409, detail="Codice inventario gia' usato")
    item = CulturalItem(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put("/items/{item_id}", response_model=ItemOut)
def update_item(item_id: int, data: ItemIn, db: Session = Depends(get_db)):
    item = db.get(CulturalItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Scheda non trovata")
    check_references(data, db)
    duplicate = db.scalar(select(CulturalItem).where(
        CulturalItem.inventory_code == data.inventory_code, CulturalItem.id != item_id))
    if duplicate:
        raise HTTPException(status_code=409, detail="Codice inventario gia' usato")
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(CulturalItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Scheda non trovata")
    db.delete(item)
    db.commit()
    return {"message": "Scheda eliminata"}


# ---------- Feedback ----------
@router.get("/feedback", response_model=list[FeedbackOut])
def all_feedback(db: Session = Depends(get_db)):
    return db.scalars(select(Feedback).order_by(Feedback.created_at.desc())).all()


@router.delete("/feedback/{feedback_id}")
def delete_feedback(feedback_id: int, db: Session = Depends(get_db)):
    feedback = db.get(Feedback, feedback_id)
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback non trovato")
    db.delete(feedback)
    db.commit()
    return {"message": "Feedback eliminato"}
