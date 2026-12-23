from dataclasses import dataclass

@dataclass
class WebPlayer:
    user_id: str | None
    symbol: int
    is_bot: bool
