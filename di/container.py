from datasource.service.game_service import GameService
from datasource.service.auth_service import AuthService
from datasource.service.user_service import UserService
from datasource.repository.game_repository import GameRepository
from web.security.user_authenticator import UserAuthenticator
from datasource.repository.user_repository import UserRepository
from datasource.repository.refresh_token_repository import RefreshTokenRepository
from datasource.security.jwt_provider import JwtProvider

class Container:
    def __init__(self):
        self.repository = GameRepository()
        self.user_repository = UserRepository()
        self.refresh_token_repository = RefreshTokenRepository()
        self.jwt_provider = JwtProvider()
        self.user_service = UserService(self.user_repository)
        self.game_service = GameService(self.repository, self.user_service)
        self.auth_service = AuthService(self.user_service, self.jwt_provider, self.refresh_token_repository)
        self.user_authenticator = UserAuthenticator(self.jwt_provider)
