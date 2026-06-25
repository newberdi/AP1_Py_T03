from uuid import UUID


class GameBoardWeb:
    """Модель игрового поля в JSON-представлении"""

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

    def to_dict(self):
        """сериализация в словарь -> JSON-ответ"""
        return {"grid": self._grid}

    @classmethod        # метод, который вызывается не у конкретного объекта, а у самого класса
    def from_dict(cls, data):
        """десериализация"""
        grid = data.get("grid")
        if grid is None:
            raise ValueError("Поле 'grid' обязательно")
        # Преобразуем в кортеж кортежей
        grid = tuple(tuple(row) for row in grid)
        return cls(grid=grid)

    def __repr__(self):
        return "GameBoardWeb(grid={})".format(self._grid)


class GameWeb:
    """Модель текущей игры для веб-слоя"""

    def __init__(self, id, board):
        self._id = id
        self._board = board

    @property
    def id(self):
        return self._id

    @property
    def board(self):
        return self._board

    def to_dict(self):
        """сериализация в словарь -> JSON"""
        return {
            "id": str(self._id),
            "board": self._board.to_dict()
        }

    @classmethod
    def from_dict(cls, data):
        """десериализация"""
        id_str = data.get("id")
        if id_str is None:
            raise ValueError("Поле 'id' обязательно")
        board_data = data.get("board")
        if board_data is None:
            raise ValueError("Поле 'board' обязательно")
        return cls(
            id=UUID(id_str),
            board=GameBoardWeb.from_dict(board_data)
        )

    def __repr__(self):
        return "GameWeb(id={}, board={})".format(self._id, self._board)