"""Invio delle valutazioni da parte dei visitatori registrati."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Feedback, User
from app.schemas import FeedbackIn
from app.security import get_current_user

router = APIRouter(prefix="/api", tags=["Feedback"])


@router.post("/feedback", status_code=201)
def send_feedback(data: FeedbackIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.add(Feedback(user_id=user.id, rating=data.rating, comment=data.comment))
    db.commit()
    return {"message": "Grazie per la tua valutazione!"}
