from domain.model.user import User as DomainUser
from web.model.user import User as WebUser

class UserMapper:
    @staticmethod
    def to_web(d_user: DomainUser) -> WebUser:
        return WebUser(
            id=str(d_user.uuid),
            login=d_user.login
        )
