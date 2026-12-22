# === Stage 84: Проверка типов ===
# Project: DroneFlights
from functools import wraps
from typing import Callable, Any, Tuple, Dict, Optional


def type_checker(*expected: Tuple[type, str]) -> Callable:
    """Decorator that validates argument types at runtime.

    Each entry in `expected` is a pair of (type, name). The wrapped
    function is called with the declared argument names as keyword
    arguments. If any argument does not match its expected type, a
    TypeError is raised naming the offending parameter.
    """
    def decorator(func: Callable) -> Callable:
        signature = func.__code__.co_varnames[:func.__code__.co_argcount]

        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            for (expected_type, name), position in zip(expected, signature):
                value = args[position] if position < len(args) else kwargs.get(name)
                if value is None and name not in kwargs and position >= len(args):
                    continue
                if not isinstance(value, expected_type):
                    raise TypeError(
                        f"Argument '{name}' of '{func.__name__}' "
                        f"must be {expected_type.__name__}, "
                        f"got {type(value).__name__}"
                    )
            return func(*args, **kwargs)

        return wrapper

    return decorator


@type_checker((int, "duration_minutes"), (int, "max_height"))
def calculate_flight_stats(duration_minutes: int, max_height: int) -> Dict[str, Any]:
    """Compute simple flight statistics from duration and height limits."""
    efficiency = duration_minutes / max_height if max_height else 0
    return {
        "duration_minutes": duration_minutes,
        "max_height": max_height,
        "efficiency_ratio": efficiency,
    }


@type_checker((str, "location"), (Optional[int], "altitude"))
def register_flight(location: str, altitude: Optional[int] = None) -> str:
    """Register a flight with a location and optional altitude."""
    return f"Flight recorded at {location} at {altitude} meters"


if __name__ == "__main__":
    stats = calculate_flight_stats(duration_minutes=30, max_height=120)
    print(stats)

    message = register_flight(location="Base Alpha", altitude=80)
    print(message)

    try:
        calculate_flight_stats(duration_minutes="thirty", max_height=120)
    except TypeError as error:
        print(error)
