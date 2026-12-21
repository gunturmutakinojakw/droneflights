# === Stage 83: Обработка ошибок верхнего уровня ===
# Project: DroneFlights
from enum import IntEnum


class ErrorCode(IntEnum):
    SUCCESS = 0
    INVALID_FLIGHT = 1
    INVALID_DURATION = 2
    INVALID_HEIGHT = 3
    INVALID_LOCATION = 4
    LOW_BATTERY = 5
    RESTRICTION = 6
    NOT_FOUND = 7
    ALREADY_EXISTS = 8
    INTERNAL = 9


def add_flight(location, duration_minutes, altitude_meters, battery_percent, existing_locations=None):
    if location is None or location.strip() == "":
        raise ValueError("Flight location cannot be empty")
    if duration_minutes is None or duration_minutes <= 0:
        raise ValueError("Flight duration must be a positive number of minutes")
    if altitude_meters is None or altitude_meters < 0:
        raise ValueError("Flight altitude cannot be negative")

    if battery_percent is not None and battery_percent < 15:
        raise RuntimeError("Battery level too low to launch the drone")

    if existing_locations is not None:
        if location in existing_locations:
            raise RuntimeError(f"Flight at {location} already recorded")
        for restriction in existing_locations.values():
            if restriction["restricted"] and location in restriction["restricted_areas"]:
                raise RuntimeError(f"Restricted area: {location}")

    recorded = {
        "location": location,
        "duration_minutes": duration_minutes,
        "altitude_meters": altitude_meters,
        "battery_percent": battery_percent,
    }
    return recorded


def record_flight_safely(location, duration_minutes, altitude_meters, battery_percent, existing_locations=None):
    try:
        return add_flight(location, duration_minutes, altitude_meters, battery_percent, existing_locations)
    except ValueError as exc:
        print(f"Invalid input: {exc}")
        return ErrorCode.INVALID_FLIGHT
    except RuntimeError as exc:
        print(f"Flight blocked: {exc}")
        return ErrorCode.RESTRICTION
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        return ErrorCode.INTERNAL
