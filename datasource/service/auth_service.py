from domain.service.auth_service_interface import AuthServiceInterface
from domain.model.sign_up_request import SignUpRequest
from domain.service.user_service_interface import UserServiceInterface
from werkzeug.security import (generate_password_hash, check_password_hash)
from domain.service.jwt_provider_interface import JwtProviderInterface
from domain.model.jwt_request import JwtRequest
from domain.model.jwt_response import JwtResponse
from datasource.repository.refresh_token_repository_interface import RefreshTokenRepositoryInterface

class AuthService(AuthServiceInterface):
    def __init__(self, user_service: UserServiceInterface, jwt_provider: JwtProviderInterface, token_repository: RefreshTokenRepositoryInterface):
        self.user_service = user_service
        self.jwt_provider = jwt_provider
        self._token_repository = token_repository

    def register(self, request: SignUpRequest) -> bool:
        if len(request.password) < 8:
            return False
        if not request.login or len(request.login) > 20:
            return False
        if self.user_service.get_user_by_login(request.login) is not None:
            return False

        password_hash = generate_password_hash(request.password)
        self.user_service.create_user(request.login, password_hash)

        return True

    def authorize(self, request: JwtRequest) -> JwtResponse:
        login, password = request.login, request.password

        user = self.user_service.get_user_by_login(login)
        if user is None:
            raise ValueError("Invalid login. User not found")

        is_valid = check_password_hash(user.password_hash, password)
        if not is_valid:
            raise ValueError("Invalid password")

        access_token = self.jwt_provider.generate_access_token(user)
        refresh_token = self.jwt_provider.generate_refresh_token(user)

        domain_refresh_token = self.jwt_provider.get_refresh_token_data(refresh_token)
        self._token_repository.add_token(domain_refresh_token)

        return JwtResponse(type='Bearer', accessToken=access_token, refreshToken=refresh_token)

    def _update_token(self, refresh_token: str, token_type: str) -> JwtResponse:
        if not self.jwt_provider.validate_refresh_token(refresh_token):
            raise ValueError("Invalid refresh token")

        user_id = self.jwt_provider.get_user_id_from_token(refresh_token)
        if user_id is None:
            raise ValueError("Invalid refresh token")

        user = self.user_service.get_user(user_id)
        if not user:
            raise ValueError("Invalid refresh token")

        new_access_token = None
        if token_type == "access":
            new_access_token = self.jwt_provider.generate_access_token(user)
        new_refresh_token = self.jwt_provider.generate_refresh_token(user)

        old_token = self.jwt_provider.get_refresh_token_data(refresh_token)
        old_jti = old_token.jti
        domain_refresh_token = self.jwt_provider.get_refresh_token_data(new_refresh_token)

        if not self._token_repository.rotate_token(old_jti, domain_refresh_token):
            raise ValueError("Invalid or already used refresh token")

        return JwtResponse("Bearer", accessToken=new_access_token, refreshToken=new_refresh_token)

    def update_access_token(self, refresh_token: str) -> JwtResponse:
        return self._update_token(refresh_token, "access")

    def update_refresh_token(self, refresh_token: str) -> JwtResponse:
        return self._update_token(refresh_token, "refresh")
