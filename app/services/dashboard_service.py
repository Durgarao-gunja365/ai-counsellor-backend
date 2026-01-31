# from app.models.profile import Profile
# from app.services.stage_engine import StageEngine
# from app.models.shortlisted_university import ShortlistedUniversity

# def build_dashboard(db, user_id: int):
#     profile = db.query(Profile).filter(Profile.user_id == user_id).first()

#     # Update and get current stage
#     stage = StageEngine.evaluate_and_update_stage(db, user_id)

#     # Locked university (if any)
#     locked = db.query(ShortlistedUniversity).filter(
#         ShortlistedUniversity.user_id == user_id,
#         ShortlistedUniversity.is_locked == True
#     ).first()

#     return {
#         "profile": {
#             "education_level": profile.education_level,
#             "major": profile.major,
#             "graduation_year": profile.graduation_year,
#             "gpa": profile.gpa,
#             "intended_degree": profile.intended_degree,
#             "field_of_study": profile.field_of_study,
#             "target_intake_year": profile.target_intake_year,
#             "preferred_countries": profile.preferred_countries,
#             "budget_range": profile.budget_range,
#             "funding_plan": profile.funding_plan,
#             "exams": {
#                 "ielts": profile.ielts_status,
#                 "gre": profile.gre_status,
#                 "sop": profile.sop_status,
#             },
#             "is_complete": profile.is_complete
#         },
#         "stage": stage.value,
#         "locked_university": locked.university_name if locked else None
#     }


from app.models.profile import Profile
from app.services.stage_engine import StageEngine
from app.models.shortlisted_university import ShortlistedUniversity
from app.models.application_task import ApplicationTask

def build_dashboard(db, user_id: int):
    profile = db.query(Profile).filter(Profile.user_id == user_id).first()

    # Update and get current stage
    stage = StageEngine.evaluate_and_update_stage(db, user_id)

    # Locked university (if any)
    locked = db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.user_id == user_id,
        ShortlistedUniversity.is_locked.is_(True)
    ).first()

    # AI tasks / todos
    tasks = db.query(ApplicationTask).filter(
        ApplicationTask.user_id == user_id
    ).all()

    return {
        "profile": {
            "education_level": profile.education_level,
            "major": profile.major,
            "graduation_year": profile.graduation_year,
            "gpa": profile.gpa,
            "intended_degree": profile.intended_degree,
            "field_of_study": profile.field_of_study,
            "target_intake_year": profile.target_intake_year,
            "preferred_countries": profile.preferred_countries,
            "budget_range": profile.budget_range,
            "funding_plan": profile.funding_plan,
            "exams": {
                "ielts": profile.ielts_status,
                "gre": profile.gre_status,
                "sop": profile.sop_status,
            },
            "is_complete": profile.is_complete,
        },
        "stage": stage.value,
        "locked_university": locked.university_name if locked else None,
        "ai_todos": [
            {"id": t.id, "title": t.title, "done": t.is_completed}
            for t in tasks
        ]
    }
