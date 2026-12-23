from datasource.model.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import VARCHAR
from uuid import UUID

class User(Base):
    __tablename__ = "user"

    id: Mapped[UUID] = mapped_column(primary_key=True)

    login: Mapped[str] = mapped_column(
        VARCHAR(20),
        nullable=False,
        unique=True
    )

    password_hash: Mapped[str] = mapped_column(
        VARCHAR(255),
        nullable=False
    )
