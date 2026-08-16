from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)

from app.core.database import Base


class ProcessExecution(Base):
    __tablename__ = "process_executions"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        nullable=False,
    )

    mode = Column(
        String(30),
        nullable=False,
    )

    started_at = Column(DateTime)

    completed_at = Column(DateTime)

    total_duration_seconds = Column(
        Float,
        default=0.0,
    )

    total_active_seconds = Column(
        Float,
        default=0.0,
    )

    total_waiting_seconds = Column(
        Float,
        default=0.0,
    )

    status = Column(
        String(30),
        default="STARTED",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )


class ProcessStep(Base):
    __tablename__ = "process_steps"

    id = Column(Integer, primary_key=True)

    execution_id = Column(
        Integer,
        ForeignKey("process_executions.id"),
        nullable=False,
    )

    step_number = Column(
        Integer,
        nullable=False,
    )

    activity = Column(
        String(255),
        nullable=False,
    )

    actor_type = Column(
        String(30),
        nullable=False,
    )

    actor_id = Column(String(100))

    role = Column(String(100))

    technology_id = Column(
        Integer,
        ForeignKey("technologies.id"),
        nullable=True,
    )

    started_at = Column(DateTime)

    completed_at = Column(DateTime)

    active_seconds = Column(
        Float,
        default=0.0,
    )

    waiting_seconds = Column(
        Float,
        default=0.0,
    )

    status = Column(
        String(30),
        default="COMPLETED",
    )