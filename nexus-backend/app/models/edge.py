import uuid

from datetime import datetime

from sqlalchemy import (
    String,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    UniqueConstraint,
    CheckConstraint,
    func
)

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from typing import TYPE_CHECKING
from sqlalchemy.orm import relationship

if TYPE_CHECKING:
    from app.models.workflow import Workflow


class Edge(Base):

    __tablename__ = "edges"

    __table_args__ = (
        ForeignKeyConstraint(
            ["workflow_id", "source_node_id"],
            ["nodes.workflow_id", "nodes.id"],
            ondelete="CASCADE",
            name="fk_edge_source_node"
        ),

        ForeignKeyConstraint(
            ["workflow_id", "target_node_id"],
            ["nodes.workflow_id", "nodes.id"],
            ondelete="CASCADE",
            name="fk_edge_target_node"
        ),

        UniqueConstraint(
            "workflow_id",
            "source_node_id",
            "target_node_id",
            name="uq_edge_connection"
        ),

        CheckConstraint(
            "source_node_id != target_node_id",
            name="ck_edge_no_self_loop"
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

    source_node_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        nullable=False,
        index=True
    )

    target_node_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        nullable=False,
        index=True
    )

    condition: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    workflow: Mapped["Workflow"] = relationship(
        back_populates="edges",
        lazy="raise"
    )
