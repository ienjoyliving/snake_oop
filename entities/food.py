"""Еда"""

from dataclasses import dataclass

from core.components import Position, Timer
from entities.game_object import GameObject


@dataclass(frozen=True)
class FoodSpec:
    """Описание вида еды"""

    name: str
    points: int
    growth: int
    color: tuple[int, int, int]
    chance: int                     # чем больше, тем чаще появляется
    lifetime: float | None = None   # секунды; None — не исчезает


class Food(GameObject):
    """Еда на поле. Некоторые виды со временем исчезают."""

    def __init__(self, spec: FoodSpec, position: Position):
        super().__init__([position])
        self.spec = spec
        self._timer = Timer(spec.lifetime) if spec.lifetime else None

    @property
    def position(self) -> Position:
        """Клетка, в которой лежит еда."""
        return self._collider.cells[0]

    @property
    def freshness(self) -> float:
        """Доля оставшегося времени: 1 - свежая, 0 - исчезает"""
        if self._timer is None:
            return 1.0
        return 1 - self._timer.elapsed / self._timer.interval

    def update(self, dt: float) -> None:
        """Исчезает, если время вышло."""
        if self._timer is not None and self._timer.tick(dt):
            self.deactivate()
