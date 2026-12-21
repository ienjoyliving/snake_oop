"""Тесты правил игры"""

from unittest.mock import Mock

import pytest

from core.components import Direction, Position
from core.config import GameConfig
from core.events import FoodEaten, RoundEnded
from game.world import World


def make_steps(world, count):
    """Провести змейку на count шагов"""
    for _ in range(count):
        world.update(world.snake.step_time)


def put_food_ahead(world, factory, kind="apple"):
    """Положить еду прямо перед головой"""
    position = world.snake.head.next(world.snake.direction)
    world.food = factory.create(kind, position)


def test_eating_publishes_event(world, factory, events):
    listener = Mock()
    events.subscribe(FoodEaten, listener)
    put_food_ahead(world, factory)
    make_steps(world, 1)
    listener.assert_called_once_with(FoodEaten(10))


def test_new_food_is_not_on_snake(world, factory):
    put_food_ahead(world, factory)
    make_steps(world, 1)
    assert not world.snake.hits(world.food.position)


def test_expired_food_is_replaced(world, factory):
    old_food = factory.create("golden", Position(0, 0))
    old_food.deactivate()
    world.food = old_food
    world.update(0.01)
    assert world.food is not old_food


@pytest.mark.parametrize("turns", [
    [Direction.RIGHT],
    [Direction.UP],
    [Direction.DOWN],
    [Direction.UP, Direction.LEFT],
])
def test_wall_ends_round(world, events, turns):
    listener = Mock()
    events.subscribe(RoundEnded, listener)
    for turn in turns:
        world.turn_snake(turn)
        make_steps(world, 1)
    make_steps(world, 20)
    assert world.is_over
    listener.assert_called_once()


def test_snake_bites_itself(world):
    world.snake.grow(3)
    make_steps(world, 3)
    for turn in (Direction.UP, Direction.LEFT, Direction.DOWN):
        world.turn_snake(turn)
        make_steps(world, 1)
    assert world.snake.bites_itself()
    assert world.is_over


def test_speed_grows_with_level(factory, events):
    world = World(GameConfig(foods_per_level=1), factory, events)
    before = world.snake.step_time
    put_food_ahead(world, factory)
    make_steps(world, 1)
    assert world.level == 2
    assert world.snake.step_time < before


def test_full_field_ends_round(factory, events):
    config = GameConfig(columns=3, rows=1, start_length=2)
    world = World(config, factory, events)
    put_food_ahead(world, factory)
    world.snake.grow(1)
    make_steps(world, 1)
    assert world.is_over
