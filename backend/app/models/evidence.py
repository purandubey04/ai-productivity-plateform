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


class Evidence(Base):
    __tablename__ = "evidence"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        nullable=False,
    )

    source_type = Column(
        String(50),
        nullable=False,
    )

    source_id = Column(
        String(100),
    )

    description = Column(
        Text,
        nullable=False,
    )

    timestamp = Column(DateTime)

    relevance_score = Column(
        Float,
        default=0.0,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )