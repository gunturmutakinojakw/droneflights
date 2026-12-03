# === Stage 51: Цветной вывод ===
# Project: DroneFlights
import os


def _ansi_enabled() -> bool:
    return os.environ.get("NO_COLOR") is None


def color_enabled() -> bool:
    return _ansi_enabled()


def _wrap(text: str, code: str) -> str:
    if not color_enabled():
        return text
    return f"\033[{code}m{text}\033[0m"


def cyan(text: str) -> str:
    return _wrap(text, "36")


def green(text: str) -> str:
    return _wrap(text, "32")


def red(text: str) -> str:
    return _wrap(text, "31")


def yellow(text: str) -> str:
    return _wrap(text, "33")


def magenta(text: str) -> str:
    return _wrap(text, "35")


def bold(text: str) -> str:
    return _wrap(text, "1")


def dim(text: str) -> str:
    return _wrap(text, "2")


def header(title: str) -> str:
    return bold(cyan(title))


def flight_label(identifier: str, duration_minutes: int) -> str:
    if duration_minutes >= 30:
        color = green
    elif duration_minutes >= 15:
        color = yellow
    else:
        color = red
    return color(f"{identifier} {duration_minutes} min")


def battery_label(identifier: str, percentage: int) -> str:
    if percentage <= 20:
        color = red
    elif percentage <= 50:
        color = yellow
    else:
        color = green
    return color(f"{identifier} {percentage}%")


def location_label(identifier: str) -> str:
    return magenta(identifier)


def restriction_label(identifier: str) -> str:
    return dim(identifier)


def line(text: str) -> str:
    return f"\n{header(text)}\n"


def separator() -> str:
    return dim("-" * 40)


def print_flight_summary(flight: dict) -> None:
    print(line("Flight"))
    print(f"{separator()}")
    print(f"{header(flight['location'])}")
    print(flight_label(flight['identifier'], flight['duration_minutes']))
    print(flight_label("Altitude", flight['altitude']))
    print(flight_label("Date", flight['date']))
    print(flight_label("Battery", flight['battery']['percentage']))
    print()


def print_restrictions(restrictions: list) -> None:
    print(line("Restrictions"))
    print(f"{separator()}")
    for restriction in restrictions:
        print(restriction_label(restriction))
    print()
