from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.task import AITask
from app.models.profile import Profile
from app.models.shortlisted_university import ShortlistedUniversity
from app.services.task_generator import generate_application_tasks

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/generate")
def generate_tasks(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(
        Profile.user_id == current_user.id
    ).first()

    locked = db.query(ShortlistedUniversity).filter(
        ShortlistedUniversity.user_id == current_user.id,
        ShortlistedUniversity.is_locked == True
    ).first()

    if not locked:
        raise HTTPException(
            status_code=403,
            detail="Lock a university to generate application tasks"
        )

    generate_application_tasks(db, current_user.id, profile, locked)

    return {"status": "Application tasks generated"}

@router.get("/")
def get_tasks(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tasks = db.query(AITask).filter(
        AITask.user_id == current_user.id
    ).all()

    return [
        {
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "completed": t.is_completed
        }
        for t in tasks
    ]


@router.post("/{task_id}/complete")
def complete_task(
    task_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.query(AITask).filter(
        AITask.id == task_id,
        AITask.user_id == current_user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task.is_completed = True
    db.commit()

    return {"status": "Task marked as complete"}


from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.application_task import ApplicationTask

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/{task_id}/toggle")
def toggle_task(task_id: int,
                db: Session = Depends(get_db),
                current_user=Depends(get_current_user)):

    task = db.query(ApplicationTask).filter_by(
        id=task_id,
        user_id=current_user.id
    ).first()

    if not task:
        return {"error": "Task not found"}

    task.is_completed = not task.is_completed
    db.commit()

    return {"success": True, "is_completed": task.is_completed}
