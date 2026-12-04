"""Connessione al database PostgreSQL con SQLAlchemy."""
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import DATABASE_URL

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    """Apre una sessione per ogni richiesta e la chiude alla fine."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
