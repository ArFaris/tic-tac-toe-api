from enum import Enum

class GameState(Enum):
    WAITING = "waiting"
    IN_PROGRESS = "in_progress"
    DRAW = "draw"
    WIN = "win"
