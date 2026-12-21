"""Главный класс (соединяет готовые части)"""

from core.game_loop import GameLoop
from game.actions import Action
from game.score_board import ScoreBoard
from game.states import GameState, MenuState, PlayingState


class Game:
    """Хранит текущий экран и передаёт ему работу.

    Все части приходят через конструктор (те внедрение зависимостей),
    поэтому в тестах их легко заменить заглушками Mock
    """

    def __init__(self, make_world, score_board: ScoreBoard, renderer,
                 input_handler, sound):
        self._make_world = make_world
        self._input = input_handler
        self._sound = sound
        self._running = True
        self.score_board = score_board
        self.renderer = renderer
        self.world = None
        self.state: GameState = MenuState()

    @property
    def running(self) -> bool:
        """Работает ли программа."""
        return self._running

    def change_state(self, new_state: GameState) -> None:
        """Перейти на другой экран."""
        self.state = new_state

    def start_round(self) -> None:
        """Начать новый раунд."""
        self.score_board.reset()
        self.world = self._make_world()
        self.change_state(PlayingState())

    def handle_input(self) -> None:
        """Разобрать действия игрока."""
        for action in self._input.read_actions():
            if action is Action.QUIT:
                self._running = False
            elif action is Action.SOUND:
                self._sound.toggle()
            else:
                self.state.handle(self, action)

    def update(self, dt: float) -> None:
        """Обновить текущий экран."""
        self.state.update(self, dt)

    def render(self) -> None:
        """Нарисовать текущий экран."""
        self.state.render(self)

    def run(self, loop: GameLoop, clock, fps: int) -> None:
        """Крутить игровой цикл, пока окно не закрыли."""
        while self._running:
            frame_time = clock.tick(fps) / 1000  # миллисекунды в секунды
            self.handle_input()
            loop.tick(frame_time, self.update, self.render)
