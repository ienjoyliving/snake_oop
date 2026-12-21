"""Отрисовка на экране."""

import pygame

from core.config import GameConfig

BACKGROUND = (24, 28, 34)
CELL_LIGHT = (36, 42, 50)
CELL_DARK = (32, 37, 45)
HEAD = (150, 226, 120)
BODY = (94, 178, 88)
EYE = (24, 28, 34)
TEXT = (236, 239, 241)
MUTED = (150, 160, 170)


class Renderer:
    """не меняет состояние игры"""

    def __init__(self, config: GameConfig):
        self._cell = config.cell_size
        self._panel = config.panel_height
        self._columns = config.columns
        self._rows = config.rows
        self._width = config.columns * config.cell_size
        self._height = config.rows * config.cell_size + config.panel_height
        self._screen = pygame.display.set_mode((self._width, self._height))
        self._fonts = {
            size: pygame.font.Font(None, size) for size in (28, 32, 72)
        }
        pygame.display.set_caption("Змейка")

    def draw_menu(self, score_board) -> None:
        """Главное меню."""
        self._screen.fill(BACKGROUND)
        self._draw_messages("Змейка", [
            f"Рекорд: {score_board.record}",
            "Enter — начать игру",
            "Стрелки или WASD — поворот",
            "P — пауза, M — звук",
        ])
        pygame.display.flip()

    def draw_game(self, world, score_board) -> None:
        """Поле во время игры"""
        self._draw_world(world, score_board)
        pygame.display.flip()

    def draw_pause(self, world, score_board) -> None:
        """Поле и надпись Пауза."""
        self._draw_world(world, score_board)
        self._dim()
        self._draw_messages("Пауза", ["P — продолжить"])
        pygame.display.flip()

    def draw_game_over(self, world, score_board) -> None:
        """Итог раунда:"""
        self._draw_world(world, score_board)
        self._dim()
        self._draw_messages("Игра окончена", [
            f"Очки: {score_board.score}",
            f"Рекорд: {score_board.record}",
            "Enter — сыграть ещё",
            "Esc — в меню",
        ])
        pygame.display.flip()

    def _draw_world(self, world, score_board) -> None:
        self._screen.fill(BACKGROUND)
        self._draw_panel(world, score_board)
        self._draw_field()
        self._draw_food(world.food)
        self._draw_snake(world.snake)

    def _draw_panel(self, world, score_board) -> None:
        middle = self._panel // 2
        texts = (f"Очки: {score_board.score}", f"Уровень: {world.level}",
                 f"Рекорд: {score_board.record}")
        for i, text in enumerate(texts):
            x = self._width * (2 * i + 1) // 6
            self._draw_text(text, 28, TEXT, (x, middle))

    def _draw_field(self) -> None:
        for x in range(self._columns):
            for y in range(self._rows):
                color = CELL_LIGHT if (x + y) % 2 else CELL_DARK
                pygame.draw.rect(self._screen, color, self._rect(x, y))

    def _draw_food(self, food) -> None:
        rect = self._rect(food.position.x, food.position.y)
        # еда с ограниченным временем жизни постепенно уменьшается
        radius = self._cell * (0.18 + 0.24 * food.freshness)
        pygame.draw.circle(
            self._screen, food.spec.color, rect.center, radius)

    def _draw_snake(self, snake) -> None:
        field = pygame.Rect(0, self._panel, self._width,
                            self._height - self._panel)
        for i, cell in enumerate(snake.cells):
            rect = self._rect(cell.x, cell.y)
            if field.contains(rect):  # голова могла выйти за стену
                color = BODY if i else HEAD
                pygame.draw.rect(self._screen, color, rect.inflate(-2, -2),
                                 border_radius=7)
                if i == 0:
                    self._draw_eyes(rect, snake.direction)

    def _draw_eyes(self, rect, direction) -> None:
        dx, dy = direction.value
        shift = self._cell // 5
        for side in (-1, 1):
            x = rect.centerx + shift * (dx + side * dy)
            y = rect.centery + shift * (dy + side * dx)
            pygame.draw.circle(self._screen, EYE, (x, y), 3)

    def _draw_messages(self, title: str, lines: list[str]) -> None:
        center = self._width // 2
        y = self._height // 3
        self._draw_text(title, 72, HEAD, (center, y))
        y += 80
        for i, line in enumerate(lines):
            color = MUTED if i else TEXT
            self._draw_text(line, 32, color, (center, y))
            y += 40

    def _draw_text(self, text, size, color, center) -> None:
        image = self._fonts[size].render(text, True, color)
        self._screen.blit(image, image.get_rect(center=center))

    def _dim(self) -> None:
        shade = pygame.Surface((self._width, self._height))
        shade.set_alpha(190)
        self._screen.blit(shade, (0, 0))

    def _rect(self, x: int, y: int) -> pygame.Rect:
        return pygame.Rect(x * self._cell, self._panel + y * self._cell,
                           self._cell, self._cell)
