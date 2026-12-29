import uuid 
from app.db.base import Base
from sqlalchemy import String, Boolean, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy.orm import relationship

if TYPE_CHECKING:
    from app.models.workflow import Workflow

class User(Base):
    __tablename__="users"
    id:Mapped[uuid.UUID]=mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    firstname:Mapped[str]=mapped_column(
        String(100),
        nullable=False
    )
    email:Mapped[str]=mapped_column(
        String(255),
        nullable=False,
        unique=True,
        index=True
    )
    password_hash:Mapped[str]=mapped_column(
        String(255),
        nullable=False
    )
    is_active:Mapped[bool]=mapped_column(
        Boolean,
        default=True,
        nullable=False
    )
    is_verified:Mapped[bool]=mapped_column(
        Boolean,
        default=False,
        nullable=False
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    workflows: Mapped[list["Workflow"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise"
    )