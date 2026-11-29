
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class PriorityHistory(Base):
    __tablename__ = "priority_history"

    __table_args__ = (
        CheckConstraint(
            "old_priority IN ('Low', 'Medium', 'High', 'Critical')",
            name="chk_old_priority"
        ),
        CheckConstraint(
            "new_priority IN ('Low', 'Medium', 'High', 'Critical')",
            name="chk_new_priority"
        ),
        Index("idx_priority_history_request_changed", "request_id", "changed_at"),
    )

    history_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    request_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("service_requests.request_id"),
        nullable=False
    )

    old_priority: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    new_priority: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    changed_by: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    change_note: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    changed_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp()
    )
