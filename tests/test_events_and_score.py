"""Тесты событий, счёта и рекорда"""

from unittest.mock import Mock

from core.events import FoodEaten, RoundEnded
from game.record_storage import FileRecordStorage
from game.score_board import ScoreBoard


def test_all_subscribers_get_event(events):
    first, second = Mock(), Mock()
    events.subscribe(FoodEaten, first)
    events.subscribe(FoodEaten, second)
    events.publish(FoodEaten(10))
    first.assert_called_once_with(FoodEaten(10))
    second.assert_called_once_with(FoodEaten(10))


def test_unsubscribe(events):
    listener = Mock()
    events.subscribe(FoodEaten, listener)
    events.unsubscribe(FoodEaten, listener)
    events.unsubscribe(FoodEaten, listener)  # повторно — без ошибки
    events.publish(FoodEaten(10))
    listener.assert_not_called()


def test_score_is_summed(events, storage):
    board = ScoreBoard(events, storage)
    events.publish(FoodEaten(10))
    events.publish(FoodEaten(50))
    assert board.score == 60


def test_new_record_is_saved(events, storage):
    board = ScoreBoard(events, storage)
    events.publish(FoodEaten(150))
    events.publish(RoundEnded())
    assert board.record == 150
    storage.save.assert_called_once_with(150)


def test_small_score_is_not_saved(events, storage):
    ScoreBoard(events, storage)
    events.publish(FoodEaten(50))
    events.publish(RoundEnded())
    storage.save.assert_not_called()


def test_file_storage(tmp_path):
    storage = FileRecordStorage(tmp_path / "record.txt")
    assert storage.load() == 0
    storage.save(70)
    assert storage.load() == 70


def test_broken_record_file(tmp_path):
    path = tmp_path / "record.txt"
    path.write_text("не число", encoding="utf-8")
    assert FileRecordStorage(path).load() == 0
