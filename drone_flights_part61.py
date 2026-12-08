# === Stage 61: Режим dry-run ===
# Project: DroneFlights
import argparse
from dataclasses import dataclass
from datetime import date


@dataclass
class FlightRecord:
    location: str
    duration_minutes: int
    altitude_meters: int
    flight_date: date


@dataclass
class Battery:
    name: str
    capacity_mah: int
    charge_percent: int


@dataclass
class FlightJournal:
    flights: list = None
    batteries: list = None

    def __post_init__(self):
        if self.flights is None:
            self.flights = []
        if self.batteries is None:
            self.batteries = []

    def add_flight(self, flight: FlightRecord) -> None:
        self.flights.append(flight)

    def add_battery(self, battery: Battery) -> None:
        self.batteries.append(battery)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="droneflights",
        description="Drone flight journal: flights, batteries, locations, and limits.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    for command in ("add_flight", "add_battery", "add_location", "set_limit"):
        sub = subparsers.add_parser(command, help=f"Record a {command}.")
        sub.add_argument("--dry-run", action="store_true",
                         help="Show what would change without saving it.")
        return parser


def resolve_target(journal: FlightJournal, command: str, args: argparse.Namespace):
    if command == "add_flight":
        return journal.flights
    if command == "add_battery":
        return journal.batteries
    if command == "add_location":
        return journal.flights
    return None


def apply_mutation(journal: FlightJournal, command: str, args: argparse.Namespace,
                   new_value) -> bool:
    if args.dry_run:
        target = resolve_target(journal, command, args)
        preview = new_value
        if command == "add_flight":
            preview = FlightRecord(
                location=preview.location,
                duration_minutes=preview.duration_minutes,
                altitude_meters=preview.altitude_meters,
                flight_date=preview.flight_date,
            )
        elif command == "add_battery":
            preview = Battery(
                name=preview.name,
                capacity_mah=preview.capacity_mah,
                charge_percent=preview.charge_percent,
            )
        elif command == "set_limit":
            preview = {"limit_type": command, "value": preview.value}
        print(f"[dry-run] Would {command}: {preview}")
        return False

    target = resolve_target(journal, command, args)
    target.append(preview)
    return True


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    journal = FlightJournal()

    if not apply_mutation(journal, args.command, args, _parse_args(args)):
        print("[dry-run] No changes were written to the journal.")
    else:
        print(f"Recorded: {args.command}.")


def _parse_args(args: argparse.Namespace):
    if args.command == "add_flight":
        return FlightRecord(args.location, args.duration_minutes,
                            args.altitude_meters, args.flight_date)
    if args.command == "add_battery":
        return Battery(args.name, args.capacity_mah, args.charge_percent)
    if args.command == "set_limit":
        return {"limit_type": args.command, "value": args.value}
    return None


if __name__ == "__main__":
    main()
