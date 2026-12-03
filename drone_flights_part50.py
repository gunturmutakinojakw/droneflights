# === Stage 50: Карточка записи ===
# Project: DroneFlights
from datetime import date


def render_flight_card(flight: "Flight", battery: "Battery") -> str:
    """Return a compact one-line card for a flight with its battery."""
    battery_state = "ok" if battery.capacity >= battery.threshold else "low"
    return (
        f"Flight {flight.id} at {flight.location} "
        f"on {flight.date.year}-{flight.date.month:02d}-{flight.date.day:02d} "
        f"dur={flight.duration}m alt={flight.altitude}m batt={battery_state}"
    )


class FlightCard:
    """A self-contained card rendering a single flight record."""

    def __init__(self, flight, battery):
        self.flight = flight
        self.battery = battery

    def card_line(self) -> str:
        return render_flight_card(self.flight, self.battery)

    def card_lines(self) -> list[str]:
        lines = [self.card_line()]
        if self.battery.capacity < self.battery.threshold:
            lines.append(f"  battery {self.battery.capacity}/{self.battery.capacity} low")
        return lines
