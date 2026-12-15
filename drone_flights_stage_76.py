# === Stage 76: Тесты граничных случаев ===
# Project: DroneFlights
import datetime


def parse_date(value):
    if not isinstance(value, str) or value.strip() == "":
        return None
    try:
        return datetime.datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except ValueError:
        return None


def clamp(value, low, high):
    if value is None:
        return None
    return max(low, min(high, value))


def is_empty(flight):
    if flight is None:
        return True
    if not isinstance(flight, dict):
        return True
    return (
        not flight.get("location")
        or not flight.get("duration")
        or not flight.get("altitude")
        or not flight.get("date")
    )


class FlightLogger:
    def __init__(self):
        self._entries = []

    def add(self, flight):
        if is_empty(flight):
            return False
        self._entries.append(flight)
        return True

    def __len__(self):
        return len(self._entries)

    def entries(self):
        return list(self._entries)


SAMPLE_LONG_STRING = "a" * 100000


def test_parse_date_valid():
    assert parse_date("2024-01-15") == datetime.date(2024, 1, 15)


def test_parse_date_empty():
    assert parse_date("") is None
    assert parse_date("   ") is None


def test_parse_date_bad():
    assert parse_date("not-a-date") is None
    assert parse_date("15-01-2024") is None
    assert parse_date("2024-13-01") is None
    assert parse_date(None) is None


def test_clamp_values():
    assert clamp(5, 0, 10) == 5
    assert clamp(-5, 0, 10) == 0
    assert clamp(15, 0, 10) == 10
    assert clamp(None, 0, 10) is None


def test_logger_records():
    logger = FlightLogger()
    assert len(logger) == 0
    assert logger.add({"location": "A", "duration": 10, "altitude": 50, "date": "2024-01-01"})
    assert len(logger) == 1
    assert not logger.add({"location": "", "duration": 10, "altitude": 50, "date": "2024-01-01"})
    assert len(logger) == 1


def test_long_string_handled():
    assert len(SAMPLE_LONG_STRING) == 100000
    assert parse_date(SAMPLE_LONG_STRING) is None


if __name__ == "__main__":
    test_parse_date_valid()
    test_parse_date_empty()
    test_parse_date_bad()
    test_clamp_values()
    test_logger_records()
    test_long_string_handled()
    print("All boundary tests passed")
