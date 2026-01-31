from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.shortlisted_university import ShortlistedUniversity


def shortlist_university(
    db: Session,
    user_id: int,
    university_id: int,
    category: str
):
    existing = db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.user_id == user_id,
        ShortlistedUniversity.university_id == university_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="University already shortlisted"
        )

    shortlist = ShortlistedUniversity(
        user_id=user_id,
        university_id=university_id,
        category=category,
        is_locked=False
    )

    db.add(shortlist)
    db.commit()

def lock_university(db: Session, user_id: int, shortlist_id: int):
    locked = db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.user_id == user_id,
        ShortlistedUniversity.is_locked == True
    ).first()

    if locked:
        raise HTTPException(
            status_code=400,
            detail="A university is already locked"
        )

    target = db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.id == shortlist_id,
        ShortlistedUniversity.user_id == user_id
    ).first()

    if not target:
        raise HTTPException(status_code=404, detail="Shortlist not found")

    target.is_locked = True
    db.commit()

def unlock_university(db: Session, user_id: int):
    locked = db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.user_id == user_id,
        ShortlistedUniversity.is_locked == True
    ).first()

    if not locked:
        raise HTTPException(
            status_code=400,
            detail="No locked university to unlock"
        )

    locked.is_locked = False
    db.commit()
