# === Stage 68: Постраничная навигация ===
# Project: DroneFlights
"""DroneFlights pagination module.

Provides terminal-independent page navigation (next/previous) so that
the flight log can be browsed from any output backend, not just a real
terminal.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, List, Optional, Sequence


@dataclass
class Flight:
    """A single drone flight record."""

    place: str
    duration: int
    altitude: int
    date: str


@dataclass
class Battery:
    """A battery with a charge level expressed as a percentage."""

    name: str
    charge: int


@dataclass
class Page:
    """A slice of flights together with the navigation context."""

    flights: List[Flight]
    page_index: int
    page_size: int
    total_pages: int
    current: int = 0


@dataclass
class Paginator:
    """Stateful pager over an ordered collection of flights."""

    flights: List[Flight] = field(default_factory=list)
    page_size: int = 10
    current: int = 0

    def __post_init__(self) -> None:
        if self.page_size <= 0:
            raise ValueError("page_size must be a positive integer")
        self.total_pages = max(1, (len(self.flights) + self.page_size - 1) // self.page_size)
        self.current = min(max(0, self.current), self.total_pages - 1)

    def set_flights(self, flights: Sequence[Flight]) -> None:
        self.flights = list(flights)
        self.total_pages = max(1, (len(self.flights) + self.page_size - 1) // self.page_size)
        self.current = min(max(0, self.current), self.total_pages - 1)

    def has_previous(self) -> bool:
        return self.current > 0

    def has_next(self) -> bool:
        return self.current < self.total_pages - 1

    def previous(self) -> bool:
        if not self.has_previous():
            return False
        self.current -= 1
        return True

    def next(self) -> bool:
        if not self.has_next():
            return False
        self.current += 1
        return True

    def page(self) -> Page:
        return Page(
            flights=self.flights[self.current * self.page_size : (self.current + 1) * self.page_size],
            page_index=self.current,
            page_size=self.page_size,
            total_pages=self.total_pages,
            current=self.current,
        )

    def page_info(self) -> str:
        return f"Page {self.current + 1}/{self.total_pages} ({len(self.page().flights)}/{self.page_size} flights)"
