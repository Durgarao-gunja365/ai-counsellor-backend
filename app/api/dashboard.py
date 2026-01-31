from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.profile import Profile
from app.models.shortlisted_university import ShortlistedUniversity
from app.models.user import User
from app.services.dashboard_service import build_dashboard
from app.services.stage_engine import StageEngine

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


# @router.get("/")
# def get_dashboard(
#     current_user: User = Depends(get_current_user),
#     db: Session = Depends(get_db)
# ):
#     if not current_user:
#         raise HTTPException(status_code=401, detail="Not authenticated")

#     profile = db.query(Profile).filter(
#         Profile.user_id == current_user.id
#     ).first()

#     if not profile or not profile.is_complete:
#         raise HTTPException(
#             status_code=403,
#             detail="Complete onboarding to access dashboard"
#         )

#     # 🔹 Delegate everything else to service
#     return build_dashboard(db, current_user.id)
from app.models.application_task import ApplicationTask

@router.get("/")
def get_dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(
        Profile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(403, "Profile not created")

    stage = StageEngine.evaluate_and_update_stage(db, current_user.id)

    locked = db.query(ShortlistedUniversity).filter_by(
        user_id=current_user.id,
        is_locked=True
    ).first()

    tasks = db.query(ApplicationTask).filter(
        ApplicationTask.user_id == current_user.id
    ).all()

    completed = sum(1 for t in tasks if t.is_completed)
    total = len(tasks)

    progress = int((completed / total) * 100) if total > 0 else 0

    return {
        "stage": stage,
        "profile": {
            "education_level": profile.education_level,
            "major": profile.major,
            "budget_range": profile.budget_range,
            "intended_degree": profile.intended_degree
        },
        "locked_university": locked.university_name if locked else None,
        "tasks": [
            {
                "id": t.id,
                "title": t.title,
                "is_completed": t.is_completed
            } for t in tasks
        ],
        "progress": progress
    }
