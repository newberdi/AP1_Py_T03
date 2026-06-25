from flask import Blueprint, request, jsonify, render_template
from web.model import GameWeb
from web.mapper import domain_to_web_game, web_to_domain_game
from uuid import uuid4
from domain.model import Game, GameBoard


def create_game_blueprint(game_service):
    # способ организовать маршруты в отдельный модуль
    bp = Blueprint("game", __name__, template_folder="templates")

    @bp.route("/", methods=["GET"])
    def index():
        return render_template("game.html")

    @bp.route("/game", methods=["POST"])
    def create_game():
        empty_grid = ((0, 0, 0), (0, 0, 0), (0, 0, 0))
        board = GameBoard(grid=empty_grid)
        game = Game(id=uuid4(), board=board)

        game_service.save_game(game)

        response = domain_to_web_game(game)
        return jsonify(response.to_dict()), 201

    @bp.route("/game/<uuid:game_id>", methods=["POST"])
    def make_move(game_id):
        if not request.is_json:
            return jsonify({"error": "Тело запроса должно быть в формате JSON"}), 400
            
        data = request.get_json()
        if data is None:
            return jsonify({"error": "Тело запроса должно быть в формате JSON"}), 400

        try:
            web_game = GameWeb.from_dict(data)
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

        if web_game.id != game_id:
            return jsonify({"error": "UUID в URL и в теле запроса не совпадают"}), 400

        domain_game = web_to_domain_game(web_game)

        saved_game = game_service.get_game(web_game.id)
        if saved_game is None:
            return jsonify({"error": "Игра с таким UUID не найдена"}), 404

        try:
            game_service.validate_board(saved_game, domain_game.board)
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

        game_service.save_game(domain_game)

        if game_service.is_game_over(domain_game.board) is not None:
            updated_game = domain_game
        else:
            try:
                updated_game = game_service.get_next_move(domain_game)
            except ValueError as e:
                return jsonify({"error": str(e)}), 400
            game_service.save_game(updated_game)

        response_game = domain_to_web_game(updated_game)
        result = response_game.to_dict()

        winner = game_service.is_game_over(updated_game.board)
        if winner is not None:
            if winner == 1:
                result["winner"] = "player"
            elif winner == -1:
                result["winner"] = "computer"
            else:
                result["winner"] = "draw"

        return jsonify(result), 200

    return bp