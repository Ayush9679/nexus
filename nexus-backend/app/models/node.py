import uuid

from datetime import datetime
from typing import Any

from sqlalchemy import (
    String,
    Float,
    DateTime,
    ForeignKey,
    func
)
from sqlalchemy import UniqueConstraint

from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from typing import TYPE_CHECKING
from sqlalchemy.orm import relationship

if TYPE_CHECKING:
    from app.models.workflow import Workflow


class Node(Base):

    __tablename__ = "nodes"
    __table_args__ = (
        UniqueConstraint(
            "workflow_id",
            "id",
            name="uq_node_workflow_id"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    workflow_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey(
            "workflows.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    node_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    config: Mapped[dict[str, Any]] = mapped_column(
        JSONB,
        default=dict,
        nullable=False
    )

    position_x: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    position_y: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    workflow: Mapped["Workflow"] = relationship(
        back_populates="nodes",
        lazy="raise"
    )