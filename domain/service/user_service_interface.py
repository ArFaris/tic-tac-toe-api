from abc import ABC, abstractmethod
from domain.model.user import User
from uuid import UUID

class UserServiceInterface(ABC):
    @abstractmethod
    def create_user(self, login: str, password_hash: str) -> User:
        pass

    @abstractmethod
    def get_user(self, user_id: UUID) -> User | None:
        pass

    @abstractmethod
    def get_user_by_login(self, login: str) -> User | None:
        pass
