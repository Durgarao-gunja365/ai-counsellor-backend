from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.stage_engine import StageEngine

router = APIRouter()

@router.post("/debug/evaluate-stage/{user_id}")
def evaluate_stage(user_id: int, db: Session = Depends(get_db)):
    stage = StageEngine.evaluate_and_update_stage(db, user_id)
    return {"current_stage": stage}

from fastapi import APIRouter, Depends
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/debug", tags=["Debug"])


@router.get("/me")
def read_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "name": current_user.full_name
    }
