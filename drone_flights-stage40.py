# === Stage 40: Импорт из JSON ===
# Project: DroneFlights
import json
from datetime import datetime


class Flight:
    required_fields = ("location", "duration", "altitude", "date")

    def __init__(self, location, duration, altitude, date):
        self.location = location
        self.duration = duration
        self.altitude = altitude
        self.date = date

    def as_dict(self):
        return {
            "location": self.location,
            "duration": self.duration,
            "altitude": self.altitude,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data):
        missing = [f for f in cls.required_fields if f not in data]
        if missing:
            raise ValueError(f"missing fields: {', '.join(missing)}")
        return cls(
            location=data["location"],
            duration=data["duration"],
            altitude=data["altitude"],
            date=data["date"],
        )


def import_flights_from_json(json_string):
    accepted = []
    rejected = []

    try:
        payload = json.loads(json_string)
    except (json.JSONDecodeError, TypeError) as error:
        rejected.append({"reason": f"invalid json: {error}"})
        return accepted, rejected

    if isinstance(payload, dict) and "flights" not in payload:
        rejected.append({"reason": "missing 'flights' container"})
        return accepted, rejected

    entries = payload.get("flights")
    if entries is None:
        return accepted, rejected

    if not isinstance(entries, list):
        rejected.append({"reason": "'flights' must be a list"})
        return accepted, rejected

    for index, entry in enumerate(entries):
        record = {"index": index}
        try:
            if not isinstance(entry, dict):
                raise ValueError("entry is not an object")
            flight = Flight.from_dict(entry)
            record["flight"] = flight
            accepted.append(flight)
        except ValueError as error:
            record["reason"] = str(error)
            rejected.append(record)

    return accepted, rejected


def main():
    sample = (
        '{"flights": '
        '[{"location": "A1", "duration": 12, "altitude": 50, "date": "2024-05-01"}, '
        '1234, '
        '{"location": "A2", "duration": 15, "altitude": 60, "date": "2024-05-02"}]'
    )

    accepted, rejected = import_flights_from_json(sample)

    print(f"accepted: {len(accepted)}")
    for flight in accepted:
        print(flight.as_dict())

    print(f"rejected: {len(rejected)}")
    for record in rejected:
        print(record)


if __name__ == "__main__":
    main()
