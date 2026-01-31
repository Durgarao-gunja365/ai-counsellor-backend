from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.profile import Profile
from app.models.shortlisted_university import ShortlistedUniversity
from app.services.university_matcher import match_universities

router = APIRouter(prefix="/universities", tags=["Universities"])

@router.get("/preview")
def preview_universities(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(
        Profile.user_id == current_user.id
    ).first()

    if not profile:
        return {
            "universities": {"dream": [], "target": [], "safe": []},
            "preview": True
        }

    strength, results = match_universities(profile)

    return {
        "profile_strength": strength,
        "universities": results,
        "preview": True
    }


@router.get("/discover")
def discover_universities(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(
        Profile.user_id == current_user.id
    ).first()
    

    if not profile or not profile.is_complete:
        raise HTTPException(
            status_code=403,
            detail="Complete onboarding to discover universities"
        )

    strength, results = match_universities(profile)


    return {
        "profile_strength": strength,
        "universities": results
    }


@router.get("/why")
def why_university(
    university_name: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()

    prompt = f"""
Student profile:
- Major: {profile.major}
- Budget: {profile.budget_range}
- GPA: {profile.gpa}

University: {university_name}

Explain:
1. Why this university fits
2. Risks involved
3. Acceptance chance
"""

    text = f"""
Why {university_name}?

• Strong alignment with your major
• Fits within your budget range
• Good acceptance probability based on profile
• Solid post-graduation outcomes

Risks:
• Competitive admissions
• Requires strong SOP

Recommended Action:
• Strengthen SOP
• Apply early
"""


    return {
    "explanation": text.strip()
}


@router.post("/shortlist")
def shortlist_university(
    university_name: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    existing = db.query(ShortlistedUniversity).filter_by(
        user_id=current_user.id,
        university_name=university_name
    ).first()

    if existing:
        return {"message": "Already shortlisted"}

    uni = ShortlistedUniversity(
        user_id=current_user.id,
        university_name=university_name
    )
    db.add(uni)
    db.commit()

    return {"message": "University shortlisted"}


# @router.post("/lock")
# def lock_university(
#     university_name: str,
#     db: Session = Depends(get_db),
#     current_user=Depends(get_current_user)
# ):
#     # Unlock all others
#     db.query(ShortlistedUniversity).filter(
#         ShortlistedUniversity.user_id == current_user.id
#     ).update({"is_locked": False})

#     # Lock selected
#     uni = db.query(ShortlistedUniversity).filter_by(
#         user_id=current_user.id,
#         university_name=university_name
#     ).first()

#     if not uni:
#         raise HTTPException(404, "University not shortlisted")

#     uni.is_locked = True
#     db.commit()

#     return {
#         "message": f"{university_name} locked as final choice"
#     }

from app.services.task_generator import generate_application_tasks
from app.services.stage_engine import StageEngine

@router.post("/lock")
def lock_university(
    university_name: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    # Unlock all others
    db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.user_id == current_user.id
    ).update({"is_locked": False})

    uni = db.query(ShortlistedUniversity).filter_by(
        user_id=current_user.id,
        university_name=university_name
    ).first()

    if not uni:
        raise HTTPException(404, "University not shortlisted")

    uni.is_locked = True
    db.commit()

    # 🔥 Generate application tasks
    generate_application_tasks(db, current_user.id, university_name)

    # 🔁 Update stage
    StageEngine.evaluate_and_update_stage(db, current_user.id)

    return {"message": f"{university_name} locked and tasks generated"}


@router.get("/shortlisted")
def get_shortlisted(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db.query(ShortlistedUniversity).filter_by(
        user_id=current_user.id
    ).all()


@router.delete("/remove")
def remove_shortlisted_university(
    university_name: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    uni = db.query(ShortlistedUniversity).filter_by(
        user_id=current_user.id,
        university_name=university_name
    ).first()

    if not uni:
        raise HTTPException(status_code=404, detail="University not found")

    if uni.is_locked:
        raise HTTPException(
            status_code=400,
            detail="Cannot remove a locked university"
        )

    db.delete(uni)
    db.commit()

    return {"message": "University removed from shortlist"}
