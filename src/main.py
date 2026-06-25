from di.container import Container
from web.module import create_app


def main():
    # Собираем зависимости
    container = Container()
    game_service = container.get_game_service()

    # Создаём Flask-приложение
    app = create_app(game_service)

    # Запускаем сервер
    app.run(host="localhost", port=5000, debug=True)


if __name__ == "__main__":
    main()