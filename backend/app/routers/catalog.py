"""Catalogo digitale e sale del museo (consultazione pubblica)."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category, CulturalItem, Room
from app.schemas import CategoryOut, ItemOut, RoomOut

router = APIRouter(prefix="/api", tags=["Catalogo"])


@router.get("/rooms", response_model=list[RoomOut])
def list_rooms(db: Session = Depends(get_db)):
    return db.scalars(select(Room).order_by(Room.position)).all()


@router.get("/categories", response_model=list[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return db.scalars(select(Category).order_by(Category.name)).all()


@router.get("/items", response_model=list[ItemOut])
def list_items(
    search: str | None = None,
    category_id: int | None = None,
    room_id: int | None = None,
    db: Session = Depends(get_db),
):
    """Elenco delle schede con ricerca per testo e filtri per categoria e sala."""
    query = select(CulturalItem).order_by(CulturalItem.title)
    if search:
        text = f"%{search}%"
        query = query.where(or_(CulturalItem.title.ilike(text), CulturalItem.description.ilike(text)))
    if category_id:
        query = query.where(CulturalItem.category_id == category_id)
    if room_id:
        query = query.where(CulturalItem.room_id == room_id)
    return db.scalars(query).all()


@router.get("/items/{item_id}", response_model=ItemOut)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(CulturalItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Scheda non trovata")
    return item
