from flask import jsonify, request, Blueprint, g
from uuid import UUID
from domain.model.game_state import GameState
from web.mapper.web_mapper import WebMapper
from domain.model.game_mode import GameMode

def _is_valid_matrix(field: object) -> bool:
    if not isinstance(field, list) or len(field) != 3:
        return False
    for row in field:
        if not isinstance(row, list) or len(row) != 3:
            return False
        if not all(isinstance(cell, int) and not isinstance(cell, bool) for cell in row):
            return False
    return True

def create_game_blueprint(game_service)-> Blueprint:
    bp = Blueprint("game", __name__)

    @bp.route('/game', methods=['POST'])
    def create_game():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or 'game_mode' not in data:
            return jsonify({
                "error": "Bad Request",
                "message": "Не передан режим игры"
            }), 400

        try:
            game_mode = GameMode(data.get("game_mode"))
        except ValueError:
            return jsonify({
                "error": "Bad Request",
                "message": "Передан некорректный режим игры (PVE & PVP)"
            }), 400

        user_id = g.user_id
        new_game = game_service.create_game(game_mode, user_id)
        web_game = WebMapper.to_web(new_game)
        return jsonify({'game': web_game}), 201

    @bp.route('/game/<game_id>', methods=['POST'])
    def set_game(game_id):
        try:
            uuid = UUID(game_id)
        except ValueError:
            return jsonify({
                "error": "Bad Request",
                "message": "Передан некорректный UUID"
            }), 400

        game = game_service.get_game(uuid)
        if game is None:
            return jsonify({
                "error": "Not Found",
                "message": "Игра не была найдена"
            }), 404

        if game.state != GameState.IN_PROGRESS:
            return jsonify({
                "error": "Bad Request",
                "message": "Игра не находится в процессе"
            }), 400

        if g.user_id not in (game.player1.user_id, game.player2.user_id):
            return jsonify({
                "error": "Forbidden",
                "message": "Доступ к игре запрещен"
            }), 403

        if g.user_id == game.player1.user_id and game.current_player != 1 or g.user_id == game.player2.user_id and game.current_player != -1:
            return jsonify({
                "error": "Bad Request",
                "message": "Ожидается ход оппонента"
            }), 400

        data = request.get_json(silent=True)
        if not isinstance(data, dict) or 'field' not in data:
            return jsonify({
                "error": "Bad Request",
                "message": "Не переданны данные состояния поля"
            }), 400

        new_field = data.get("field")
        if not _is_valid_matrix(new_field):
            return jsonify({
                "error": "Bad Request",
                "message": "Поле должно быть матрицей 3x3 из целых чисел"
            }), 400

        if not game_service.validate_board(game, new_field):
            return jsonify({
                "error": "Bad Request",
                "message": "Переданы невалидные данные состояния поля"
            }), 400

        game.field.matrix = new_field
        updated_game = game_service.make_move(game)
        updated_game = game_service.update_game(updated_game)

        if updated_game is None:
             return jsonify({
                "error": "Not Found",
                "message": "Ошибка обновления игры"
            }), 404

        return jsonify({'game': WebMapper.to_web(updated_game)})

    @bp.route('/game/available', methods=['GET'])
    def get_available_games():
        games = game_service.get_available_games()
        web_games = [WebMapper.to_web(game) for game in games]

        return jsonify({'games': web_games}), 200

    @bp.route('/game/current/<game_id>', methods=['GET'])
    def get_current_game(game_id):
        try:
            uuid = UUID(game_id)
        except ValueError:
            return jsonify({
                "error": "Bad Request",
                "message": "Передан некорректный UUID"
            }), 400

        game = game_service.get_game(uuid)
        if game is None:
            return jsonify({
                "error": "Not Found",
                "message": "Игра не была найдена"
            }), 404

        return jsonify({'game': WebMapper.to_web(game)}), 200

    @bp.route('/game/join/<game_id>', methods=['POST'])
    def join_game(game_id):
        try:
            uuid = UUID(game_id)
        except ValueError:
            return jsonify({
                "error": "Bad Request",
                "message": "Передан некорректный UUID"
            }), 400

        game = game_service.join_game(uuid, g.user_id)
        if game is None:
            return jsonify({
                "error": "Bad Request",
                "message": "Не получилось присоединиться к игре"
            }), 400
        return jsonify({'game': WebMapper.to_web(game)}), 200

    @bp.route('/game/history', methods=['GET'])
    def get_current_history():
        user_id = g.user_id
        try:
            games = game_service.get_finished_games_by_user(user_id)
        except ValueError as e:
            return jsonify({
                "error": "Not found",
                "message": str(e)
            }), 404

        web_games = [WebMapper.to_web(game) for game in games]

        return jsonify({
            "games": web_games
        }), 200

    @bp.route('/game/leaderboard/<int:n>', methods=['GET'])
    def get_leaderboard(n):
        players = game_service.get_top_players(n)

        if players is None:
            return jsonify({
                "error": "Bad Request",
                "message": 'Невалидные входные данные'
            }), 400

        return jsonify({
            "leaders": players
        }), 200

    return bp
