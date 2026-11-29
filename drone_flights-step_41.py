# === Stage 41: Экспорт в CSV ===
# Project: DroneFlights
import csv
import io


def flight_to_row(flight):
    return [
        flight["location"],
        flight["duration_min"],
        flight["altitude_m"],
        flight["date"],
    ]


def export_flights_to_csv(flights):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL,
                        escapechar="\\", lineterminator="\n")
    writer.writerow(["location", "duration_min", "altitude_m", "date"])
    for flight in flights:
        writer.writerow(flight_to_row(flight))
    return buffer.getvalue()


def test_export_basic():
    flights = [
        {"location": "North Park", "duration_min": 12,
         "altitude_m": 45, "date": "2024-01-15"},
        {"location": "South Bay", "duration_min": 30,
         "altitude_m": 100, "date": "2024-02-20"},
    ]
    result = export_flights_to_csv(flights)
    assert result.splitlines()[0] == "location,duration_min,altitude_m,date"
    assert result.splitlines()[1] == "North Park,12,45,2024-01-15"
    assert result.splitlines()[2] == "South Bay,30,100,2024-02-20"


def test_export_with_comma_in_location():
    flights = [
        {"location": "Cafe, Central", "duration_min": 8,
         "altitude_m": 20, "date": "2024-03-01"},
    ]
    result = export_flights_to_csv(flights)
    assert result.splitlines()[1] == '"Cafe, Central",8,20,2024-03-01'


def test_export_with_newline_in_location():
    flights = [
        {"location": "Line\nTwo", "duration_min": 5,
         "altitude_m": 10, "date": "2024-04-05"},
    ]
    result = export_flights_to_csv(flights)
    assert "Line\\nTwo" in result


if __name__ == "__main__":
    test_export_basic()
    test_export_with_comma_in_location()
    test_export_with_newline_in_location()
    print("all tests passed")
