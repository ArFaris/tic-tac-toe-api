class Field:
    def __init__(self, matrix: list[list[int]] | None = None) -> None:
        if matrix is None:
            self.matrix = [[0 for _ in range(3)] for _ in range(3)]
        else:
            self.matrix = [row[:] for row in matrix]
