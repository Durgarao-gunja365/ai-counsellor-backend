from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.profile import Profile
from app.models.user import User

from app.services.stage_engine import StageEngine
from app.schemas.onboarding import (
    AcademicBackground,
    StudyGoal,
    BudgetInfo,
    ExamReadiness
)

router = APIRouter(prefix="/onboarding", tags=["Onboarding"])


def get_profile(db: Session, user_id: int) -> Profile:
    return db.query(Profile).filter(Profile.user_id == user_id).first()
@router.post("/academic")
def save_academic_background(
    data: AcademicBackground,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = get_profile(db, current_user.id)

    profile.education_level = data.education_level
    profile.major = data.major
    profile.graduation_year = data.graduation_year
    profile.gpa = data.gpa

    db.commit()
    StageEngine.evaluate_and_update_stage(db, current_user.id)

    return {"status": "Academic background saved"}


@router.post("/study-goal")
def save_study_goal(
    data: StudyGoal,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = get_profile(db, current_user.id)

    profile.intended_degree = data.intended_degree
    profile.field_of_study = data.field_of_study
    profile.target_intake_year = data.target_intake_year
    profile.preferred_countries = data.preferred_countries

    db.commit()
    StageEngine.evaluate_and_update_stage(db, current_user.id)

    return {"status": "Study goal saved"}


@router.post("/budget")
def save_budget(
    data: BudgetInfo,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = get_profile(db, current_user.id)

    profile.budget_range = data.budget_range
    profile.funding_plan = data.funding_plan

    db.commit()
    StageEngine.evaluate_and_update_stage(db, current_user.id)

    return {"status": "Budget saved"}


@router.post("/exams")
def save_exam_readiness(
    data: ExamReadiness,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = get_profile(db, current_user.id)

    profile.ielts_status = data.ielts_status
    profile.gre_status = data.gre_status
    profile.sop_status = data.sop_status

    # ✅ MARK PROFILE COMPLETE
    profile.is_complete = True

    db.commit()
    StageEngine.evaluate_and_update_stage(db, current_user.id)

    return {
        "status": "Onboarding completed",
        "profile_complete": True
    }
