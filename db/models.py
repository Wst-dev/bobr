from typing import Dict, List, Optional

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy import (
    Boolean,
    String,
    Integer,
    DateTime,
    func,
    ForeignKey,
    DECIMAL as PG_DECIMAL,
    Enum as PG_ENUM,
)
from datetime import datetime
from decimal import Decimal
from uuid import UUID, uuid4
from enum import Enum


class Base(DeclarativeBase):
    pass


class StatusEnum(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"
    FAILED = "FAILED"


class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid4
    )
    payload: Mapped[String] = mapped_column(String(255), nullable=False)
    status: Mapped[StatusEnum] = mapped_column(
        PG_ENUM(StatusEnum), default=StatusEnum.PENDING, nullable=False
    )
    result: Mapped[Optional[String]] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
