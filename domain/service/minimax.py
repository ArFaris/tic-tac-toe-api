class Minimax:
    def __init__(self):
        self.win_combinations = [
                    [(0, 0), (0, 1), (0, 2)],
                    [(1, 0), (1, 1), (1, 2)],
                    [(2, 0), (2, 1), (2, 2)],
                    [(0, 0), (1, 0), (2, 0)],
                    [(0, 1), (1, 1), (2, 1)],
                    [(0, 2), (1, 2), (2, 2)],
                    [(0, 0), (1, 1), (2, 2)],
                    [(0, 2), (1, 1), (2, 0)],
                ]
        self.player = 1
        self.ai = -1
        self.empty = 0

    def check_winner(self, board: list[list[int]]) -> int | None:
        for (r1, c1), (r2, c2), (r3, c3) in self.win_combinations:
            first = board[r1][c1]
            if first != self.empty and first == board[r2][c2] == board[r3][c3]:
                return first

        if all(cell != self.empty for row in board for cell in row):
            return self.empty

        return None

    def minimax(self, board: list[list[int]], depth: int, is_maximizing: bool) -> int:
        winner = self.check_winner(board)
        if winner == self.ai:
            return 10 - depth
        if winner == self.player:
            return depth - 10
        if winner == self.empty:
            return 0

        if is_maximizing:
            best_score = -1000
            for r in range(3):
                for c in range(3):
                    if board[r][c] == self.empty:
                        board[r][c] = self.ai
                        score = self.minimax(board, depth + 1, False)
                        board[r][c] = self.empty
                        best_score = max(best_score, score)
            return best_score
        else:
            best_score = 1000
            for r in range(3):
                for c in range(3):
                    if board[r][c] == self.empty:
                        board[r][c] = self.player
                        score = self.minimax(board, depth + 1, True)
                        board[r][c] = self.empty
                        best_score = min(best_score, score)
        return best_score

    def find_best_move(self, board: list[list[int]]) -> tuple[int, int] | None:
        best_score = -1000
        best_move = None

        for r in range(3):
            for c in range(3):
                if board[r][c] == self.empty:
                    board[r][c] = self.ai
                    score = self.minimax(board, 0, False)
                    board[r][c] = self.empty

                    if score == 10:
                        return (r, c)

                    if score > best_score:
                        best_score = score
                        best_move = (r, c)

        return best_move
