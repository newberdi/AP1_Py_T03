from flask import Flask
from web.route import create_game_blueprint
import os


def create_app(game_service):
    # указываем путь к папке web, чтобы Flask нашёл web/templates
    template_dir = os.path.join(os.path.dirname(__file__), "templates")
    app = Flask(__name__, template_folder=template_dir)

    bp = create_game_blueprint(game_service)
    app.register_blueprint(bp)

    return app