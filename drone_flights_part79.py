# === Stage 79: Проверка целостности ===
# Project: DroneFlights
# Stage 79: data integrity checks and automatic repair of simple issues.
import datetime
from typing import List, Optional, Tuple


class Flight:
    def __init__(self, identifier: str, location: str,
                 duration_minutes: float, altitude_m: float,
                 date: datetime.date):
        self.identifier = identifier
        self.location = location
        self.duration_minutes = duration_minutes
        self.altitude_m = altitude_m
        self.date = date


class Battery:
    def __init__(self, identifier: str, capacity_mah: float):
        self.identifier = identifier
        self.capacity_mah = capacity_mah


class FlightLog:
    def __init__(self):
        self.flights: List[Flight] = []
        self.batteries: List[Battery] = []
        self._repair_log: List[str] = []

    def add_flight(self, flight: Flight) -> None:
        self.flights.append(flight)

    def add_battery(self, battery: Battery) -> None:
        self.batteries.append(battery)

    def repair_simple_issues(self) -> List[str]:
        """Detect and fix simple integrity problems, returning a report."""
        repaired: List[str] = []
        now = datetime.date.today()

        for flight in self.flights:
            if flight.identifier == "":
                flight.identifier = "UNKNOWN"
                repaired.append(f"flight {flight.identifier}: empty identifier")

            if not isinstance(flight.date, datetime.date):
                flight.date = now
                repaired.append(f"flight {flight.identifier}: invalid date")

            if flight.duration_minutes <= 0:
                flight.duration_minutes = 0.0
                repaired.append(f"flight {flight.identifier}: non-positive duration")

            if flight.altitude_m < 0:
                flight.altitude_m = 0.0
                repaired.append(f"flight {flight.identifier}: negative altitude")

            if flight.location == "":
                flight.location = "UNKNOWN"
                repaired.append(f"flight {flight.identifier}: empty location")

        for battery in self.batteries:
            if battery.identifier == "":
                battery.identifier = "UNKNOWN"
                repaired.append(f"battery {battery.identifier}: empty identifier")

            if battery.capacity_mah <= 0:
                battery.capacity_mah = 0.0
                repaired.append(f"battery {battery.identifier}: non-positive capacity")

        return repaired
