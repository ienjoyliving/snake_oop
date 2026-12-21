"""Тесты игрового цикла"""

import pytest

from core.game_loop import GameLoop


@pytest.mark.parametrize("frame_time, expected_updates", [
    (0.05, 0),
    (0.1, 1),
    (0.35, 3),
    (100, 5),  # защита от «спирали смерти»
])
def test_number_of_updates(frame_time, expected_updates):
    updates = []
    GameLoop(fixed_dt=0.1, max_steps=5).tick(
        frame_time, updates.append, lambda: None)
    assert updates == [0.1] * expected_updates


def test_short_frames_add_up():
    updates = []
    loop = GameLoop(fixed_dt=0.1)
    loop.tick(0.06, updates.append, lambda: None)
    loop.tick(0.06, updates.append, lambda: None)
    assert len(updates) == 1


def test_render_once_per_frame():
    renders = []
    GameLoop(fixed_dt=0.1).tick(
        0.35, lambda dt: None, lambda: renders.append(1))
    assert len(renders) == 1
