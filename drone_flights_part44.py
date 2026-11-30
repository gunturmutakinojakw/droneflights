# === Stage 44: Загрузка из файла ===
# Project: DroneFlights
import json
from datetime import datetime


def _parse_flight(raw):
    if not isinstance(raw, dict):
        raise ValueError("flight record is not an object")
    try:
        return {
            "location": str(raw["location"]),
            "duration": float(raw["duration"]),
            "altitude": float(raw["altitude"]),
            "date": datetime.strptime(raw["date"], "%Y-%m-%d").date(),
        }
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"malformed flight record: {exc}")


def load_flights(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
    except FileNotFoundError:
        return []
    except (OSError, ValueError) as exc:
        raise ValueError(f"could not read flights from {path!r}: {exc}")
    if isinstance(raw, dict):
        raw = raw.get("flights", [])
    if not isinstance(raw, list):
        raise ValueError("top-level flights container is not a list")
    return [_parse_flight(record) for record in raw]


def load_batteries(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
    except FileNotFoundError:
        return {}
    except (OSError, ValueError) as exc:
        raise ValueError(f"could not read batteries from {path!r}: {exc}")
    if not isinstance(raw, dict):
        raise ValueError("batteries container must be an object")
    return {str(key): battery for key, battery in raw.items() if isinstance(battery, dict)}
