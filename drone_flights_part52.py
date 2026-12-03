# === Stage 52: Настройки приложения ===
# Project: DroneFlights
"""Application settings for DroneFlights with validation and defaults."""

DEFAULTS = {
    "max_flight_duration_minutes": 30,
    "min_battery_percentage": 15,
    "max_flight_altitude_meters": 120,
    "timezone": "UTC",
    "max_flight_count_per_day": 5,
    "require_geofence": True,
}

VALID_TIMEZONES = {"UTC", "Europe/Moscow", "America/New_York", "Asia/Tokyo"}

VALID_BOOLEAN_VALUES = {"true", "false", "yes", "no", "1", "0"}


def _validate_duration(value, default):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if number <= 0:
        return default
    return int(number)


def _validate_percentage(value, default):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if not 0 <= number <= 100:
        return default
    return int(number)


def _validate_altitude(value, default):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if number <= 0:
        return default
    return int(number)


def _validate_timezone(value, default):
    if value in VALID_TIMEZONES:
        return value
    return default


def _validate_boolean(value, default):
    if value in VALID_BOOLEAN_VALUES:
        return value in ("true", "yes", "1")
    return default


def _validate_count(value, default):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if number < 0:
        return default
    return int(number)


def load_settings(raw=None):
    raw = raw or {}
    return {
        "max_flight_duration_minutes": _validate_duration(raw.get("max_flight_duration_minutes"), DEFAULTS["max_flight_duration_minutes"]),
        "min_battery_percentage": _validate_percentage(raw.get("min_battery_percentage"), DEFAULTS["min_battery_percentage"]),
        "max_flight_altitude_meters": _validate_altitude(raw.get("max_flight_altitude_meters"), DEFAULTS["max_flight_altitude_meters"]),
        "timezone": _validate_timezone(raw.get("timezone"), DEFAULTS["timezone"]),
        "max_flight_count_per_day": _validate_count(raw.get("max_flight_count_per_day"), DEFAULTS["max_flight_count_per_day"]),
        "require_geofence": _validate_boolean(raw.get("require_geofence"), DEFAULTS["require_geofence"]),
    }


DEFAULT_SETTINGS = load_settings()
