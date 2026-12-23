from abc import ABC, abstractmethod
from uuid import UUID
from domain.model.sign_up_request import SignUpRequest
from domain.model.jwt_request import JwtRequest
from domain.model.jwt_response import JwtResponse

class AuthServiceInterface(ABC):
    @abstractmethod
    def register(self, request: SignUpRequest) -> bool:
        pass

    @abstractmethod
    def authorize(self, request: JwtRequest) -> JwtResponse:
        pass

    @abstractmethod
    def update_access_token(self, refresh_token: str) -> JwtResponse:
        pass

    @abstractmethod
    def update_refresh_token(self, refresh_token: str) -> JwtResponse:
        pass
