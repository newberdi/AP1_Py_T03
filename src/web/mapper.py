from domain.model import GameBoard, Game
from web.model import GameBoardWeb, GameWeb


def domain_to_web_board(domain_board):
    """GameBoard -> GameBoardWeb"""
    return GameBoardWeb(grid=domain_board.grid)


def web_to_domain_board(web_board):
    """GameBoardWeb -> GameBoard"""
    return GameBoard(grid=web_board.grid)


def domain_to_web_game(domain_game):
    """Game -> GameWeb"""
    return GameWeb(
        id=domain_game.id,
        board=domain_to_web_board(domain_game.board)
    )


def web_to_domain_game(web_game):
    """GameWeb -> Game"""
    return Game(
        id=web_game.id,
        board=web_to_domain_board(web_game.board)
    )