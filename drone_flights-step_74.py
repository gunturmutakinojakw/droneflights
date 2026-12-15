# === Stage 74: Тесты основных операций ===
# Project: DroneFlights
import unittest
from datetime import date


class Flight:
    def __init__(self, location, duration, altitude, flight_date):
        self.location = location
        self.duration = duration
        self.altitude = altitude
        self.flight_date = flight_date

    def to_dict(self):
        return {
            "location": self.location,
            "duration": self.duration,
            "altitude": self.altitude,
            "flight_date": self.flight_date.isoformat() if isinstance(self.flight_date, date) else self.flight_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            location=data["location"],
            duration=data["duration"],
            altitude=data["altitude"],
            flight_date=date.fromisoformat(data["flight_date"]),
        )


class TestFlight(unittest.TestCase):
    def test_create_flight(self):
        flight = Flight(
            location="Warehouse A",
            duration=12,
            altitude=50,
            flight_date=date(2024, 1, 15),
        )
        self.assertEqual(flight.location, "Warehouse A")
        self.assertEqual(flight.duration, 12)
        self.assertEqual(flight.altitude, 50)
        self.assertEqual(flight.flight_date, date(2024, 1, 15))

    def test_edit_flight_location(self):
        flight = Flight("Warehouse A", 12, 50, date(2024, 1, 15))
        flight.location = "Warehouse B"
        self.assertEqual(flight.location, "Warehouse B")

    def test_edit_flight_duration(self):
        flight = Flight("Warehouse A", 12, 50, date(2024, 1, 15))
        flight.duration = 20
        self.assertEqual(flight.duration, 20)

    def test_edit_flight_altitude(self):
        flight = Flight("Warehouse A", 12, 50, date(2024, 1, 15))
        flight.altitude = 80
        self.assertEqual(flight.altitude, 80)

    def test_edit_flight_date(self):
        flight = Flight("Warehouse A", 12, 50, date(2024, 1, 15))
        flight.flight_date = date(2024, 2, 20)
        self.assertEqual(flight.flight_date, date(2024, 2, 20))

    def test_to_dict(self):
        flight = Flight("Warehouse A", 12, 50, date(2024, 1, 15))
        data = flight.to_dict()
        self.assertEqual(data["location"], "Warehouse A")
        self.assertEqual(data["duration"], 12)
        self.assertEqual(data["altitude"], 50)
        self.assertEqual(data["flight_date"], "2024-01-15")

    def test_from_dict(self):
        data = {
            "location": "Warehouse A",
            "duration": 12,
            "altitude": 50,
            "flight_date": "2024-01-15",
        }
        flight = Flight.from_dict(data)
        self.assertEqual(flight.location, "Warehouse A")
        self.assertEqual(flight.duration, 12)
        self.assertEqual(flight.altitude, 50)
        self.assertEqual(flight.flight_date, date(2024, 1, 15))

    def test_edit_via_dict_roundtrip(self):
        data = {
            "location": "Warehouse A",
            "duration": 12,
            "altitude": 50,
            "flight_date": "2024-01-15",
        }
        flight = Flight.from_dict(data)
        flight.location = "Warehouse C"
        flight.duration = 30
        edited_data = flight.to_dict()
        edited_data["duration"] = 30
        reloaded = Flight.from_dict(edited_data)
        self.assertEqual(reloaded.location, "Warehouse C")
        self.assertEqual(reloaded.duration, 30)
        self.assertEqual(reloaded.flight_date, date(2024, 1, 15))


if __name__ == "__main__":
    unittest.main()
