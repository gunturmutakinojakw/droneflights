# === Stage 57: Разбор чисел и дат ===
# Project: DroneFlights
from datetime import datetime

def parse_int(text, *, context="value"):
    try:
        return int(text.strip())
    except (ValueError, AttributeError) as exc:
        raise ValueError(f"invalid {context}: {text!r}") from exc

def parse_float(text, *, context="value"):
    try:
        return float(text.strip())
    except (ValueError, AttributeError) as exc:
        raise ValueError(f"invalid {context}: {text!r}") from exc

def parse_duration(text):
    try:
        minutes = parse_int(text, context="duration")
        if minutes < 0:
            raise ValueError("duration must be non-negative")
        return minutes
    except ValueError:
        raise ValueError(f"invalid duration: {text!r}") from None

def parse_height(text, *, unit="meters"):
    try:
        meters = parse_float(text, context="height")
        if meters < 0:
            raise ValueError("height must be non-negative")
        return meters
    except ValueError:
        raise ValueError(f"invalid height: {text!r}") from None

def parse_date(text, *, default_format="%Y-%m-%d"):
    try:
        return datetime.strptime(text.strip(), default_format).date()
    except (ValueError, AttributeError) as exc:
        raise ValueError(f"invalid date: {text!r}") from exc

def parse_minutes_or_seconds(text):
    tokens = text.strip().split()
    if len(tokens) != 2:
        raise ValueError(f"expected 'value unit', got {text!r}")
    number, unit = tokens
    if unit == "min":
        return parse_int(number, context="duration") * 60
    if unit == "sec":
        return parse_int(number, context="duration")
    raise ValueError(f"unknown duration unit: {unit!r}")
