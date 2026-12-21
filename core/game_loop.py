"""Паттерн Game Loop (игровой цикл с фиксированным шагом,)"""


class GameLoop:
    """Следит только за временем и ничего не знает о правилах игры"""

    def __init__(self, fixed_dt: float = 1 / 60, max_steps: int = 5):
        self._fixed_dt = fixed_dt
        self._max_steps = max_steps
        self._accumulator = 0.0

    def tick(self, frame_time: float, update, render) -> None:
        """обновить мир, потом нарисовать мир по одному кадру.

        Прошедшее время копится в _accumulator и тратится
        одинаковыми порциями по _fixed_dt.
        """
        self._accumulator += frame_time
        steps = 0
        while self._accumulator >= self._fixed_dt:
            if steps == self._max_steps:
                # Компьютер не успевает, лишнее время выбрасываем,
                # иначе игра зависнет/спираль смерти.
                self._accumulator = 0.0
                break
            update(self._fixed_dt)
            self._accumulator -= self._fixed_dt
            steps += 1
        render()
