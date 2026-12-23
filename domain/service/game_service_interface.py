from abc import ABC, abstractmethod
from uuid import UUID
from domain.model.game import Game
from domain.model.game_mode import GameMode
from domain.model.player_statistics import PlayerStatistics

class GameServiceInterface(ABC):
    @abstractmethod
    def get_next_move(self, game: Game) -> Game:
        pass

    @abstractmethod
    def validate_board(self, old_game: Game, new_matrix: list[list[int]]) -> bool:
        pass

    @abstractmethod
    def is_game_over(self, game: Game) -> bool:
        pass

    @abstractmethod
    def create_game(self, game_mode: GameMode, user_id: UUID) -> Game:
        pass

    @abstractmethod
    def save_game(self, game: Game) -> None:
        pass

    @abstractmethod
    def update_game(self, game: Game) -> Game | None:
        pass

    @abstractmethod
    def get_game(self, game_id: UUID) -> Game | None:
        pass

    @abstractmethod
    def get_winner(self, game: Game) -> int | None:
        pass

    @abstractmethod
    def get_available_games(self) -> list[Game]:
        pass

    @abstractmethod
    def join_game(self, game_id: UUID, user_id: UUID) -> Game | None:
        pass

    @abstractmethod
    def make_move(self, game: Game) -> Game:
        pass

    @abstractmethod
    def get_finished_games_by_user(self, user_id: UUID) -> list[Game]:
        pass

    @abstractmethod
    def get_top_players(self, n: int) -> list[PlayerStatistics]:
        pass
