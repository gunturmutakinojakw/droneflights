# === Stage 60: Подкоманды изменения ===
# Project: DroneFlights
def _edit_flight(args, flights, battery):
    key = args.key
    if not key:
        print("error: --key is required for edit")
        return
    for flight in flights:
        if flight["id"] == key:
            if args.duration:
                flight["duration"] = args.duration
            if args.height:
                flight["height"] = args.height
            if args.date:
                flight["date"] = args.date
            if args.location:
                flight["location"] = args.location
            print(f"updated flight {key}")
            return
    print(f"error: flight {key} not found")


def _delete_flight(args, flights, battery):
    key = args.key
    for index, flight in enumerate(flights):
        if flight["id"] == key:
            del flights[index]
            print(f"deleted flight {key}")
            return
    print(f"error: flight {key} not found")


def _report_flight(args, flights, battery):
    key = args.key
    for flight in flights:
        if flight["id"] == key:
            if args.battery:
                charge = battery.get(key)
                status = "ok" if charge >= 20 else "low"
                print(f"flight {key}: {flight['location']}, "
                      f"{flight['duration']}m, {flight['height']}m, "
                      f"{flight['date']}, battery {status}")
            else:
                print(f"flight {key}: {flight['location']}, "
                      f"{flight['duration']}m, {flight['height']}m, "
                      f"{flight['date']}")
            return
    print(f"error: flight {key} not found")


def build_flight_parser(subparsers):
    parser = subparsers.add_parser("flight")
    flight_parser = parser.add_subparsers(dest="flight_command")

    edit_parser = flight_parser.add_parser("edit")
    edit_parser.add_argument("--key", required=True)
    edit_parser.add_argument("--duration")
    edit_parser.add_argument("--height")
    edit_parser.add_argument("--date")
    edit_parser.add_argument("--location")

    delete_parser = flight_parser.add_parser("delete")
    delete_parser.add_argument("--key", required=True)

    report_parser = flight_parser.add_parser("report")
    report_parser.add_argument("--key", required=True)
    report_parser.add_argument("--battery", action="store_true")

    parser.set_defaults(func=handle_flight_command)


def handle_flight_command(args, flights, battery):
    if args.flight_command == "edit":
        _edit_flight(args, flights, battery)
    elif args.flight_command == "delete":
        _delete_flight(args, flights, battery)
    elif args.flight_command == "report":
        _report_flight(args, flights, battery)
    else:
        print("error: no flight command provided")
