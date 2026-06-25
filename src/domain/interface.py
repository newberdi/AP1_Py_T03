class GameService:                                                      # абстрактный класс
# интерфейс (что должен уметь сервис)

    def get_next_move(self, game):
        raise NotImplementedError("Метод должен быть переопределён")    # нельзя вызывать напрямую,
                                                                        # создай наследника и переопредели метод
    def validate_board(self, game, new_board):
        raise NotImplementedError("Метод должен быть переопределён")

    def is_game_over(self, board):
        raise NotImplementedError("Метод должен быть переопределён")

    def get_game(self, game_id):
        raise NotImplementedError("Метод должен быть переопределён")

    def save_game(self, game):
        raise NotImplementedError("Метод должен быть переопределён")