from flask import jsonify

class BearerAuthHelper:

    @staticmethod
    def extract_token(authorization: str | None) -> str | None:
        if not authorization:
            return None

        scheme, _, token = authorization.partition(" ")

        if scheme.lower() != "bearer" or not token:
            return None

        return token

    @staticmethod
    def unauthorized_response():
        return jsonify({
            "error": "Unauthorized",
            "message": "Некорректные учётные данные"
        }), 401, {
            "WWW-Authenticate": 'Bearer realm="Game API"'
        }

    @staticmethod
    def invalid_token():
        return jsonify({
            "error": "Unauthorized",
            "message": "Токен не валиден"
        }), 401, {
            "WWW-Authenticate": 'Bearer realm="Game API"'
        }

    @staticmethod
    def valid_token(response):
        return jsonify({
            "type": response.type,
            "accessToken": response.accessToken,
            "refreshToken": response.refreshToken,
            "message": "Токен успешно обновлен"
        }), 200

    @staticmethod
    def get_refresh_token(request) -> str | None:
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get("refreshToken"), str) or data.get("refreshToken") == '':
            return None

        return data.get("refreshToken")
