from flask import request, g
from web.security.bearer_auth_helper import BearerAuthHelper
from domain.service.jwt_provider_interface import JwtProviderInterface
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from uuid import UUID
from flask_jwt_extended.exceptions import JWTExtendedException
from jwt.exceptions import InvalidTokenError

class UserAuthenticator:
    PUBLIC_ENDPOINTS = {
        "auth.register",
        "auth.authorize",
        "auth.update_access_token",
        "auth.update_refresh_token"
    }

    def __init__(self, jwt_provider: JwtProviderInterface):
        self.jwt_provider = jwt_provider

    def authenticate(self):
        if request.endpoint in self.PUBLIC_ENDPOINTS:
            return None

        authorization = request.headers.get("Authorization")
        token = BearerAuthHelper.extract_token(authorization)

        if token is None:
            return BearerAuthHelper.unauthorized_response()

        if not self.jwt_provider.validate_access_token(token):
            return BearerAuthHelper.unauthorized_response()

        try:
            verify_jwt_in_request()
            uuid = UUID(get_jwt_identity())
        except (JWTExtendedException, InvalidTokenError):
            return BearerAuthHelper.unauthorized_response()

        g.user_id = uuid
        return None
