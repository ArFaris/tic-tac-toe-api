from uuid import UUID
from domain.model.game import Game as DomainGame
from datasource.mapper.game_mapper import DatasourceGameMapper
from datasource.repository.game_repository_interface import GameRepositoryInterface
from datasource.database import SessionLocal
from datasource.model.game import Game
from sqlalchemy import select, func, or_, and_, cast, Numeric
from domain.model.game_state import GameState
from collections.abc import Sequence
from domain.model.player_statistics import PlayerStatistics
from datasource.model.user import User

class GameRepository(GameRepositoryInterface):
    def _to_domain_games(self, ds_games: Sequence[Game]) -> list[DomainGame]:
        domain_games = []
        for game in ds_games:
            domain_games.append(DatasourceGameMapper.to_domain(game))
        return domain_games

    def save_game(self, game: DomainGame) -> None:
        with SessionLocal() as session:
            ds_game = DatasourceGameMapper.to_datasource(game)

            session.add(ds_game)
            session.commit()

    def get_game(self, game_id: UUID) -> DomainGame | None:
        with SessionLocal() as session:
            ds_game = session.get(Game, game_id)

            if ds_game is None:
                return None

            return DatasourceGameMapper.to_domain(ds_game)

    def get_available_games(self) -> list[DomainGame]:
        with SessionLocal() as session:
            stmt = select(Game).where(
                Game.state == GameState.WAITING
            )
            ds_games = session.scalars(stmt).all()
            return self._to_domain_games(ds_games)

    def update_game(self, game: DomainGame) -> DomainGame | None:
        with SessionLocal() as session:
            ds_game = session.get(Game, game.uuid)

            if ds_game is None:
                return None

            DatasourceGameMapper.update_datasource(game, ds_game)

            session.commit()

            return DatasourceGameMapper.to_domain(ds_game)

    def get_finished_games_by_user(self, user_id: UUID) -> list[DomainGame]:
        with SessionLocal() as session:
            stmt = select(Game).where(
                or_(
                    Game.player_1_id == user_id,
                    Game.player_2_id == user_id
                ),
                Game.state.in_([GameState.DRAW, GameState.WIN])
            )
            ds_games = session.scalars(stmt).all()
            return self._to_domain_games(ds_games)

    def get_top_players(self, n: int) -> list[PlayerStatistics]:
        with SessionLocal() as session:
            wins = func.count(Game.id).filter(
                or_(
                    and_(Game.player_1_id == User.id, Game.winner == 1),
                    and_(Game.player_2_id == User.id, Game.winner == -1)
                )
            )

            losses = func.count(Game.id).filter(
                or_(
                    Game.state == GameState.DRAW,
                    and_(Game.player_1_id == User.id, Game.winner == -1),
                    and_(Game.player_2_id == User.id, Game.winner == 1)
                )
            )

            ratio = (
                cast(wins, Numeric) / func.nullif(losses, 0)
            ).label("win_ratio")

            stmt = (
                select(User.id, User.login, ratio)
                .select_from(User)
                .join(
                    Game,
                    or_(
                        User.id == Game.player_1_id,
                        User.id == Game.player_2_id
                    )
                )
                .where(Game.state.in_([GameState.WIN, GameState.DRAW]))
                .group_by(User.id)
                .order_by(ratio.desc().nulls_first(), wins.desc())
                .limit(n)
            )

            rows = session.execute(stmt).all()

            return [
                PlayerStatistics(
                    user_id=row.id,
                    user_login=row.login,
                    win_ratio=float(row.win_ratio)
                    if row.win_ratio is not None else None
                )
                for row in rows
            ]
