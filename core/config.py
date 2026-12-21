"""Все настройки игры"""

from dataclasses import dataclass


@dataclass(frozen=True)
class GameConfig:

    columns: int = 20
    rows: int = 20
    cell_size: int = 28
    panel_height: int = 56
    fps: int = 60

    start_length: int = 3
    start_step_time: float = 0.16  # секунд на один шаг змейки
    min_step_time: float = 0.07    # быстрее этого не разгоняемся
    step_time_change: float = 0.01
    foods_per_level: int = 5
