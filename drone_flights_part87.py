# === Stage 87: Самопроверка ===
# Project: DroneFlights
def validate_flight(flight):
    location = flight["location"]
    duration = flight["duration"]
    altitude = flight["altitude"]
    date = flight["date"]

    valid_locations = ["home", "field_a", "field_b", "warehouse"]
    if location not in valid_locations:
        return False, f"invalid location {location!r}"

    if not isinstance(duration, (int, float)) or duration <= 0:
        return False, f"invalid duration {duration!r}"

    if altitude <= 0 or altitude > 120:
        return False, f"invalid altitude {altitude!r}"

    try:
        date.fromisoformat(date)
    except (ValueError, TypeError):
        return False, f"invalid date {date!r}"

    return True, "ok"


def summarize_flight(flight):
    location = flight["location"]
    duration = flight["duration"]
    altitude = flight["altitude"]
    date = flight["date"]
    return f"flight over {location} on {date}, {duration} minutes, {altitude} m"


def report_flight(journal, index=0):
    if not journal:
        return "no flights recorded"

    total = 0
    for flight in journal:
        ok, message = validate_flight(flight)
        if not ok:
            return f"self-check failed at index {index}: {message}"
        total += 1

    locations = sorted({f["location"] for f in journal})
    max_altitude = max(f["altitude"] for f in journal)
    max_duration = max(f["duration"] for f in journal)
    return (f"self-check passed for {total} flights; "
            f"locations {locations}, max altitude {max_altitude} m, "
            f"max duration {max_duration} minutes")


def main():
    journal = [
        {"location": "home", "duration": 12, "altitude": 40, "date": "2024-01-15"},
        {"location": "field_a", "duration": 25, "altitude": 80, "date": "2024-01-16"},
        {"location": "field_b", "duration": 30, "altitude": 100, "date": "2024-01-17"},
    ]

    print(report_flight(journal))

    bad_journal = [
        {"location": "home", "duration": 12, "altitude": 40, "date": "2024-01-15"},
        {"location": "unknown", "duration": 12, "altitude": 40, "date": "2024-01-15"},
    ]
    print(report_flight(bad_journal))


if __name__ == "__main__":
    main()
