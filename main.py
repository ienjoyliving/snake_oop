"""создаём все части игры и соединяем их"""

import random
from pathlib import Path

import pygame

from core.config import GameConfig
from core.events import EventBus
from core.game_loop import GameLoop
from entities.food_factory import FOOD_SPECS, FoodFactory
from game.game import Game
from game.input_handler import InputHandler
from game.record_storage import FileRecordStorage
from game.renderer import Renderer
from game.score_board import ScoreBoard
from game.sound_player import SoundPlayer
from game.world import World

FOLDER = Path(__file__).parent


def build_game(config: GameConfig) -> Game:
    """Собираем игру по частям"""
    events = EventBus()
    factory = FoodFactory(FOOD_SPECS, random.Random())
    storage = FileRecordStorage(FOLDER / "record.txt")
    return Game(
        make_world=lambda: World(config, factory, events),
        score_board=ScoreBoard(events, storage),
        renderer=Renderer(config),
        input_handler=InputHandler(),
        sound=SoundPlayer(events, FOLDER / "assets"),
    )


def main() -> None:
    """Запускаем игру"""
    pygame.init()
    config = GameConfig()
    game = build_game(config)
    game.run(GameLoop(), pygame.time.Clock(), config.fps)
    pygame.quit()


if __name__ == "__main__":
    main()
