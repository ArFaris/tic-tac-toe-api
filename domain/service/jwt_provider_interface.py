from abc import ABC, abstractmethod
from uuid import UUID
from domain.model.user import User
from domain.model.refresh_token import RefreshToken

class JwtProviderInterface(ABC):
    @abstractmethod
    def generate_access_token(user: User) -> str:
        pass

    @abstractmethod
    def generate_refresh_token(user: User) -> str:
        pass

    @abstractmethod
    def validate_access_token(token: str) -> bool:
        pass

    @abstractmethod
    def validate_refresh_token(token: str) -> bool:
        pass

    @abstractmethod
    def get_user_id_from_token(token: str) -> UUID | None:
        pass

    @abstractmethod
    def get_refresh_token_data(self, token: str) -> RefreshToken:
        pass
