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


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    incident_number = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )

    title = Column(String(255), nullable=False)

    service = Column(String(100), nullable=False)

    severity = Column(String(20), nullable=False)

    environment = Column(
        String(50),
        default="production",
    )

    region = Column(String(100))

    incident_type = Column(String(100))

    started_at = Column(DateTime, nullable=False)

    resolved_at = Column(DateTime)

    affected_users = Column(Integer, default=0)

    failed_transactions = Column(Integer, default=0)

    business_impact = Column(Text)

    status = Column(
        String(30),
        default="OPEN",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )