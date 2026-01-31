from pydantic import BaseModel
from typing import List

class CounsellorInput(BaseModel):
    education_level: str
    major: str
    gpa: float
    budget_range: str
    preferred_countries: List[str]
    intended_degree: str
