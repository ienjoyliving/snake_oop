"""Тесты компонентов"""

import pytest

from core.components import Collider, Direction, Position, Timer


@pytest.mark.parametrize("direction, expected", [
    (Direction.UP, Position(5, 4)),
    (Direction.DOWN, Position(5, 6)),
    (Direction.LEFT, Position(4, 5)),
    (Direction.RIGHT, Position(6, 5)),
])
def test_next_position(direction, expected):
    assert Position(5, 5).next(direction) == expected


def test_opposite_directions():
    assert Direction.LEFT.is_opposite(Direction.RIGHT)
    assert not Direction.LEFT.is_opposite(Direction.UP)


def test_collider_hits_only_its_cells():
    collider = Collider([Position(1, 1)])
    assert collider.hits(Position(1, 1))
    assert not collider.hits(Position(2, 2))


def test_timer_fires_after_interval():
    timer = Timer(1.0)
    assert not timer.tick(0.5)
    assert timer.tick(0.5)
    assert not timer.tick(0.5)
