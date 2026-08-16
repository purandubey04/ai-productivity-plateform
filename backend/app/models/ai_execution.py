from sqlalchemy import (
    Column,
    Float,
    Integer,
    String,
)

from app.core.database import Base


class AIExecution(Base):
    __tablename__ = "ai_executions"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        nullable=False,
    )

    process_step_id = Column(
        Integer,
        nullable=True,
    )

    agent_name = Column(
        String(100),
        nullable=False,
    )

    model = Column(
        String(100),
        nullable=False,
    )

    input_tokens = Column(
        Integer,
        default=0,
    )

    output_tokens = Column(
        Integer,
        default=0,
    )

    total_tokens = Column(
        Integer,
        default=0,
    )

    execution_time_ms = Column(
        Float,
        default=0.0,
    )

    api_calls = Column(
        Integer,
        default=0,
    )

    prompt_cost = Column(
        Float,
        default=0.0,
    )

    completion_cost = Column(
        Float,
        default=0.0,
    )

    embedding_cost = Column(
        Float,
        default=0.0,
    )

    compute_cost = Column(
        Float,
        default=0.0,
    )

    confidence = Column(
        Float,
        default=0.0,
    )

    status = Column(
        String(30),
        default="COMPLETED",
    )