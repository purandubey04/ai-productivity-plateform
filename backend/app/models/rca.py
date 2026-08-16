from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Integer,
    String,
    Text,
)

from app.core.database import Base


class RCAResult(Base):
    __tablename__ = "rca_results"

    id = Column(
        Integer,
        primary_key=True,
    )

    incident_id = Column(
        Integer,
        nullable=False,
    )

    root_cause = Column(
        Text,
        nullable=False,
    )

    trigger = Column(
        Text,
        nullable=True,
    )

    contributing_factor = Column(
        Text,
        nullable=True,
    )

    confidence = Column(
        Float,
        default=0.0,
    )

    evidence_count = Column(
        Integer,
        default=0,
    )

    generated_by = Column(
        String(100),
        nullable=True,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )