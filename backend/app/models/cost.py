from sqlalchemy import (
    Column,
    Float,
    Integer,
    String,
)

from app.core.database import Base


class CostRecord(Base):
    __tablename__ = "cost_records"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        nullable=False,
    )

    execution_id = Column(
        Integer,
        nullable=True,
    )

    cost_type = Column(
        String(50),
        nullable=False,
    )

    category = Column(
        String(100),
        nullable=False,
    )

    quantity = Column(
        Float,
        default=0.0,
    )

    unit_cost = Column(
        Float,
        default=0.0,
    )

    total_cost = Column(
        Float,
        default=0.0,
    )

    currency = Column(
        String(10),
        default="INR",
    )