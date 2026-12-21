"""Хранение рекорда"""

from pathlib import Path
from typing import Protocol


class RecordStorage(Protocol):
    """Договор: хранилище рекорда умеет читать и записыватьь."""

    def load(self) -> int:
        """Прочитать рекорд"""

    def save(self, record: int) -> None:
        """Записать рекорд"""


class FileRecordStorage:
    """Храним рекорд в текстовом файле"""

    def __init__(self, path: Path):
        self._path = path

    def load(self) -> int:
        """Прочитать рекорд (Нет файла или он испорчен - возвращает 0)"""
        try:
            return int(self._path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return 0

    def save(self, record: int) -> None:
        """Записать рекорд в файд"""
        self._path.write_text(str(record), encoding="utf-8")
