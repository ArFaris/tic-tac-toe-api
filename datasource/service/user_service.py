from domain.service.user_service_interface import UserServiceInterface
from uuid import UUID
from domain.model.user import User
from datasource.repository.user_repository_interface import UserRepositoryInterface

class UserService(UserServiceInterface):
    def __init__(self, repository: UserRepositoryInterface) -> None:
        self._repository = repository

    def create_user(self, login: str, password_hash: str) -> User:
        new_user = User(uuid=None, login=login, password_hash=password_hash)
        self._repository.save_user(new_user)
        return new_user

    def get_user(self, user_id: UUID) -> User | None:
        return self._repository.get_user(user_id)

    def get_user_by_login(self, login: str) -> User | None:
        return self._repository.get_user_by_login(login)
