"""Общие заготовки/fixtures/ для тестов"""

import random
from unittest.mock import Mock

import pytest

from core.components import Position
from core.config import GameConfig
from core.events import EventBus
from entities.food_factory import FOOD_SPECS, FoodFactory
from game.game import Game
from game.score_board import ScoreBoard
from game.world import World


@pytest.fixture
def config():
    """поле 10 на 10"""
    return GameConfig(columns=10, rows=10)


@pytest.fixture
def events():
    """Чистая шина событий"""
    return EventBus()


@pytest.fixture
def factory():
    """Фабрика с фиксированной случайностью."""
    return FoodFactory(FOOD_SPECS, random.Random(1))


@pytest.fixture
def world(config, factory, events):
    """Новый раунд.(Еда убрана в угол, чтобы не мешать тестам)"""
    new_world = World(config, factory, events)
    new_world.food = factory.create("apple", Position(0, 0))
    return new_world


@pytest.fixture
def storage():
    """Заглушка хранилища, рекорд 100, на диск ничего не пишется."""
    fake = Mock()
    fake.load.return_value = 100
    return fake


@pytest.fixture
def game(config, factory, events, storage):
    """Игра без окна, клавиатуры и звука вместо них заглушки."""
    return Game(
        make_world=lambda: World(config, factory, events),
        score_board=ScoreBoard(events, storage),
        renderer=Mock(),
        input_handler=Mock(),
        sound=Mock(),
    )
