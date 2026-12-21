"""Паттерн Observer, события и шина событий"""

from dataclasses import dataclass


@dataclass(frozen=True)
class FoodEaten:
    """Змейка съела еду."""

    points: int


@dataclass(frozen=True)
class RoundEnded:
    """Раунд закончился"""


class EventBus:
    """Посредник объект сообщает о событии, другие слушают,"""

    def __init__(self):
        self._handlers = {}

    def subscribe(self, event_type, handler) -> None:
        """Подписать функцию handler на события типа event_type."""
        self._handlers.setdefault(event_type, []).append(handler)

    def unsubscribe(self, event_type, handler) -> None:
        """Отписать функцию. Если она не подписана, ничего не делать"""
        handlers = self._handlers.get(event_type, [])
        if handler in handlers:
            handlers.remove(handler)

    def publish(self, event) -> None:
        """Сообщить о событии всем, кто на него подписан"""
        for handler in list(self._handlers.get(type(event), [])):
            handler(event)
