# === Stage 42: Импорт из CSV ===
# Project: DroneFlights
import csv
import io
from datetime import datetime


def _parse_date(value):
    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except (ValueError, AttributeError):
        return None


def import_flights_from_csv(text):
    """Parse flights from a CSV string.

    Header names are matched case-insensitively and with surrounding
    whitespace trimmed. Empty lines and rows that are entirely empty
    are skipped. Returns a list of flight dictionaries or ``None``
    when the input is empty.
    """
    if text is None:
        return None

    reader = csv.reader(io.StringIO(text))
    try:
        header = next(reader)
    except StopIteration:
        return None

    normalized = [h.strip().lower() for h in header]
    name_to_index = {name: i for i, name in enumerate(normalized)}

    required = ("location", "duration", "altitude", "date")
    missing = [col for col in required if col not in name_to_index]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))

    location_idx = name_to_index["location"]
    duration_idx = name_to_index["duration"]
    altitude_idx = name_to_index["altitude"]
    date_idx = name_to_index["date"]

    flights = []
    for raw_row in reader:
        if not raw_row or all(cell.strip() == "" for cell in raw_row):
            continue

        if len(raw_row) <= max(required):
            continue

        location = raw_row[location_idx].strip()
        duration = raw_row[duration_idx].strip()
        altitude = raw_row[altitude_idx].strip()
        date = _parse_date(raw_row[date_idx])

        if not location or not duration or not altitude:
            continue

        flights.append(
            {
                "location": location,
                "duration": duration,
                "altitude": altitude,
                "date": date,
            }
        )

    return flights
