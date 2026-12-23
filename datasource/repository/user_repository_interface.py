from abc import ABC, abstractmethod
from uuid import UUID
from domain.model.user import User

class UserRepositoryInterface(ABC):
    @abstractmethod
    def save_user(self, user: User) -> None:
        pass

    @abstractmethod
    def get_user(self, user_id: UUID) -> User | None:
        pass

    @abstractmethod
    def get_user_by_login(self, login: str) -> User | None:
        pass
