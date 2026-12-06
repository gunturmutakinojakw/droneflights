# === Stage 55: Буфер журнала ===
# Project: DroneFlights
"""In-memory ring buffer for the most recent flight-log messages."""

import time
from collections import deque
from dataclasses import dataclass
from typing import Callable, Deque, List, Optional

MAX_MESSAGES = 64


@dataclass
class LogMessage:
    level: str
    payload: str
    timestamp: float


class FlightLogBuffer:
    def __init__(self, capacity: int = MAX_MESSAGES):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._messages: Deque[LogMessage] = deque()
        self._callbacks: List[Callable[[LogMessage], None]] = []

    def record(self, level: str, payload: str) -> LogMessage:
        message = LogMessage(level=level, payload=payload, timestamp=time.time())
        self._messages.append(message)
        if len(self._messages) > self.capacity:
            self._messages.popleft()
        for callback in self._callbacks:
            callback(message)
        return message

    def add_listener(self, callback: Callable[[LogMessage], None]) -> None:
        self._callbacks.append(callback)

    def get(self, offset: int = 0) -> LogMessage:
        if offset < 0 or offset >= len(self._messages):
            raise IndexError("offset out of range")
        return self._messages[offset]

    def tail(self, count: int) -> List[LogMessage]:
        if count <= 0:
            return []
        return list(self._messages)[-count:]

    def clear(self) -> None:
        self._messages.clear()

    def __len__(self) -> int:
        return len(self._messages)
