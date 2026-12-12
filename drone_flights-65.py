# === Stage 65: Отмена и повтор ===
# Project: DroneFlights
from dataclasses import dataclass, field
from collections import deque
from typing import Any, Callable, TypeVar
from copy import deepcopy

T = TypeVar("T")


@dataclass
class StackEntry:
    action: str
    undo: Callable[[], T]
    redo: Callable[[], T]


@dataclass
class FlightLog:
    entries: deque = field(default_factory=deque)

    def commit(self, action: str, undo: Callable[[], T], redo: Callable[[], T]) -> None:
        self.entries.append(StackEntry(action=action, undo=undo, redo=redo))

    def has_undo(self) -> bool:
        return len(self.entries) > 0

    def has_redo(self) -> bool:
        return self.entries and self.entries[-1].redo is not None

    def undo(self) -> bool:
        if not self.has_undo():
            return False
        entry = self.entries[-1]
        entry.undo()
        if len(self.entries) > 1:
            self.entries[-1] = entry
        self.entries.pop()
        return True

    def redo(self) -> bool:
        if not self.has_redo():
            return False
        entry = self.entries[-1]
        entry.redo()
        self.entries[-1] = entry
        return True

    def clear(self) -> None:
        self.entries.clear()
