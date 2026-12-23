from flask import jsonify, Blueprint, g
from uuid import UUID
from web.mapper.user_mapper import UserMapper

def create_user_blueprint(user_service) -> Blueprint:
    bp = Blueprint("user", __name__)

    @bp.route('/auth/get_user/<user_id>', methods=['GET'])
    def get_user(user_id):
        try:
            uuid = UUID(user_id)
        except ValueError:
            return jsonify({
                "error": "Bad Request",
                "message": "Передан некорректный UUID"
            }), 400

        user = user_service.get_user(uuid)
        if user is None:
            return jsonify({
                "error": "Not Found",
                "message": "Пользователь не был найден"
            }), 404

        return jsonify({'user': UserMapper.to_web(user)}), 200

    @bp.route('/user/me', methods=['GET'])
    def get_me():
        uuid = g.user_id
        user = user_service.get_user(uuid)

        if user is None:
            return jsonify({
                "error": "Not Found",
                "message": "Пользователь не был найден"
            }), 404

        return jsonify({'user': UserMapper.to_web(user)}), 200

    return bp
