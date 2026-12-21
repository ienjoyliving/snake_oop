"""Ввод. превращаем нажатые клавиши в понятные игре действия"""

import pygame

from game.actions import Action

KEYS = {
    pygame.K_UP: Action.UP,
    pygame.K_w: Action.UP,
    pygame.K_DOWN: Action.DOWN,
    pygame.K_s: Action.DOWN,
    pygame.K_LEFT: Action.LEFT,
    pygame.K_a: Action.LEFT,
    pygame.K_RIGHT: Action.RIGHT,
    pygame.K_d: Action.RIGHT,
    pygame.K_RETURN: Action.CONFIRM,
    pygame.K_SPACE: Action.CONFIRM,
    pygame.K_p: Action.PAUSE,
    pygame.K_ESCAPE: Action.PAUSE,
    pygame.K_m: Action.SOUND,
}


class InputHandler:
    """Единственный класс который знает про клавиатуру"""

    def read_actions(self) -> list[Action]:
        """Вернуть действия игрока с прошлого кадра."""
        actions = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                actions.append(Action.QUIT)
            elif event.type == pygame.KEYDOWN and event.key in KEYS:
                actions.append(KEYS[event.key])
        return actions
