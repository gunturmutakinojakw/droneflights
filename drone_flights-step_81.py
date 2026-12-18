# === Stage 81: Индексы по полям ===
# Project: DroneFlights
from datetime import date


class Flight:
    def __init__(self, location, duration, altitude, flight_date):
        self.location = location
        self.duration = duration
        self.altitude = altitude
        self.flight_date = flight_date

    def __repr__(self):
        return (
            f"Flight(location={self.location!r}, "
            f"duration={self.duration!r}, "
            f"altitude={self.altitude!r}, "
            f"flight_date={self.flight_date!r})"
        )


class Battery:
    def __init__(self, name, capacity, remaining):
        self.name = name
        self.capacity = capacity
        self.remaining = remaining

    def charge_level(self):
        if self.capacity <= 0:
            return 0.0
        return max(0.0, min(100.0, (self.remaining / self.capacity) * 100.0))

    def __repr__(self):
        return (
            f"Battery(name={self.name!r}, "
            f"capacity={self.capacity!r}, "
            f"remaining={self.remaining!r})"
        )


class FlightLog:
    def __init__(self):
        self.flights = []

    def add_flight(self, flight):
        self.flights.append(flight)

    def find_by_location(self, location):
        results = []
        for flight in self.flights:
            if flight.location == location:
                results.append(flight)
        return results

    def find_by_duration(self, duration):
        results = []
        for flight in self.flights:
            if flight.duration == duration:
                results.append(flight)
        return results

    def find_by_location_and_duration(self, location, duration):
        results = []
        for flight in self.flights:
            if flight.location == location and flight.duration == duration:
                results.append(flight)
        return results


def build_flight_index(log):
    location_index = {}
    duration_index = {}
    for flight in log.flights:
        location_index.setdefault(flight.location, []).append(flight)
        duration_index.setdefault(flight.duration, []).append(flight)
    return location_index, duration_index


def index_lookup(location_index, duration_index, location, duration):
    location_matches = location_index.get(location, [])
    duration_matches = duration_index.get(duration, [])
    if not location_matches or not duration_matches:
        return []
    if location_matches[0] is duration_matches[0]:
        return location_matches
    indexed = set(id(flight) for flight in duration_matches)
    return [flight for flight in location_matches if id(flight) in indexed]
