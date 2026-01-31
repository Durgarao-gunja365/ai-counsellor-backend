from sqlalchemy.orm import Session
from app.models.profile import Profile
from app.models.stage import UserStage
from app.models.shortlisted_university import ShortlistedUniversity
from app.models.task import AITask


def build_user_context(db: Session, user_id: int):
    profile = db.query(Profile).filter(Profile.user_id == user_id).first()
    stage = db.query(UserStage).filter(UserStage.user_id == user_id).first()
    locked_uni = db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.user_id == user_id,
        ShortlistedUniversity.is_locked == True
    ).first()
    tasks = db.query(AITask).filter(AITask.user_id == user_id).all()

    return {
        "profile": profile,
        "stage": stage.current_stage if stage else None,
        "locked_university": locked_uni,
        "tasks": tasks
    }
