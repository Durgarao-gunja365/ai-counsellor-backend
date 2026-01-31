from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.models.stage import UserStage
from app.models.shortlisted_university import ShortlistedUniversity
from app.models.enums import StageEnum


class StageEngine:
    """
    Single source of truth for user stage transitions.
    NO other file should modify user stage.
    """

    @staticmethod
    def evaluate_and_update_stage(db: Session, user_id: int) -> StageEnum:

        profile = db.query(Profile).filter(
            Profile.user_id == user_id
        ).first()

        stage_row = db.query(UserStage).filter(
            UserStage.user_id == user_id
        ).first()

        # 🔒 SAFETY: ensure stage row exists
        if not stage_row:
            stage_row = UserStage(
                user_id=user_id,
                current_stage=StageEnum.ONBOARDING
            )
            db.add(stage_row)
            db.commit()

        # 1️⃣ ONBOARDING
        if not profile or not profile.is_complete:
            if stage_row.current_stage != StageEnum.ONBOARDING:
                stage_row.current_stage = StageEnum.ONBOARDING
                db.commit()
            return StageEnum.ONBOARDING

        # Count shortlisted universities
        shortlisted_count = db.query(ShortlistedUniversity).filter(
            ShortlistedUniversity.user_id == user_id
        ).count()

        # 2️⃣ DISCOVERY (no shortlist yet)
        if shortlisted_count == 0:
            if stage_row.current_stage != StageEnum.DISCOVERY:
                stage_row.current_stage = StageEnum.DISCOVERY
                db.commit()
            return StageEnum.DISCOVERY

        # Count locked universities
        locked_count = db.query(ShortlistedUniversity).filter(
            ShortlistedUniversity.user_id == user_id,
            ShortlistedUniversity.is_locked.is_(True)
        ).count()

        # 3️⃣ FINALIZATION (shortlisted but not locked)
        if locked_count == 0:
            if stage_row.current_stage != StageEnum.FINALIZATION:
                stage_row.current_stage = StageEnum.FINALIZATION
                db.commit()
            return StageEnum.FINALIZATION

        # 4️⃣ APPLICATION (locked university exists)
        if stage_row.current_stage != StageEnum.APPLICATION:
            stage_row.current_stage = StageEnum.APPLICATION
            db.commit()

        return StageEnum.APPLICATION
