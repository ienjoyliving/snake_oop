"""Змейка:"""

from core.components import Direction, Position, Timer
from entities.game_object import GameObject


class Snake(GameObject):
    """Змейка двигается, поворачивает, растёт"""

    def __init__(self, head: Position, length: int, step_time: float):
        cells = [Position(head.x - i, head.y) for i in range(length)]
        super().__init__(cells)
        self._timer = Timer(step_time)
        self._direction = Direction.RIGHT
        self._next_direction = Direction.RIGHT
        self._cells_to_grow = 0

    @property
    def head(self) -> Position:
        """Голова как первая клетка."""
        return self._collider.cells[0]

    @property
    def direction(self) -> Direction:
        """Куда змейка ползёт сейчас."""
        return self._direction

    @property
    def step_time(self) -> float:
        """Сколько секунд занимает один шаг."""
        return self._timer.interval

    def turn(self, direction: Direction) -> None:
        """Запомнить поворот. Нельзя развернуться на месте."""
        if not direction.is_opposite(self._direction):
            self._next_direction = direction

    def grow(self, amount: int) -> None:
        """Вырасти на amount клеток за следующие шаги"""
        self._cells_to_grow += amount

    def set_step_time(self, step_time: float) -> None:
        """Изменить скорость."""
        self._timer.interval = step_time

    def bites_itself(self) -> bool:
        """Врезается ли голова в тело."""
        return self.head in self.cells[1:]

    def update(self, dt: float) -> None:
        """Сделать шаг, если времяподошло"""
        if self._timer.tick(dt):
            self._move()

    def _move(self) -> None:
        """Добавить клетку спереди и убрать клетку сзади"""
        self._direction = self._next_direction
        cells = self._collider.cells
        cells.insert(0, self.head.next(self._direction))
        if self._cells_to_grow > 0:
            self._cells_to_grow -= 1  # хвост не убираем, змейка длиннее
        else:
            cells.pop()
