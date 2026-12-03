# === Stage 49: Табличный вывод ===
# Project: DroneFlights
def truncate(text, width):
    text = str(text)
    if len(text) <= width:
        return text
    if width <= 1:
        return text[:width]
    return text[:width - 1].rstrip() + "…"


def format_flight(flight, field_widths):
    columns = [
        ("flight", truncate(flight["flight"], field_widths["flight"])),
        ("location", truncate(flight["location"], field_widths["location"])),
        ("duration", truncate(flight["duration"], field_widths["duration"])),
        ("altitude", truncate(flight["altitude"], field_widths["altitude"])),
        ("date", truncate(flight["date"], field_widths["date"])),
    ]
    return columns


def render_flight_table(flights, field_widths):
    rows = [format_flight(f, field_widths) for f in flights]
    widths = {
        key: max(len(label) for label, _ in rows) for key, label, _ in zip(["flight", "location", "duration", "altitude", "date"], *rows, strict=False)
    }
    widths = {key: max(widths[key], len(label)) for key, label in widths.items()}
    header = ("FLIGHT", "LOCATION", "DURATION", "ALTITUDE", "DATE")
    header_cells = [truncate(h, widths[h]) for h in header]
    lines = []
    lines.append("  ".join(header_cells).ljust(sum(widths.values())))
    lines.append("  ".join("-" * w for w in widths.values()))
    for row in rows:
        cells = [truncate(value, widths[key]) for key, value in row]
        lines.append("  ".join(cells).ljust(sum(widths.values())))
    return "\n".join(lines)


def print_flights_table(flights, field_widths=None):
    if field_widths is None:
        field_widths = {
            "flight": 8,
            "location": 20,
            "duration": 10,
            "altitude": 8,
            "date": 10,
        }
    print(render_flight_table(flights, field_widths))
