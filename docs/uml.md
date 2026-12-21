# Диаграммы

## Основные классы

```mermaid
classDiagram
    class Game {
        +state
        +change_state(new_state)
        +start_round()
        +run(loop, clock, fps)
    }
    class GameState {
        <<abstract>>
        +handle(game, action)
        +update(game, dt)
        +render(game)
    }
    class World {
        +snake
        +food
        +is_over
        +update(dt)
    }
    class GameObject {
        <<abstract>>
        +active
        +cells
        +hits(position)
        +update(dt)*
    }
    class Snake {
        +turn(direction)
        +grow(amount)
        +update(dt)
    }
    class Food {
        +spec
        +freshness
        +update(dt)
    }
    class FoodFactory {
        +create(kind, position)
        +create_random(free_cells)
    }
    class Collider {
        +cells
        +hits(position)
    }
    class Timer {
        +interval
        +tick(dt)
    }

    Game o-- GameState : текущий экран
    Game o-- World : текущий раунд
    World *-- Snake
    World *-- Food
    World --> FoodFactory : просит еду
    FoodFactory ..> Food : создаёт
    GameObject <|-- Snake
    GameObject <|-- Food
    GameObject *-- Collider
    Snake *-- Timer
    Food *-- Timer
```

| Класс | За что отвечает |
|---|---|
| `Game` | хранит текущий экран и соединяет части |
| `GameState` | общий вид экрана |
| `World` | правила раунда |
| `GameObject` | общее у змейки и еды |
| `Snake`, `Food` | поведение змейки и еды |
| `FoodFactory` | создание еды |
| `Collider`, `Timer` | детали: столкновения и время |

## Экраны (State)

```mermaid
stateDiagram-v2
    [*] --> MenuState
    MenuState --> PlayingState : Enter
    PlayingState --> PauseState : P
    PauseState --> PlayingState : P
    PlayingState --> GameOverState : столкновение
    GameOverState --> PlayingState : Enter
    GameOverState --> MenuState : Esc
```

## События (Observer)

```mermaid
flowchart LR
    World -- FoodEaten, RoundEnded --> EventBus
    EventBus --> ScoreBoard
    EventBus --> SoundPlayer
```

## Игровой цикл (Game Loop)

```mermaid
flowchart TD
    A[Измерить время кадра] --> B[Прочитать клавиши]
    B --> C[Добавить время в накопитель]
    C --> D{Накопилось на шаг?}
    D -- Нет --> R[Нарисовать кадр]
    D -- Да --> E{Уже было 5 шагов?}
    E -- Нет --> F[update, вычесть шаг]
    F --> D
    E -- Да --> G[Выбросить лишнее время]
    G --> R
    R --> A
```
