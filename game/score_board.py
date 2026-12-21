"""рекорд и счет"""

from core.events import EventBus, FoodEaten, RoundEnded
from game.record_storage import RecordStorage


class ScoreBoard:
    """наблюдатель который слушает события и считает очки"""

    def __init__(self, events: EventBus, storage: RecordStorage):
        self._storage = storage
        self._score = 0
        self._record = storage.load()
        events.subscribe(FoodEaten, self._on_food_eaten)
        events.subscribe(RoundEnded, self._on_round_ended)

    @property
    def score(self) -> int:
        """Очки в текущем раунде"""
        return self._score

    @property
    def record(self) -> int:
        """лучший результат:"""
        return self._record

    def reset(self) -> None:
        """Обнулить счёт перед новым раундом"""
        self._score = 0

    def _on_food_eaten(self, event: FoodEaten) -> None:
        self._score += event.points

    def _on_round_ended(self, event: RoundEnded) -> None:
        if self._score > self._record:
            self._record = self._score
            self._storage.save(self._record)
