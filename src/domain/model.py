from uuid import UUID

class GameBoard:
    # матрица 3x3

    def __init__(self, grid):
        # Принимаем кортеж кортежей — гарантия неизменяемости

        if len(grid) != 3:
            raise ValueError("Игровое поле должно быть матрицей 3x3")
        for row in grid:
            if len(row) != 3:
                raise ValueError("Игровое поле должно быть матрицей 3x3")
        self._grid = grid

    @property
    def grid(self):
        # доступ только на чтение, возвращаем кортеж, его нельзя изменить

        return self._grid

    def __eq__(self, other):
        # два поля равны, если их сетки полностью совпадают

        if not isinstance(other, GameBoard):
            return False
        return self._grid == other._grid    # поэлементно

    def __hash__(self):
        # Хэш нужен для использования в качестве ключа словаря

        return hash(self._grid)

    def __repr__(self):
        return "GameBoard(grid={})".format(self._grid)


class Game:
    # Текущая игра с уникальным идентификатором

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
        # две игры равны, только если совпадают их UUID
        if not isinstance(other, Game):
            return False
        return self._id == other._id

    def __hash__(self):         # cache[board] = результат
        return hash(self._id)   # встроенная функция, превращает кортеж в число-хэш

    def __repr__(self):         # строковое представление для отладки
        return "Game(id={}, board={})".format(self._id, self._board)