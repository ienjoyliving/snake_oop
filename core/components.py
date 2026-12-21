"""Компоненты:"""

from dataclasses import dataclass
from enum import Enum


class Direction(Enum):
    """Направление:"""

    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

    def is_opposite(self, other: "Direction") -> bool:
        """Противоположны ли направления"""
        dx, dy = self.value
        return other.value == (-dx, -dy)


@dataclass(frozen=True)
class Position:
    """Клетка поля"""

    x: int
    y: int

    def next(self, direction: Direction) -> "Position":
        """Соседняя клетка в заданном направлении."""
        dx, dy = direction.value
        return Position(self.x + dx, self.y + dy)


@dataclass
class Collider:
    """Компонент столкновений:"""

    cells: list[Position]

    def hits(self, position: Position) -> bool:
        """Занята ли клетка этим объектом."""
        return position in self.cells


@dataclass
class Timer:
    """Компонент времени (срабатывает каждые interval секунд)"""

    interval: float
    elapsed: float = 0.0

    def tick(self, dt: float) -> bool:
        """Добавить время и вернуть True если таймер сработал."""
        self.elapsed += dt
        if self.elapsed >= self.interval:
            self.elapsed -= self.interval
            return True
        return False
