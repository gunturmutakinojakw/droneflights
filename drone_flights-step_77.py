# === Stage 77: Тесты импорта и экспорта ===
# Project: DroneFlights
import csv
import io
import json


def serialize_flight_to_json(flight):
    return json.dumps(flight, indent=2, ensure_ascii=False)


def serialize_flights_to_json(flights):
    return json.dumps(flights, indent=2, ensure_ascii=False)


def parse_json(text):
    return json.loads(text)


def flights_to_csv_rows(flights):
    rows = [
        {
            "id": flight["id"],
            "location": flight["location"],
            "duration": flight["duration"],
            "altitude": flight["altitude"],
            "date": flight["date"],
        }
        for flight in flights
    ]
    return rows


def flights_to_csv(flights):
    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer,
        fieldnames=["id", "location", "duration", "altitude", "date"],
        extrasaction="ignore",
    )
    writer.writeheader()
    writer.writerows(flights_to_csv_rows(flights))
    return buffer.getvalue()


def parse_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    return [
        {
            "id": row["id"],
            "location": row["location"],
            "duration": row["duration"],
            "altitude": row["altitude"],
            "date": row["date"],
        }
        for row in reader
    ]


if __name__ == "__main__":
    flights = [
        {
            "id": "drone-001",
            "location": "A1",
            "duration": 12,
            "altitude": 40,
            "date": "2025-01-10",
        },
        {
            "id": "drone-002",
            "location": "B2",
            "duration": 8,
            "altitude": 25,
            "date": "2025-01-11",
        },
    ]

    json_text = serialize_flights_to_json(flights)
    print("JSON:", json_text)

    csv_text = flights_to_csv(flights)
    print("CSV:", csv_text)

    parsed_back = parse_csv(csv_text)
    print("Parsed:", parsed_back)

    parsed_json = parse_json(json_text)
    print("Parsed JSON:", parsed_json)
