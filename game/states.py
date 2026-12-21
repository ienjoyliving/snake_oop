"""Паттерн State, каждый экран игры отдельный класс"""

from abc import ABC, abstractmethod

from core.components import Direction
from game.actions import Action

TURNS = {
    Action.UP: Direction.UP,
    Action.DOWN: Direction.DOWN,
    Action.LEFT: Direction.LEFT,
    Action.RIGHT: Direction.RIGHT,
}


class GameState(ABC):
    """общий вид любого экрана."""

    @abstractmethod
    def handle(self, game, action: Action) -> None:
        """Отреагировать на действие игрока"""

    def update(self, game, dt: float) -> None:
        """Обновить экран. (По умолчанию на экране ничего не движется.)"""

    @abstractmethod
    def render(self, game) -> None:
        """Нарисовать экран"""


class MenuState(GameState):
    """Главное меню"""

    def handle(self, game, action: Action) -> None:
        if action is Action.CONFIRM:
            game.start_round()

    def render(self, game) -> None:
        game.renderer.draw_menu(game.score_board)


class PlayingState(GameState):
    """Идёт игра:"""

    def handle(self, game, action: Action) -> None:
        if action in TURNS:
            game.world.turn_snake(TURNS[action])
        elif action is Action.PAUSE:
            game.change_state(PauseState())

    def update(self, game, dt: float) -> None:
        game.world.update(dt)
        if game.world.is_over:
            game.change_state(GameOverState())

    def render(self, game) -> None:
        game.renderer.draw_game(game.world, game.score_board)


class PauseState(GameState):
    """Пауза. мир не обновляется потому что update пустой."""

    def handle(self, game, action: Action) -> None:
        if action in (Action.PAUSE, Action.CONFIRM):
            game.change_state(PlayingState())

    def render(self, game) -> None:
        game.renderer.draw_pause(game.world, game.score_board)


class GameOverState(GameState):
    """Раунд закончен"""

    def handle(self, game, action: Action) -> None:
        if action is Action.CONFIRM:
            game.start_round()
        elif action is Action.PAUSE:
            game.change_state(MenuState())

    def render(self, game) -> None:
        game.renderer.draw_game_over(game.world, game.score_board)
