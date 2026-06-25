from domain.model import GameBoard, Game
from datasource.model import GameBoardData, GameData


def domain_to_data_board(domain_board):
    """GameBoard -> GameBoardData"""
    return GameBoardData(grid=domain_board.grid)


def data_to_domain_board(data_board):
    """GameBoardData -> GameBoard"""
    return GameBoard(grid=data_board.grid)


def domain_to_data_game(domain_game):
    """Game -> GameData"""
    return GameData(
        id=domain_game.id,
        board=domain_to_data_board(domain_game.board)
    )


def data_to_domain_game(data_game):
    """GameData -> Game"""
    return Game(
        id=data_game.id,
        board=data_to_domain_board(data_game.board)
    )