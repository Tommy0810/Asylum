"""Schemi Pydantic: validano i dati ricevuti e definiscono quelli restituiti dalle API."""
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ---------- Utenti ----------
class RegisterIn(BaseModel):
    first_name: str = Field(min_length=1, max_length=80)
    last_name: str = Field(min_length=1, max_length=80)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    city: str | None = Field(default=None, max_length=80)

    @field_validator("password")
    @classmethod
    def password_max_72_bytes(cls, value: str) -> str:
        # bcrypt usa al massimo 72 byte: le lettere accentate occupano 2 byte
        if len(value.encode()) > 72:
            raise ValueError("La password e' troppo lunga")
        return value


class LoginIn(BaseModel):
    email: str
    password: str


class UserOut(Schema):
    id: int
    first_name: str
    last_name: str
    email: str
    role: str
    city: str | None
    created_at: datetime


class TokenOut(BaseModel):
    token: str
    user: UserOut


# ---------- Catalogo ----------
class CategoryOut(Schema):
    id: int
    name: str


class RoomOut(Schema):
    id: int
    name: str
    description: str
    image: str | None


class ItemIn(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    inventory_code: str = Field(min_length=1, max_length=40)
    description: str = Field(min_length=1)
    image: str | None = Field(default=None, max_length=200)
    category_id: int
    room_id: int | None = None


class ItemOut(Schema):
    id: int
    title: str
    inventory_code: str
    description: str
    image: str | None
    is_demo: bool
    category: CategoryOut
    room: RoomOut | None


# ---------- Prenotazioni ----------
class TariffOut(Schema):
    id: int
    name: str
    price: float
    note: str | None


class TicketIn(BaseModel):
    tariff_id: int
    quantity: int = Field(ge=0, le=30)


class BookingIn(BaseModel):
    visit_date: date
    time_slot: str
    tickets: list[TicketIn]


class TicketOut(Schema):
    quantity: int
    unit_price: float
    tariff: TariffOut


class BookingOut(Schema):
    id: int
    visit_date: date
    time_slot: str
    people: int
    total: float
    status: str
    created_at: datetime
    tickets: list[TicketOut]


class BookingAdminOut(BookingOut):
    user: UserOut


class StatusIn(BaseModel):
    status: str = Field(pattern="^(in_attesa|confermata|annullata)$")


# ---------- Feedback ----------
class FeedbackIn(BaseModel):
    rating: int = Field(ge=1, le=5)
    comment: str | None = Field(default=None, max_length=1000)


class FeedbackOut(Schema):
    id: int
    rating: int
    comment: str | None
    created_at: datetime
    user: UserOut | None
