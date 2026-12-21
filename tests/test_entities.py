"""Тесты змейки, еды и фабрики"""

import pytest

from core.components import Direction, Position
from entities.game_object import GameObject
from entities.snake import Snake

STEP = 0.1


@pytest.fixture
def snake():
    return Snake(Position(5, 5), length=3, step_time=STEP)


def test_game_object_is_abstract():
    with pytest.raises(TypeError):
        GameObject([Position(0, 0)])


def test_snake_moves_right(snake):
    snake.update(STEP)
    assert snake.cells == (Position(6, 5), Position(5, 5), Position(4, 5))


def test_snake_waits_for_its_step(snake):
    snake.update(STEP / 2)
    assert snake.head == Position(5, 5)


def test_snake_cannot_turn_back(snake):
    snake.turn(Direction.LEFT)
    snake.update(STEP)
    assert snake.head == Position(6, 5)


def test_two_quick_turns_do_not_turn_snake_back(snake):
    snake.turn(Direction.UP)
    snake.turn(Direction.LEFT)
    snake.update(STEP)
    assert snake.head == Position(5, 4)


def test_snake_grows(snake):
    snake.grow(1)
    snake.update(STEP)
    snake.update(STEP)
    assert len(snake.cells) == 4


def test_factory_creates_food(factory):
    food = factory.create("golden", Position(2, 3))
    assert food.spec.points == 50
    assert food.position == Position(2, 3)


def test_factory_unknown_kind(factory):
    with pytest.raises(ValueError):
        factory.create("stone", Position(0, 0))


def test_golden_apple_disappears(factory):
    food = factory.create("golden", Position(0, 0))
    food.update(food.spec.lifetime)
    assert not food.active


def test_apple_does_not_disappear(factory):
    food = factory.create("apple", Position(0, 0))
    food.update(1000)
    assert food.active
