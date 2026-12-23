from datasource.model.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from uuid import UUID
from sqlalchemy import JSON, ForeignKey

class Board(Base):
    __tablename__ = "board"

    game_id: Mapped[UUID] = mapped_column(
        ForeignKey("game.id"),
        primary_key=True
    )

    matrix: Mapped[list[list[int]]] = mapped_column(
        JSON,
        nullable=False
    )
