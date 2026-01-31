from sqlalchemy import (
    Column, Integer, String, Boolean, ForeignKey,
    Enum, JSON
)
from sqlalchemy.orm import relationship
from app.db.base import Base
from app.models.enums import ExamStatusEnum, SOPStatusEnum


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    # Academic Background
    education_level = Column(String)
    major = Column(String)
    graduation_year = Column(Integer)
    gpa = Column(String, nullable=True)

    # Study Goal
    intended_degree = Column(String)
    field_of_study = Column(String)
    target_intake_year = Column(Integer)
    preferred_countries = Column(JSON)  # ["USA", "Canada"]

    # Budget
    budget_range = Column(String)  # e.g. "20k-30k"
    funding_plan = Column(String)  # self / loan / scholarship

    # Exams & Readiness
    ielts_status = Column(Enum(ExamStatusEnum))
    gre_status = Column(Enum(ExamStatusEnum))
    sop_status = Column(Enum(SOPStatusEnum))

    # Completion flag
    is_complete = Column(Boolean, default=False)

    user = relationship("User", backref="profile")
