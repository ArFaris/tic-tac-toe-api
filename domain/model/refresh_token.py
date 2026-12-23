from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class RefreshToken:
    jti: UUID
    user_id: UUID
    expires_at: datetime
    used_at: datetime | None = None
