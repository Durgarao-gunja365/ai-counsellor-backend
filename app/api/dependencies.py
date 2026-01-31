from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.stage import UserStage
from app.models.enums import StageEnum


def require_stage(min_stage: StageEnum):
    def checker(
        user_id: int,
        db: Session = Depends(get_db)
    ):
        stage = db.query(UserStage).filter(UserStage.user_id == user_id).first()

        if not stage or stage.current_stage.value < min_stage.value:
            raise HTTPException(
                status_code=403,
                detail="Stage not unlocked"
            )
        return True

    return checker
