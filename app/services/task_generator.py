from sqlalchemy.orm import Session
from app.models.task import AITask
from app.models.profile import Profile
from app.models.shortlisted_university import ShortlistedUniversity


def clear_existing_tasks(db: Session, user_id: int):
    db.query(AITask).filter(AITask.user_id == user_id).delete()
    db.commit()

def generate_application_tasks(
    db: Session,
    user_id: int,
    profile: Profile,
    locked_university: ShortlistedUniversity
):
    clear_existing_tasks(db, user_id)

    tasks = []

    # SOP tasks
    if profile.sop_status != "ready":
        tasks.append(AITask(
            user_id=user_id,
            title="Draft Statement of Purpose",
            description="Write SOP tailored to the selected university",
            stage="application"
        ))

        tasks.append(AITask(
            user_id=user_id,
            title="Review and finalize SOP",
            description="Refine SOP and align with university expectations",
            stage="application"
        ))

    # Exam tasks
    if profile.ielts_status != "completed":
        tasks.append(AITask(
            user_id=user_id,
            title="Prepare for IELTS",
            description="Study and practice for IELTS exam",
            stage="application"
        ))

        tasks.append(AITask(
            user_id=user_id,
            title="Book IELTS exam slot",
            description="Register and schedule IELTS test",
            stage="application"
        ))

    if profile.gre_status != "completed":
        tasks.append(AITask(
            user_id=user_id,
            title="Prepare for GRE",
            description="Start GRE preparation for admission requirements",
            stage="application"
        ))

    # Documents
    tasks.extend([
        AITask(
            user_id=user_id,
            title="Collect academic transcripts",
            description="Gather official transcripts from institution",
            stage="application"
        ),
        AITask(
            user_id=user_id,
            title="Prepare Letters of Recommendation",
            description="Contact recommenders and draft LORs",
            stage="application"
        )
    ])

    # Application
    tasks.append(AITask(
        user_id=user_id,
        title="Submit application",
        description="Complete and submit university application form",
        stage="application"
    ))

    db.add_all(tasks)
    db.commit()

from app.models.application_task import ApplicationTask

DEFAULT_TASKS = [
    "Draft Statement of Purpose (SOP)",
    "Book IELTS / TOEFL exam",
    "Prepare academic transcripts",
    "Request Letters of Recommendation",
    "Fill university application form",
]

def generate_application_tasks(db, user_id, university_name):
    # ✅ DELETE existing tasks FIRST
    db.query(ApplicationTask).filter(
        ApplicationTask.user_id == user_id
    ).delete()

    # ✅ THEN create fresh tasks
    for title in DEFAULT_TASKS:
        db.add(ApplicationTask(
            user_id=user_id,
            university_name=university_name,
            title=title,
            is_completed=False
        ))

    db.commit()
