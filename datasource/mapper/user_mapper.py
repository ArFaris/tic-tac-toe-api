from domain.model.user import User as DomainUser
from datasource.model.user import User as DatasourceUser

class DatasourceUserMapper:
    @staticmethod
    def to_datasource(domain_user: DomainUser) -> DatasourceUser:
        return DatasourceUser(
            id=domain_user.uuid,
            login=domain_user.login,
            password_hash=domain_user.password_hash
        )

    @staticmethod
    def to_domain(ds_user: DatasourceUser) -> DomainUser:
        return DomainUser(
            uuid=ds_user.id,
            login=ds_user.login,
            password_hash=ds_user.password_hash
        )
