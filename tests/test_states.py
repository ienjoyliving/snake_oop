"""Тесты экранов и переходов между ними"""

import pytest

from core.components import Direction
from core.events import FoodEaten
from game.actions import Action
from game.states import GameOverState, MenuState, PauseState, PlayingState


def press(game, *actions):
    """Сделать вид что игрок нажал клавиши"""
    game._input.read_actions.return_value = list(actions)
    game.handle_input()


def test_game_starts_in_menu(game):
    assert isinstance(game.state, MenuState)


@pytest.mark.parametrize("actions, expected_state", [
    ([Action.CONFIRM], PlayingState),
    ([Action.CONFIRM, Action.PAUSE], PauseState),
    ([Action.CONFIRM, Action.PAUSE, Action.PAUSE], PlayingState),
])
def test_transitions(game, actions, expected_state):
    press(game, *actions)
    assert isinstance(game.state, expected_state)


def test_turn_reaches_snake(game):
    press(game, Action.CONFIRM, Action.UP)
    game.update(game.world.snake.step_time)
    assert game.world.snake.direction is Direction.UP


def test_pause_stops_world(game):
    press(game, Action.CONFIRM, Action.PAUSE)
    head = game.world.snake.head
    game.update(10)
    assert game.world.snake.head == head


def test_crash_opens_game_over_and_restart_works(game, events):
    press(game, Action.CONFIRM)
    events.publish(FoodEaten(10))
    for _ in range(20):
        game.update(1)
    assert isinstance(game.state, GameOverState)
    press(game, Action.CONFIRM)
    assert isinstance(game.state, PlayingState)
    assert game.score_board.score == 0


def test_game_over_to_menu(game):
    game.change_state(GameOverState())
    press(game, Action.PAUSE)
    assert isinstance(game.state, MenuState)


def test_sound_key_and_quit(game):
    press(game, Action.SOUND, Action.QUIT)
    game._sound.toggle.assert_called_once()
    assert not game.running
