# === Stage 63: Справка по командам ===
# Project: DroneFlights
"""DroneFlights help module: command reference with usage examples."""

HELP = {
    "add": (
        "Add a new flight record.",
        "Usage: python drone_flights.py add",
        "Example:",
        "  python drone_flights.py add --site north --duration 12 --height 50 --date 2024-05-01",
    ),
    "list": (
        "List all stored flights.",
        "Usage: python drone_flights.py list",
        "Example:",
        "  python drone_flights.py list",
    ),
    "show": (
        "Show details of a specific flight.",
        "Usage: python drone_flights.py show <flight_id>",
        "Example:",
        "  python drone_flights.py show f001",
    ),
    "stats": (
        "Show battery and site statistics.",
        "Usage: python drone_flights.py stats",
        "Example:",
        "  python drone_flights.py stats",
    ),
    "limit": (
        "Show flight restrictions for a site.",
        "Usage: python drone_flights.py limit <site>",
        "Example:",
        "  python drone_flights.py limit north",
    ),
    "battery": (
        "Add or update a battery record.",
        "Usage: python drone_flights.py battery --capacity 5000 --used 3200",
        "Example:",
        "  python drone_flights.py battery --capacity 5000 --used 3200 --site north",
    ),
}

EXAMPLE_SESSION = (
    "add --site north --duration 12 --height 50 --date 2024-05-01\n"
    "add --site east --duration 8 --height 30 --date 2024-05-02\n"
    "battery --capacity 5000 --used 3200 --site north\n"
    "list\n"
    "show f001\n"
    "stats\n"
    "limit north\n"
)
