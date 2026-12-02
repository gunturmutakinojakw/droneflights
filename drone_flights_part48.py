# === Stage 48: Отчёт в Markdown ===
# Project: DroneFlights
import datetime
from collections import defaultdict


def export_report(flights, batteries, location_names, battery_names, title):
    """Export a Markdown report summarizing flights, batteries, and locations."""
    location_totals = defaultdict(int)
    battery_totals = defaultdict(int)
    for flight in flights:
        location_totals[flight.location] += 1
        battery_totals[flight.battery] += 1

    location_rows = []
    for name in location_names:
        count = location_totals.get(name, 0)
        location_rows.append(f"| {name} | {count} |")

    battery_rows = []
    for name in battery_names:
        count = battery_totals.get(name, 0)
        battery_rows.append(f"| {name} | {count} |")

    lines = []
    lines.append(f"# {title}")
    lines.append("")
    lines.append(f"Generated: {datetime.datetime.now().isoformat(timespec='seconds')}")
    lines.append("")
    lines.append(f"Total flights: {len(flights)}")
    lines.append("")
    lines.append("## Flights by Location")
    lines.append("")
    lines.append("| Location | Flights |")
    lines.append("| --- | --- |")
    lines.extend(location_rows)
    lines.append("")
    lines.append("## Flights by Battery")
    lines.append("")
    lines.append("| Battery | Flights |")
    lines.append("| --- | --- |")
    lines.extend(battery_rows)
    lines.append("")
    return "\n".join(lines)


def export_flight_log(flights, location_names, title):
    """Export a Markdown table listing all flights sorted by date."""
    rows = []
    for flight in sorted(flights, key=lambda f: f.date):
        rows.append(
            f"| {flight.date} | {flight.location} | {flight.duration} | "
            f"{flight.altitude} |"
        )

    lines = []
    lines.append(f"# {title}")
    lines.append("")
    lines.append("## Flight Log")
    lines.append("")
    lines.append("| Date | Location | Duration | Altitude |")
    lines.append("| --- | --- | --- | --- |")
    lines.extend(rows)
    lines.append("")
    return "\n".join(lines)
