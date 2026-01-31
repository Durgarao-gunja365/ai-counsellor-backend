from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.services.counsellor_context import build_user_context
from app.services.counsellor_prompt import build_prompt
from app.services.counsellor_engine import run_ai
from app.services.counsellor_actions import execute_actions
from app.services.counsellor_service import generate_counsellor_response
router = APIRouter(prefix="/counsellor", tags=["AI Counsellor"])

@router.post("/ask")
def ask_counsellor(
    question: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    context = build_user_context(db, current_user.id)
    prompt = build_prompt(context, question)

    ai_response = run_ai(prompt)

    # OPTIONAL: auto-execute actions
    execute_actions(db, current_user.id, ai_response["actions"])

    return ai_response

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.profile import Profile
from app.models.stage import UserStage
from app.models.task import AITask
from app.models.ai_response import AIResponse

from fastapi import APIRouter
from app.schemas.counsellor import CounsellorInput
from app.services.counsellor_logic import (
    recommend_universities,
    counsellor_reasoning
)

router = APIRouter(prefix="/counsellor", tags=["Counsellor"])

@router.post("/guide")
def counsellor_guide(data: CounsellorInput):
    universities = recommend_universities(data)
    reasoning = counsellor_reasoning(data)

    return {
        "reasoning": reasoning,
        "universities": universities
    }


@router.get("/reason")
def counsellor_reason(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    stage = db.query(UserStage).filter(UserStage.user_id == current_user.id).first()

    cached = db.query(AIResponse).filter(
        AIResponse.user_id == current_user.id,
        AIResponse.stage == stage.current_stage
    ).order_by(AIResponse.created_at.desc()).first()

    if cached:
        return {"reasoning": cached.content, "cached": True}

    # generate fresh
    tasks = db.query(AITask).filter(
        AITask.user_id == current_user.id,
        AITask.is_completed == False
    ).all()

    text = generate_counsellor_response(
        profile,
        stage.current_stage,
        "shortlisted universities",
        [t.title for t in tasks]
    )

    db.add(AIResponse(
        user_id=current_user.id,
        stage=stage.current_stage,
        content=text
    ))
    db.commit()

    return {"reasoning": text, "cached": False}
