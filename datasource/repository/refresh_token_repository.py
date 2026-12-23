from domain.model.refresh_token import RefreshToken
from uuid import UUID
from datasource.database import SessionLocal
from datasource.mapper.refresh_token_mapper import DatasourceRefreshTokenMapper
from sqlalchemy import update, func
from datasource.model.refresh_token import RefreshToken as DatasourceRefreshToken
from datasource.repository.refresh_token_repository_interface import RefreshTokenRepositoryInterface
from sqlalchemy.orm import Session

class RefreshTokenRepository(RefreshTokenRepositoryInterface):
    def _add_token_safe(self, session: Session, token: RefreshToken) -> None:
        ds_token = DatasourceRefreshTokenMapper.to_datasource(token)
        session.add(ds_token)

    def add_token(self, token: RefreshToken) -> None:
        with SessionLocal() as session:
            self._add_token_safe(session, token)
            session.commit()

    def rotate_token(self, old_jti: UUID, new_token: RefreshToken) -> bool:
        with SessionLocal() as session:
            stmt = (
                update(DatasourceRefreshToken)
                .where(
                    DatasourceRefreshToken.jti == old_jti,
                    DatasourceRefreshToken.used_at.is_(None),
                    DatasourceRefreshToken.expires_at > func.now()
                )
                .values(used_at=func.now())
                .returning(DatasourceRefreshToken.jti)
            )

            jti = session.scalar(stmt)
            if jti is None:
                return False

            self._add_token_safe(session, new_token)
            session.commit()
            return True
