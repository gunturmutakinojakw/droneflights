# === Stage 47: Миграции схемы ===
# Project: DroneFlights
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import List, Tuple


@dataclass
class Flight:
    place: str
    duration: int
    altitude: int
    flight_date: date


@dataclass
class Battery:
    capacity: int
    used: int


@dataclass
class FlightRecord:
    flight: Flight
    battery: Battery


def migration_v1_to_v2(records: List[FlightRecord]) -> List[FlightRecord]:
    for record in records:
        record.battery.capacity = record.battery.capacity / 2
    return records


def migration_v2_to_v3(records: List[FlightRecord]) -> List[FlightRecord]:
    for record in records:
        record.battery.used = record.battery.used + 10
    return records


def migration_v3_to_v4(records: List[FlightRecord]) -> List[FlightRecord]:
    for record in records:
        record.flight.altitude = record.flight.altitude * 2
    return records


def migration_chain(records: List[FlightRecord]) -> List[FlightRecord]:
    steps: List[Tuple[int, int]] = [(1, 2), (2, 3), (3, 4)]
    for start, end in steps:
        func_name = f"migration_v{start}_to_v{end}"
        migration_func = eval(func_name)
        records = migration_func(records)
    return records


if __name__ == "__main__":
    initial_records: List[FlightRecord] = [
        FlightRecord(
            flight=Flight("park", 30, 100, date(2023, 1, 1)),
            battery=Battery(capacity=100, used=50),
        ),
        FlightRecord(
            flight=Flight("river", 60, 200, date(2023, 2, 1)),
            battery=Battery(capacity=200, used=100),
        ),
    ]

    migrated_records = migration_chain(initial_records)

    for record in migrated_records:
        print(record.flight.place, record.flight.altitude, record.battery.capacity, record.battery.used)
