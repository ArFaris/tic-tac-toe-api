from abc import ABC, abstractmethod
from domain.model.refresh_token import RefreshToken
from uuid import UUID

class RefreshTokenRepositoryInterface(ABC):
    @abstractmethod
    def add_token(self, token: RefreshToken) -> None:
        pass

    @abstractmethod
    def rotate_token(self, token_jti: UUID) -> bool:
        pass
