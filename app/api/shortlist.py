from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.services.shortlist_service import (
    shortlist_university,
    lock_university,
    unlock_university
)

router = APIRouter(prefix="/shortlist", tags=["Shortlisting"])

@router.post("/add")
def add_to_shortlist(
    university_id: int,
    category: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    shortlist_university(
        db,
        user_id=current_user.id,
        university_id=university_id,
        category=category
    )
    return {"status": "University shortlisted"}

@router.post("/lock/{shortlist_id}")
def lock(
    shortlist_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    lock_university(db, current_user.id, shortlist_id)
    return {
        "status": "University locked",
        "warning": "Application strategy now fixed"
    }

@router.post("/unlock")
def unlock(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    unlock_university(db, current_user.id)
    return {
        "status": "University unlocked",
        "warning": "Application strategy reset"
    }
