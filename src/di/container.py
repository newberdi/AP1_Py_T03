from datasource.repository import GameStorage, GameRepository
from domain.service import GameServiceImplement


class Container:
    """Контейнер зависимостей. Хранит и связывает компоненты"""

    def __init__(self):
        self._storage = None
        self._repository = None
        self._game_service = None

    def get_storage(self):      
        # хранилище создаётся только при первом обращении и создаётся ровно один раз (singleton)

        if self._storage is None:
            self._storage = GameStorage()
        return self._storage

    def get_repository(self):
        # репозиторий зависит от хранилища
        if self._repository is None:
            self._repository = GameRepository(self.get_storage())
        return self._repository

    def get_game_service(self):
        # сервис зависит от репозитория
        if self._game_service is None:
            self._game_service = GameServiceImplement(self.get_repository())
        return self._game_service