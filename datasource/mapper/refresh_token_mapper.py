from domain.model.refresh_token import RefreshToken as DomainRefreshToken
from datasource.model.refresh_token import  RefreshToken as DatasourceRefreshToken

class DatasourceRefreshTokenMapper:
    @staticmethod
    def to_datasource(domain_token: DomainRefreshToken) -> DatasourceRefreshToken:
        return DatasourceRefreshToken(
            jti=domain_token.jti,
            user_id=domain_token.user_id,
            expires_at=domain_token.expires_at,
            used_at=domain_token.used_at
        )

    @staticmethod
    def to_domain(ds_token: DatasourceRefreshToken) -> DomainRefreshToken:
        return DomainRefreshToken(
            jti=ds_token.jti,
            user_id=ds_token.user_id,
            expires_at=ds_token.expires_at,
            used_at=ds_token.used_at
        )
