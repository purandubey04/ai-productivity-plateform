from sqlalchemy import (
    Boolean,
    Column,
    Float,
    Integer,
)

from app.core.database import Base


class QualityEvaluation(Base):
    __tablename__ = "quality_evaluations"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        nullable=False,
    )

    root_cause_correct = Column(
        Boolean,
        default=False,
    )

    trigger_correct = Column(
        Boolean,
        default=False,
    )

    contributing_factor_correct = Column(
        Boolean,
        default=False,
    )

    evidence_coverage = Column(
        Float,
        default=0.0,
    )

    timeline_accuracy = Column(
        Float,
        default=0.0,
    )

    recommendation_quality = Column(
        Float,
        default=0.0,
    )

    human_accepted = Column(
        Boolean,
        default=False,
    )

    rework_required = Column(
        Boolean,
        default=False,
    )