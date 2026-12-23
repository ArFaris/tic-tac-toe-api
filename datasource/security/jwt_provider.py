from uuid import UUID
from domain.model.user import User
from domain.service.jwt_provider_interface import JwtProviderInterface
from flask_jwt_extended import create_access_token, create_refresh_token, decode_token
from jwt.exceptions import InvalidTokenError
from flask_jwt_extended.exceptions import JWTDecodeError
from domain.model.refresh_token import RefreshToken
from datetime import datetime, timezone

class JwtProvider(JwtProviderInterface):
    def generate_access_token(self, user: User) -> str:
        return create_access_token(identity=str(user.uuid))

    def generate_refresh_token(self, user: User) -> str:
        return create_refresh_token(identity=str(user.uuid))

    def _validate_token(self, token: str, token_type: str) -> bool:
        try:
            payload = decode_token(token)
            UUID(payload["sub"])
        except (InvalidTokenError, JWTDecodeError, ValueError):
            return False

        return payload["type"] == token_type

    def validate_access_token(self, token: str) -> bool:
        return self._validate_token(token, "access")

    def validate_refresh_token(self, token: str) -> bool:
        return self._validate_token(token, "refresh")

    def get_user_id_from_token(self, token: str) -> UUID | None:
        try:
            payload = decode_token(token)
            uuid = UUID(payload["sub"])
        except (InvalidTokenError, JWTDecodeError, ValueError):
            return None
        return uuid

    def get_refresh_token_data(self, token: str) -> RefreshToken:
        payload = decode_token(token)
        return RefreshToken(
            jti=UUID(payload["jti"]),
            user_id=UUID(payload["sub"]),
            expires_at=datetime.fromtimestamp(
                payload["exp"],
                tz=timezone.utc
            )
        )
