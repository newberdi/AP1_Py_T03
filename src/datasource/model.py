from uuid import UUID


class GameBoardData:
    """копия GameBoard для слоя данных"""

    def __init__(self, grid):
        if len(grid) != 3:
            raise ValueError("Игровое поле должно быть матрицей 3x3")
        for row in grid:
            if len(row) != 3:
                raise ValueError("Игровое поле должно быть матрицей 3x3")
        self._grid = grid

    @property
    def grid(self):
        return self._grid

    def __eq__(self, other):
        if not isinstance(other, GameBoardData):
            return False
        return self._grid == other._grid

    def __hash__(self):
        return hash(self._grid)

    def __repr__(self):
        return "GameBoardData(grid={})".format(self._grid)


class GameData:
    """Копия класса game для слоя данных"""

    def __init__(self, id, board):
        if not isinstance(id, UUID):
            raise TypeError("id должен быть UUID")
        self._id = id
        self._board = board

    @property
    def id(self):
        return self._id

    @property
    def board(self):
        return self._board

    def __eq__(self, other):
        if not isinstance(other, GameData):
            return False
        return self._id == other._id

    def __hash__(self):
        return hash(self._id)

    def __repr__(self):
        return "GameData(id={}, board={})".format(self._id, self._board)