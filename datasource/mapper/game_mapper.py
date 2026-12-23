from domain.model.field import Field as DomainField
from domain.model.game import Game as DomainGame
from datasource.model.board import Board as DatasourceBoard
from datasource.model.game import Game as DatasourceGame
from domain.model.player import Player
from domain.model.game_mode import GameMode

class DatasourceGameMapper:
    @staticmethod
    def to_datasource(domain_game: DomainGame) -> DatasourceGame:
        return DatasourceGame(
            id=domain_game.uuid,
            board=DatasourceBoard(
                matrix=[row[:] for row in domain_game.field.matrix]
            ),
            state=domain_game.state,
            player_1_id=domain_game.player1.user_id,
            player_2_id=(
                domain_game.player2.user_id
                if domain_game.player2 is not None
                else None
            ),
            current_player=domain_game.current_player,
            winner=domain_game.winner,
            game_mode=domain_game.game_mode,
            created_at=domain_game.created_at
        )

    @staticmethod
    def to_domain(ds_game: DatasourceGame) -> DomainGame:
        if ds_game.player_2_id is None:
            if ds_game.game_mode == GameMode.PVE:
                player2 = Player(
                    user_id=None,
                    symbol=-1,
                    is_bot=True
                )
            else:
                player2 = None
        else:
            player2 = Player(
                user_id=ds_game.player_2_id,
                symbol=-1,
                is_bot=False
            )
        return DomainGame(
            field=DomainField(
                matrix=[row[:] for row in ds_game.board.matrix]
            ),
            game_id=ds_game.id,
            state=ds_game.state,
            player1=Player(
                user_id=ds_game.player_1_id,
                symbol=1,
                is_bot=False
            ),
            player2=player2,
            winner=ds_game.winner,
            current_player=ds_game.current_player,
            game_mode=ds_game.game_mode,
            created_at=ds_game.created_at
        )

    @staticmethod
    def update_datasource(
        domain_game: DomainGame,
        ds_game: DatasourceGame
    ) -> None:
        ds_game.state = domain_game.state
        ds_game.player_1_id = domain_game.player1.user_id
        ds_game.player_2_id = (
            domain_game.player2.user_id
            if domain_game.player2 is not None
            else None
        )
        ds_game.current_player = domain_game.current_player
        ds_game.winner = domain_game.winner
        ds_game.game_mode = domain_game.game_mode
        ds_game.board.matrix = [
            row[:] for row in domain_game.field.matrix
        ]
