from uuid import UUID

class Player:
    def __init__(
        self,
        symbol: int,
        user_id: UUID | None = None,
        is_bot: bool = False
    ) -> None:
        self.user_id = user_id
        self.symbol = symbol
        self.is_bot = is_bot
