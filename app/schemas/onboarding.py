from pydantic import BaseModel
from typing import List, Optional
from app.models.enums import ExamStatusEnum, SOPStatusEnum


class AcademicBackground(BaseModel):
    education_level: str
    major: str
    graduation_year: int
    gpa: Optional[str] = None


class StudyGoal(BaseModel):
    intended_degree: str
    field_of_study: str
    target_intake_year: int
    preferred_countries: List[str]


class BudgetInfo(BaseModel):
    budget_range: str
    funding_plan: str


class ExamReadiness(BaseModel):
    ielts_status: ExamStatusEnum
    gre_status: ExamStatusEnum
    sop_status: SOPStatusEnum
