"""Общий родитель всех игровых объектов"""

from abc import ABC, abstractmethod

from core.components import Collider, Position


class GameObject(ABC):

    def __init__(self, cells: list[Position]):
        self._collider = Collider(cells)
        self._active = True

    @property
    def active(self) -> bool:
        """Участвует ли объект в игре"""
        return self._active

    @property
    def cells(self) -> tuple[Position, ...]:
        """Занятые клетки (для чтения)"""
        return tuple(self._collider.cells)

    def deactivate(self) -> None:
        """Убрать объект из игры."""
        self._active = False

    def hits(self, position: Position) -> bool:
        """Столкновение - занимает ли объект эту клетку."""
        return self._collider.hits(position)

    @abstractmethod
    def update(self, dt: float) -> None:
        """Паттерн Update Method: прожить delta time секунд"""
