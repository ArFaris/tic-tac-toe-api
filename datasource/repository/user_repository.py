from uuid import UUID
from domain.model.user import User as DomainUser
from datasource.mapper.user_mapper import DatasourceUserMapper
from datasource.repository.user_repository_interface import UserRepositoryInterface
from datasource.database import SessionLocal
from datasource.model.user import User
from sqlalchemy import select

class UserRepository(UserRepositoryInterface):
    def save_user(self, user: DomainUser) -> None:
        with SessionLocal() as session:
            ds_user = DatasourceUserMapper.to_datasource(user)

            session.add(ds_user)
            session.commit()

    def get_user(self, user_id: UUID) -> DomainUser | None:
        with SessionLocal() as session:
            ds_user = session.get(User, user_id)

            if ds_user is None:
                return None

            return DatasourceUserMapper.to_domain(ds_user)

    def get_user_by_login(self, login: str) -> DomainUser | None:
        with SessionLocal() as session:
            stmt = select(User).where(
                User.login == login
            )

            ds_user = session.scalars(stmt).one_or_none()

            if ds_user is None:
                return None

            return DatasourceUserMapper.to_domain(ds_user)
