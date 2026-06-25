from threading import Lock
from datasource.mapper import domain_to_data_game, data_to_domain_game

class GameStorage:
    """
    Потокобезопасное хранилище текущих игр.
    Хранит игры в словаре: ключ — UUID, значение — GameData
    """

    def __init__(self):
        self._games = {}
        self._lock = Lock()

    def save(self, game_data):
        # cохраняет игру, UUID уже есть — перезаписывает
        with self._lock:
            self._games[game_data.id] = game_data

    def get(self, game_id):
        # получает игру по UUID, если игра не найдена - None
        with self._lock:
            return self._games.get(game_id)

    def delete(self, game_id):
        # Удалить игру по UUID
        with self._lock:
            self._games.pop(game_id, None)

    def get_all(self):
        # вернуть список всех игр (снимок на момент вызова)
        with self._lock:
            return list(self._games.values())


class GameRepository:
    """Репозиторий для работы с хранилищем"""

    def __init__(self, storage):
        self._storage = storage

    def save(self, domain_game):
        # Сохранить доменную игру в хранилище
        data_game = domain_to_data_game(domain_game)
        self._storage.save(data_game)

    def get(self, game_id):
        # получить доменную игру из хранилища по UUID
        data_game = self._storage.get(game_id)
        if data_game is None:
            return None
        return data_to_domain_game(data_game)


