from di.container import Container
from flask import Flask, jsonify, make_response
from web.route.game_route import create_game_blueprint
from web.route.auth_route import create_auth_blueprint
from web.route.user_route import create_user_blueprint
from datasource.database import init_db
from flask_jwt_extended import JWTManager
from web.module.jwt_config import JwtConfig

def create_app(container: Container):
    app = Flask(__name__)
    init_db()
    app.config.from_object(JwtConfig)
    jwt = JWTManager(app)
    app.register_blueprint(create_game_blueprint(container.game_service))
    app.register_blueprint(create_auth_blueprint(container.auth_service))
    app.register_blueprint(create_user_blueprint(container.user_service))
    app.before_request(container.user_authenticator.authenticate)
    app.json.ensure_ascii = False

    @app.errorhandler(404)
    def not_found(error):
        return make_response(jsonify({"error": "Not found"}), 404)

    @jwt.invalid_token_loader
    def invalid_token(reason):
        return jsonify({"error": reason}), 401

    return app
