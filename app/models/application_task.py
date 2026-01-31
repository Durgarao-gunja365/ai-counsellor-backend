from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from app.db.base import Base

class ApplicationTask(Base):
    __tablename__ = "application_tasks"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    university_name = Column(String)

    title = Column(String)
    is_completed = Column(Boolean, default=False)
