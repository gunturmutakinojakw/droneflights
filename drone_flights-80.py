# === Stage 80: Кэш отчётов ===
# Project: DroneFlights
import time
import hashlib
from typing import Callable, Any, Optional


class ReportCache:
    """Simple TTL cache with invalidation on data change.

    Heavy reports are expensive to compute, so we cache their results.
    A cache entry is invalidated when either the TTL expires or the
    underlying data hash changes.
    """

    def __init__(self, ttl: float = 60.0) -> None:
        self.ttl = ttl
        self._store: dict[str, tuple[float, str, Any]] = {}
        self._compute: dict[str, Callable[[Any], Any]] = {}

    def register(self, key: str, compute: Callable[[Any], Any]) -> None:
        self._compute[key] = compute

    def get(self, key: str, data: Any) -> Any:
        if key not in self._compute:
            raise KeyError(f"no registered report for key {key!r}")

        entry = self._store.get(key)
        if entry is not None:
            stored_time, stored_hash, result = entry
            if (time.monotonic() - stored_time) < self.ttl and \
                    hashlib.sha256(repr(data).encode("utf-8")).hexdigest() == stored_hash:
                return result

        self._store[key] = (
            time.monotonic(),
            hashlib.sha256(repr(data).encode("utf-8")).hexdigest(),
            self._compute[key](data),
        )
        return self._store[key][2]

    def invalidate(self, key: Optional[str] = None) -> None:
        if key is None:
            self._store.clear()
        else:
            self._store.pop(key, None)


def build_flight_summary(flights: list[dict[str, Any]]) -> str:
    total_time = sum(float(f.get("duration", 0)) for f in flights)
    return (
        f"{len(flights)} flights, "
        f"total {total_time:.1f} minutes, "
        f"avg {total_time / len(flights):.1f} minutes per flight"
    )


if __name__ == "__main__":
    cache = ReportCache(ttl=10.0)
    cache.register("flight_summary", build_flight_summary)

    data = [{"place": "A", "duration": 10}, {"place": "B", "duration": 20}]

    first = cache.get("flight_summary", data)
    second = cache.get("flight_summary", data)
    print(first)
    print(second, "(cached)")

    changed = [{"place": "C", "duration": 50}]
    print(cache.get("flight_summary", changed), "(recomputed)")

    cache.invalidate()
    print(cache.get("flight_summary", changed), "(recomputed after invalidation)")
