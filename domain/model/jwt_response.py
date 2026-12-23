from dataclasses import dataclass

@dataclass
class JwtResponse:
    type: str
    accessToken: str | None
    refreshToken: str | None
