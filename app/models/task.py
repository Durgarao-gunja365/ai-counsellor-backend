from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from app.db.base import Base


class AITask(Base):
    __tablename__ = "ai_tasks"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    title = Column(String, nullable=False)
    description = Column(String)
    stage = Column(String)

    is_completed = Column(Boolean, default=False)
