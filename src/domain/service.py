from copy import deepcopy
from domain.model import GameBoard
from domain.interface import GameService


class GameServiceImplement(GameService):        # наследник с переопределением 
    """Реализация сервиса с Минимаксом, валидацией и проверкой окончания"""

    PLAYER = 1       # Игрок
    COMPUTER = -1    # Компьютер
    EMPTY = 0        # Пустая клетка

    def __init__(self, repository):
        self._repository = repository

    # Методы работы с репозиторием
    def get_game(self, game_id):
        return self._repository.get(game_id)

    def save_game(self, game):
        self._repository.save(game)

    # Валидация поля
    def validate_board(self, game, new_board):
        old_grid = game.board.grid
        new_grid = new_board.grid

        changes = 0
        for i in range(3):
            for j in range(3):
                old_val = old_grid[i][j]
                new_val = new_grid[i][j]

                if old_val != new_val:
                    # Игрок может менять только пустые клетки на свою фигуру
                    if old_val != self.EMPTY or new_val != self.PLAYER:
                        raise ValueError(
                            f"Некорректный ход: клетка ({i},{j}) была {old_val}, стала {new_val}"
                        )
                    changes += 1

        if changes != 1:
            raise ValueError(
                f"Некорректный ход: требуется ровно один новый ход, найдено {changes}"
            )

    # Проверка окончания игры
    def is_game_over(self, board):
        # Возвращает победителя или None, если игра продолжается
        winner = self._get_winner(board)
        if winner is not None:
            return winner
        if self._is_draw(board):
            return 0  # Ничья
        return None   # Игра продолжается

    def _get_winner(self, board):
        # Возвращает PLAYER / COMPUTER / None
        g = board.grid
        lines = [
            # Строки
            [g[0][0], g[0][1], g[0][2]],
            [g[1][0], g[1][1], g[1][2]],
            [g[2][0], g[2][1], g[2][2]],
            # Столбцы
            [g[0][0], g[1][0], g[2][0]],
            [g[0][1], g[1][1], g[2][1]],
            [g[0][2], g[1][2], g[2][2]],
            # Диагонали
            [g[0][0], g[1][1], g[2][2]],
            [g[0][2], g[1][1], g[2][0]],
        ]
        for line in lines:
            if line[0] != self.EMPTY and line[0] == line[1] == line[2]:
                return line[0]
        return None

    def _is_draw(self, board):
        for row in board.grid:
            if self.EMPTY in row:
                return False
        return True


    # Минимакс — ход компьютера
    def get_next_move(self, game):
        # Возвращает новый объект Game с ходом компьютера
        from domain.model import Game, GameBoard

        board = game.board
        if self.is_game_over(board) is not None:
            raise ValueError("Игра уже окончена")

        best_score = float("-inf")  # любое число больше минус бесконечности
        best_move = None

        for move in self._get_empty_cells(board):
            new_grid = self._apply_move(board.grid, move[0], move[1], self.COMPUTER)
            score = self._minimax(new_grid, 0, False)
            if score > best_score:
                best_score = score
                best_move = move

        if best_move is None:
            raise ValueError("Нет доступных ходов")

        new_grid = self._apply_move(board.grid, best_move[0], best_move[1], self.COMPUTER)
        new_board = GameBoard(grid=new_grid)
        return Game(id=game.id, board=new_board)

    def _minimax(self, grid, depth, is_maximizing):
        """Рекурсивный Минимакс"""

        temp_board = GameBoard(grid=grid)
        winner = self._get_winner(temp_board)

        if winner == self.COMPUTER:
            return 10 - depth
        if winner == self.PLAYER:
            return depth - 10
        if self._is_draw(temp_board):
            return 0

        if is_maximizing:
            best = float("-inf")
            for cell in self._get_empty_cells(temp_board):
                new_grid = self._apply_move(grid, cell[0], cell[1], self.COMPUTER)
                score = self._minimax(new_grid, depth + 1, False)
                if score > best:
                    best = score
            return best
        else:
            best = float("inf")
            for cell in self._get_empty_cells(temp_board):
                new_grid = self._apply_move(grid, cell[0], cell[1], self.PLAYER)
                score = self._minimax(new_grid, depth + 1, True)
                if score < best:
                    best = score
            return best


    # Вспомогательные методы

    def _get_empty_cells(self, board):
        # cписок координат пустых клеток [(row, col), ...]
        cells = []
        for i in range(3):
            for j in range(3):
                if board.grid[i][j] == self.EMPTY:
                    cells.append((i, j))
        return cells

    def _apply_move(self, grid, row, col, player):
        # Возвращает новую сетку с ходом игрока
        new_grid = list(list(r) for r in grid)
        new_grid[row][col] = player
        return tuple(tuple(r) for r in new_grid)