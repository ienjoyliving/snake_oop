"""Паттерн Factory: создание еды"""

import random

from core.components import Position
from entities.food import Food, FoodSpec

# Можно добавить новый вид еды по одной записи.
FOOD_SPECS = {
    "apple": FoodSpec(
        "Яблоко", points=10, growth=1, color=(226, 78, 66), chance=70),
    "berry": FoodSpec(
        "Черника", points=20, growth=0, color=(112, 132, 240), chance=15,
        lifetime=7.0),
    "golden": FoodSpec(
        "Золотое яблоко", points=50, growth=2, color=(246, 196, 62),
        chance=15, lifetime=5.0),
}


class FoodFactory:
    """Создаёт еду по названию вида"""

    def __init__(self, specs: dict[str, FoodSpec], rng: random.Random):
        self._specs = specs
        self._rng = rng

    def create(self, kind: str, position: Position) -> Food:
        """Создать еду заданного вида."""
        if kind not in self._specs:
            raise ValueError(f"Неизвестный вид еды: {kind}")
        return Food(self._specs[kind], position)

    def create_random(self, free_cells: list[Position]) -> Food:
        """Создать случайную еду в случайной свободной клетке"""
        kinds = list(self._specs)
        chances = [self._specs[kind].chance for kind in kinds]
        kind = self._rng.choices(kinds, weights=chances)[0]
        return self.create(kind, self._rng.choice(free_cells))
