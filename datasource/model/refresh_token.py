from sqlalchemy.orm import Mapped, mapped_column
from uuid import UUID
from datasource.model.base import Base
from datetime import datetime
from sqlalchemy import ForeignKey, DateTime

class RefreshToken(Base):
    __tablename__ = "refresh_token"

    jti: Mapped[UUID] = mapped_column(
        primary_key=True
    )

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("user.id"),
        nullable=False
    )

    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    used_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        default=None
    )
