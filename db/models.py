from typing import Dict, List, Optional

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

from uuid import UUID, uuid4


class Base(DeclarativeBase):
    pass
