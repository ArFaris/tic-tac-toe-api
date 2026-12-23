from uuid import UUID, uuid4
from domain.model.field import Field
from domain.model.game_state import GameState
from domain.model.game_mode import GameMode
from domain.model.player import Player
from datetime import datetime, timezone

class Game:
    def __init__(self,
                 player1: Player,
                 game_mode: GameMode,
                 field: Field | None = None,
                 game_id: UUID | None = None,
                 state: GameState = GameState.WAITING,
                 player2: Player | None = None,
                 winner: int | None = None,
                 current_player: int | None = None,
                 created_at: datetime | None = None) -> None:
        self.uuid = game_id if game_id is not None else uuid4()
        self.field = field if field is not None else Field()
        self.state = state
        self.player1 = player1
        self.player2 = player2
        self.current_player = current_player
        self.winner = winner
        self.game_mode = game_mode
        self.created_at = (
            created_at if created_at is not None
            else datetime.now(timezone.utc)
        )

    def finish_with_winner(self, winner: int) -> None:
        self.winner = winner
        self.state = GameState.WIN
        self.current_player = None

    def finish_with_draw(self) -> None:
        self.winner = 0
        self.state = GameState.DRAW
        self.current_player = None

    def switch_turn(self):
        self.current_player = -1 if self.current_player == 1 else 1

    def start(self):
        self.state = GameState.IN_PROGRESS
        self.current_player = 1

    def join_player(self, user_id: UUID):
        self.player2 = Player(
            symbol=-1,
            user_id=user_id
        )
