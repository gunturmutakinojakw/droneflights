# === Stage 86: Демонстрационный сценарий ===
# Project: DroneFlights
import random
from datetime import datetime


class Flight:
    def __init__(self, location, duration, altitude, date):
        self.location = location
        self.duration = duration
        self.altitude = altitude
        self.date = date

    def __repr__(self):
        return (f"Flight(location={self.location}, duration={self.duration}, "
                f"altitude={self.altitude}, date={self.date})")


class Battery:
    def __init__(self, capacity, current):
        self.capacity = capacity
        self.current = current

    @property
    def percentage(self):
        return int(round(self.current / self.capacity * 100))

    def __repr__(self):
        return (f"Battery(capacity={self.capacity}, current={self.current}, "
                f"percentage={self.percentage}%)")


def demo():
    print("=== DroneFlights Demo ===")
    print()

    batteries = {
        "main": Battery(5000, 4200),
        "backup": Battery(3000, 3000),
    }

    flights = [
        Flight("warehouse-A", 12, 50, "2024-01-15"),
        Flight("parking-B", 8, 30, "2024-01-16"),
        Flight("roof-C", 15, 80, "2024-01-17"),
    ]

    print("Batteries:")
    for name, battery in batteries.items():
        print(f"  {name}: {battery}")

    print()
    print("Flights:")
    for flight in flights:
        print(f"  {flight}")

    print()
    avg_duration = sum(f.duration for f in flights) / len(flights)
    print(f"Statistics:")
    print(f"  Total flights: {len(flights)}")
    print(f"  Average duration: {avg_duration:.1f} min")
    print(f"  Highest altitude: {max(f.altitude for f in flights)} m")
    print(f"  Battery backup level: {batteries['backup'].percentage}%")

    print()
    print("Simulated new flight:")
    new_flight = Flight(
        location=random.choice(["garden-D", "dock-E", "tower-F"]),
        duration=random.randint(5, 20),
        altitude=random.randint(20, 100),
        date=datetime.now().strftime("%Y-%m-%d"),
    )
    print(f"  {new_flight}")


demo()
