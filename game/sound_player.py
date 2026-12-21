"""Звуки игры"""

from pathlib import Path

import pygame

from core.events import EventBus, FoodEaten, RoundEnded


class SoundPlayer:
    """наблюдатель который слушает события и включает звуки"""

    def __init__(self, events: EventBus, folder: Path):
        self._events = events
        self._enabled = False
        self._available = False
        try:
            pygame.mixer.init()
            self._eat = pygame.mixer.Sound(folder / "eat.wav")
            self._end = pygame.mixer.Sound(folder / "end.wav")
        except (pygame.error, OSError):
            return  # нет колонок или файлов - без звука
        self._available = True
        self.toggle()

    def toggle(self) -> None:
        """Включить звук подпиской на события/ выключить отпиской"""
        if not self._available:
            return
        self._enabled = not self._enabled
        if self._enabled:
            self._events.subscribe(FoodEaten, self._on_food_eaten)
            self._events.subscribe(RoundEnded, self._on_round_ended)
        else:
            self._events.unsubscribe(FoodEaten, self._on_food_eaten)
            self._events.unsubscribe(RoundEnded, self._on_round_ended)

    def _on_food_eaten(self, event: FoodEaten) -> None:
        self._eat.play()

    def _on_round_ended(self, event: RoundEnded) -> None:
        self._end.play()
