from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from app.db.base import Base

class ShortlistedUniversity(Base):
    __tablename__ = "shortlisted_universities"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    university_name = Column(String, nullable=False)

    is_locked = Column(Boolean, default=False)
