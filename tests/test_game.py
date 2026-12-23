import os
import secrets
import unittest

from domain.service.minimax import Minimax


class StrategyTests(unittest.TestCase):
    def test_win_without_mutating_input(self):
        board = [[-1, -1, 0], [1, 1, 0], [1, 0, 0]]
        original = [row[:] for row in board]
        self.assertEqual(Minimax().find_best_move(board), (0, 2))
        self.assertEqual(board, original)

    def test_block(self):
        board = [[1, 1, 0], [0, -1, 0], [0, 0, 0]]
        self.assertEqual(Minimax().find_best_move(board), (0, 2))

    def test_draw(self):
        board = [[1, -1, 1], [1, -1, -1], [-1, 1, 1]]
        self.assertEqual(Minimax().check_winner(board), 0)


@unittest.skipUnless(os.getenv("DB_NAME", "").endswith("_test"), "Requires separate *_test database")
class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from main import create_app, Container

        app = create_app(Container())
        app.testing = True
        cls.client = app.test_client()

    def test_auth_required(self):
        self.assertEqual(self.client.get("/user/me").status_code, 401)

    def test_invalid_registration(self):
        response = self.client.post("/auth/register", json={"login": "short"})
        self.assertEqual(response.status_code, 400)

    def test_game_roundtrip(self):
        credentials = {"login": secrets.token_hex(7), "password": secrets.token_hex(16)}
        register = self.client.post("/auth/register", json=credentials)
        self.assertEqual(register.status_code, 201)
        login = self.client.post("/auth/authorize", json=credentials)
        self.assertEqual(login.status_code, 200)
        headers = {"Authorization": "Bearer " + login.json["accessToken"]}
        response = self.client.post("/game", json={"game_mode": "PVE"}, headers=headers)
        self.assertEqual(response.status_code, 201)
        game_id = response.json["game"]["game_id"]
        move_url = "/game/" + game_id
        invalid = self.client.post(move_url, headers=headers, json={"field": [[1]]})
        self.assertEqual(invalid.status_code, 400)
        field = [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
        move = self.client.post(move_url, headers=headers, json={"field": field})
        self.assertEqual(move.status_code, 200)
        state = self.client.get("/game/current/" + game_id, headers=headers)
        self.assertEqual(state.status_code, 200)
        board = state.json["game"]["board"]["matrix"]
        self.assertEqual(board, move.json["game"]["board"]["matrix"])
        self.assertEqual(board[0][0], 1)
        self.assertEqual(sum(row.count(-1) for row in board), 1)
