from sqlalchemy import Column, Integer, ForeignKey, Enum
from app.db.base import Base
from app.models.enums import StageEnum


class UserStage(Base):
    __tablename__ = "user_stages"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    current_stage = Column(Enum(StageEnum), default=StageEnum.ONBOARDING)
