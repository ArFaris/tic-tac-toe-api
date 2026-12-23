from domain.model.game import Game as DomainGame
from domain.model.player import Player as DomainPlayer
from web.model.game import WebGame
from web.model.board import WebBoard
from web.model.player import WebPlayer

class WebMapper:
    @staticmethod
    def to_web(d_game: DomainGame) -> WebGame:
        if d_game.winner == 1:
            winner = str(d_game.player1.user_id)
        elif d_game.winner == -1:
            winner = 'Компьютер' if d_game.player2.is_bot else str(d_game.player2.user_id)
        else:
            winner = None

        if d_game.current_player == 1:
            current_player = str(d_game.player1.user_id)
        elif d_game.current_player == -1:
            current_player = 'Компьютер' if d_game.player2.is_bot else str(d_game.player2.user_id)
        else:
            current_player = None

        return WebGame(
            board=WebBoard(
                matrix=[row[:] for row in d_game.field.matrix]
            ),
            game_id=str(d_game.uuid),
            state=d_game.state.value,
            player1=WebMapper.player_to_web(d_game.player1),
            player2=(
                WebMapper.player_to_web(d_game.player2)
                if d_game.player2 is not None
                else None
            ),
            current_player=current_player,
            winner=winner,
            game_mode=d_game.game_mode.value,
            created_at=d_game.created_at.isoformat()
        )

    @staticmethod
    def player_to_web(player: DomainPlayer) -> WebPlayer:
        return WebPlayer(
            user_id=(
                str(player.user_id)
                if player.user_id is not None
                else None
            ),
            symbol=player.symbol,
            is_bot=player.is_bot
        )
