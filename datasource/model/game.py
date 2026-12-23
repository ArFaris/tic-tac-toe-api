from datasource.model.base import Base
from uuid import UUID, uuid4
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datasource.model.board import Board
from domain.model.game_state import GameState
from domain.model.game_mode import GameMode
from sqlalchemy import ForeignKey, DateTime, func
from datetime import datetime

class Game(Base):
    __tablename__ = "game"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    board: Mapped["Board"] = relationship()

    state: Mapped[GameState] = mapped_column(
        nullable=False,
        default=GameState.WAITING
    )

    player_1_id: Mapped[UUID] = mapped_column(
        ForeignKey("user.id"),
        nullable=False
    )

    player_2_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("user.id")
    )

    current_player: Mapped[int | None] = mapped_column(
        default=None
    )

    winner: Mapped[int | None] = mapped_column(
        default=None
    )

    game_mode: Mapped[GameMode] = mapped_column(
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=func.now(),
        nullable=False
    )
