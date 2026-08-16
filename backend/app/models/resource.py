from sqlalchemy import (
    Column,
    Float,
    Integer,
    String,
)

from app.core.database import Base


class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True)

    resource_code = Column(
        String(50),
        unique=True,
        nullable=False,
    )

    name = Column(String(100), nullable=False)

    role = Column(String(100), nullable=False)

    department = Column(String(100))

    hourly_cost = Column(
        Float,
        nullable=False,
    )

    skill_level = Column(String(50))

    availability_hours = Column(
        Float,
        default=8.0,
    )

    active = Column(
        Integer,
        default=1,
    )