from dataclasses import dataclass
from uuid import UUID

@dataclass
class PlayerStatistics:
    user_id: UUID
    win_ratio: float
