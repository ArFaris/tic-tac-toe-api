from abc import ABC, abstractmethod
from uuid import UUID
from domain.model.game import Game
from domain.model.player_statistics import PlayerStatistics

class GameRepositoryInterface(ABC):
    @abstractmethod
    def save_game(self, game: Game) -> None:
        pass

    @abstractmethod
    def get_game(self, game_id: UUID) -> Game | None:
        pass

    @abstractmethod
    def get_available_games(self) -> list[Game]:
        pass

    @abstractmethod
    def update_game(self, game: Game) -> Game | None:
        pass

    @abstractmethod
    def get_finished_games_by_user(self, user_id: UUID) -> list[Game]:
        pass

    @abstractmethod
    def get_top_players(self, n: int) -> list[PlayerStatistics]:
        pass
