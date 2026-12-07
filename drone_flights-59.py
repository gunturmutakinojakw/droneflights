# === Stage 59: Подкоманды argparse ===
# Project: DroneFlights
import argparse
import json
import sys


def _load_flights(path):
    if not path:
        return []
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, list):
            return data
        return data.get("flights", [])
    except (OSError, json.JSONDecodeError):
        return []


def _save_flights(path, flights):
    if not path:
        return
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(flights, handle, ensure_ascii=False, indent=2)


def _add_flight(args, flights):
    flights.append({
        "location": args.location,
        "duration": args.duration,
        "altitude": args.altitude,
        "date": args.date,
    })
    _save_flights(args.flights, flights)
    print(f"Added flight to {args.location}")


def _list_flights(args, flights):
    if not flights:
        print("No flights recorded")
        return
    for index, flight in enumerate(flights, start=1):
        print(
            f"[{index}] {flight['location']} - "
            f"{flight['duration']} min at {flight['altitude']} m on "
            f"{flight['date']}"
        )


def _show_flight(args, flights):
    if args.index <= 0 or args.index > len(flights):
        print(f"Flight {args.index} not found")
        return
    flight = flights[args.index - 1]
    print(json.dumps(flight, ensure_ascii=False, indent=2))


def build_parser():
    parser = argparse.ArgumentParser(
        prog="droneflights",
        description="Drone flights journal",
    )
    parser.add_argument(
        "--flights",
        default="flights.json",
        help="Path to flights file",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a flight")
    add_parser.add_argument("location")
    add_parser.add_argument("duration", type=float)
    add_parser.add_argument("altitude", type=float)
    add_parser.add_argument("date", default="today")
    add_parser.set_defaults(func=_add_flight)

    list_parser = subparsers.add_parser("list", help="List flights")
    list_parser.set_defaults(func=_list_flights)

    show_parser = subparsers.add_parser("show", help="Show a flight")
    show_parser.add_argument("index", type=int)
    show_parser.set_defaults(func=_show_flight)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    flights = _load_flights(args.flights)
    args.flights = flights
    args.func(args, flights)


if __name__ == "__main__":
    main()
