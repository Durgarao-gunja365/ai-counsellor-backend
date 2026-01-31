from enum import Enum


class StageEnum(str, Enum):
    ONBOARDING = "onboarding"
    DISCOVERY = "discovery"
    FINALIZATION = "finalization"
    APPLICATION = "application"


class StrengthEnum(str, Enum):
    STRONG = "strong"
    AVERAGE = "average"
    WEAK = "weak"


class ExamStatusEnum(str, Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class SOPStatusEnum(str, Enum):
    NOT_STARTED = "not_started"
    DRAFT = "draft"
    READY = "ready"
