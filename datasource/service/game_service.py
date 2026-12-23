from domain.service.game_service_interface import GameServiceInterface
from domain.service.minimax import Minimax
from domain.model.game import Game
from datasource.repository.game_repository_interface import GameRepositoryInterface
from domain.service.user_service_interface import UserServiceInterface
from domain.model.game_state import GameState
from domain.model.player import Player
from domain.model.game_mode import GameMode
from uuid import UUID
from domain.model.player_statistics import PlayerStatistics

class GameService(GameServiceInterface):
    def __init__(self, repository: GameRepositoryInterface, user_service: UserServiceInterface) -> None:
        self._repository = repository
        self._user_service = user_service
        self._minimax = Minimax()

    def get_next_move(self, game: Game) -> Game:
        matrix = [row[:] for row in game.field.matrix]
        move = self._minimax.find_best_move(matrix)

        if move is not None:
            r, c = move
            matrix[r][c] = -1

        game.field.matrix = matrix

        return game

    def validate_board(self, old_game: Game, new_matrix: list[list[int]]) -> bool:
        old_matrix = old_game.field.matrix
        player = old_game.current_player

        if len(new_matrix) != 3 or any(len(row) != 3 for row in new_matrix) or player not in (1, -1):
            return False

        done = False
        for r in range(3):
            for c in range(3):
                if old_matrix[r][c] != new_matrix[r][c]:
                    if done or old_matrix[r][c] != 0 or new_matrix[r][c] != player:
                        return False
                    done = True
        return done

    def is_game_over(self, game: Game) -> bool:
        return game.state == GameState.DRAW or game.state == GameState.WIN

    def create_game(self, game_mode: GameMode, user_id: UUID) -> Game:
        player1 = Player(
            symbol=1,
            user_id=user_id
        )
        if game_mode == GameMode.PVE:
            player2 = Player(
                symbol=-1,
                user_id=None,
                is_bot=True
            )
            new_game = Game(
                player1=player1,
                player2=player2,
                game_mode=game_mode
            )
            new_game.start()
        else:
            new_game = Game(
                player1=player1,
                game_mode=game_mode
            )
        self.save_game(new_game)
        return new_game

    def save_game(self, game) -> None:
        self._repository.save_game(game)

    def update_game(self, game) -> Game | None:
        return self._repository.update_game(game)

    def get_game(self, game_id) -> Game | None:
        return self._repository.get_game(game_id)

    def get_winner(self, game) -> int | None:
        return self._minimax.check_winner(game.field.matrix)

    def get_available_games(self):
        return self._repository.get_available_games()

    def join_game(self, game_id, user_id) -> Game | None:
        game = self._repository.get_game(game_id)
        user = self._user_service.get_user(user_id)

        if user is None or game is None or game.state != GameState.WAITING or game.game_mode != GameMode.PVP or game.player2 is not None or game.player1.user_id == user_id:
            return None

        game.join_player(user.uuid)
        game.start()
        return self._repository.update_game(game)

    def update_game_state(self, game: Game):
        winner = self.get_winner(game)

        if winner is None:
            game.switch_turn()
        else:
            if winner == 0:
                game.finish_with_draw()
            else:
                game.finish_with_winner(winner)

    def make_move(self, game: Game) -> Game:
        self.update_game_state(game)
        if game.game_mode == GameMode.PVE:
            if not self.is_game_over(game):
                game = self.get_next_move(game)
                self.update_game_state(game)
        return game

    def get_finished_games_by_user(self, user_id: UUID) -> list[Game]:
        user = self._user_service.get_user(user_id)
        if user is None:
            raise ValueError('Пользователь не существует')
        return self._repository.get_finished_games_by_user(user_id)

    def get_top_players(self, n: int) -> list[PlayerStatistics]:
        if not isinstance(n, int) or n <= 100:
            return None
        return self._repository.get_top_players(n)
