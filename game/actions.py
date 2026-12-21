"""Действия игрока"""

from enum import Enum, auto


class Action(Enum):
    """Что хочет сделать игрок (без привязки к клавишам)"""

    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()
    CONFIRM = auto()
    PAUSE = auto()
    SOUND = auto()
    QUIT = auto()
