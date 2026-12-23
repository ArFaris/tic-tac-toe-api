from flask import jsonify, request, Blueprint
from domain.model.sign_up_request import SignUpRequest
from domain.model.jwt_request import JwtRequest
from collections.abc import Callable
from domain.model.jwt_response import JwtResponse
from web.security.bearer_auth_helper import BearerAuthHelper

def create_auth_blueprint(auth_service) -> Blueprint:
    bp = Blueprint("auth", __name__)

    @bp.route('/auth/register', methods=['POST'])
    def register():
        data = request.get_json(silent=True)
        if (
            not isinstance(data, dict)
            or not isinstance(data.get("login"), str)
            or not isinstance(data.get("password"), str)
        ):
            return jsonify({
                "error": "Bad Request",
                "message": "Не передан login или password"
            }), 400

        sign_up_request = SignUpRequest(
            login=data['login'],
            password=data['password']
        )

        status = auth_service.register(sign_up_request)
        if not status:
            return jsonify({
                "error": "Bad Request",
                "message": "Регистрация провалилась"
            }), 400

        return jsonify({
            "message": "Регистрация прошла успешно"
        }), 201

    @bp.route('/auth/authorize', methods=['POST'])
    def authorize():
        data = request.get_json(silent=True)

        if not isinstance(data, dict) or not isinstance(data.get('login'), str) or not isinstance(data.get('password'), str):
            return jsonify({
                "error": "Bad Request",
                "message": "Не передан логин/пароль"
            }), 400

        jwt_request = JwtRequest(login=data.get('login'), password=data.get('password'))

        try:
            jwt_response = auth_service.authorize(jwt_request)
        except ValueError:
            return BearerAuthHelper.unauthorized_response()

        return jsonify({
            "type": jwt_response.type,
            "accessToken": jwt_response.accessToken,
            "refreshToken": jwt_response.refreshToken
        }), 200

    def _update_token(update_method: Callable[[str], JwtResponse]):
        refresh_token = BearerAuthHelper.get_refresh_token(request)

        if refresh_token is None:
            return BearerAuthHelper.invalid_token()

        try:
            response = update_method(refresh_token)
        except ValueError:
            return BearerAuthHelper.invalid_token()

        return BearerAuthHelper.valid_token(response)

    @bp.route('/access_token/update', methods=['POST'])
    def update_access_token():
        return _update_token(auth_service.update_access_token)

    @bp.route('/refresh_token/update', methods=['POST'])
    def update_refresh_token():
        return _update_token(auth_service.update_refresh_token)

    return bp
