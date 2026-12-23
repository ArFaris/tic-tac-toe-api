from dataclasses import dataclass
from web.model.board import WebBoard
from web.model.player import WebPlayer

@dataclass
class WebGame:
    board: WebBoard
    game_id: str
    state: str
    player1: WebPlayer
    player2: WebPlayer | None
    current_player: str | None
    winner: str | None
    game_mode: str
    created_at: str
