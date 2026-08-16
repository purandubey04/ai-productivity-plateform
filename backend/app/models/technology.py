from sqlalchemy import (
    Column,
    Float,
    Integer,
    String,
)

from app.core.database import Base


class Technology(Base):
    __tablename__ = "technologies"

    id = Column(Integer, primary_key=True)

    technology_code = Column(
        String(50),
        unique=True,
        nullable=False,
    )

    name = Column(
        String(100),
        nullable=False,
    )

    category = Column(String(100))

    billing_model = Column(String(50))

    unit = Column(String(50))

    unit_cost = Column(Float, default=0.0)

    active = Column(Integer, default=1)