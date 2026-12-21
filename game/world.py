"""Игровое поле и правила"""

from core.components import Direction, Position
from core.config import GameConfig
from core.events import EventBus, FoodEaten, RoundEnded
from entities.food_factory import FoodFactory
from entities.snake import Snake


class World:
    """Один раунд: змейка, еда и правила столкновентй"""

    def __init__(self, config: GameConfig, factory: FoodFactory,
                 events: EventBus):
        self._config = config
        self._factory = factory
        self._events = events
        self._eaten = 0
        self.snake = Snake(
            Position(config.columns // 2, config.rows // 2),
            config.start_length,
            config.start_step_time,
        )
        self.food = factory.create_random(self._free_cells())

    @property
    def is_over(self) -> bool:
        """Закончился ли раунд,"""
        return not self.snake.active

    @property
    def level(self) -> int:
        """Уровень растёт после каждых foods_per_level съеденных штук."""
        return self._eaten // self._config.foods_per_level + 1

    def turn_snake(self, direction: Direction) -> None:
        """Передать змейке поворот"""
        self.snake.turn(direction)

    def update(self, dt: float) -> None:
        """Обновить объекты и проверить правила"""
        if self.is_over:
            return
        for game_object in (self.snake, self.food):
            game_object.update(dt)

        if self._snake_crashed():
            self._end_round()
        elif self.food.hits(self.snake.head):
            self._eat_food()
        elif not self.food.active:
            self._place_food()

    def _snake_crashed(self) -> bool:
        head = self.snake.head
        inside = (0 <= head.x < self._config.columns
                  and 0 <= head.y < self._config.rows)
        return not inside or self.snake.bites_itself()

    def _eat_food(self) -> None:
        spec = self.food.spec
        self._eaten += 1
        self.snake.grow(spec.growth)
        self.snake.set_step_time(self._step_time_for_level())
        self._events.publish(FoodEaten(spec.points))
        self._place_food()

    def _step_time_for_level(self) -> float:
        config = self._config
        faster = (self.level - 1) * config.step_time_change
        return max(config.min_step_time, config.start_step_time - faster)

    def _place_food(self) -> None:
        free_cells = self._free_cells()
        if free_cells:
            self.food = self._factory.create_random(free_cells)
        else:
            self._end_round()  # змейка заняла всё поле

    def _free_cells(self) -> list[Position]:
        return [
            Position(x, y)
            for x in range(self._config.columns)
            for y in range(self._config.rows)
            if not self.snake.hits(Position(x, y))
        ]

    def _end_round(self) -> None:
        self.snake.deactivate()
        self._events.publish(RoundEnded())
