# === Stage 66: Шаблоны записей ===
# Project: DroneFlights
from typing import Any


class FlightTemplate:
    """Base class for flight creation templates.

    Holds the common fields shared by every flight and exposes a helper
    that produces a concrete flight instance from the template values.
    """

    def __init__(self, location: str, date: str, duration: float, altitude: float):
        self.location = location
        self.date = date
        self.duration = duration
        self.altitude = altitude

    def build(self, **overrides: Any) -> dict[str, Any]:
        """Return a new flight record, applying any field overrides.

        The overrides are merged on top of the template values so callers
        can tweak individual fields without rebuilding the whole template.
        """
        record = {
            "location": self.location,
            "date": self.date,
            "duration": self.duration,
            "altitude": self.altitude,
        }
        for field, value in overrides.items():
            record[field] = value
        return record


class FastFlightTemplate(FlightTemplate):
    """Template that creates flights quickly with sensible defaults.

    All fields already carry default values, so a flight can be produced
    with a single call without specifying any optional arguments.
    """

    def __init__(
        self,
        location: str = "unknown",
        date: str = "today",
        duration: float = 30.0,
        altitude: float = 120.0,
    ):
        super().__init__(location, date, duration, altitude)


if __name__ == "__main__":
    template = FastFlightTemplate()
    flight = template.build()
    print("Default flight:", flight)
    customized = template.build(location="site-A", altitude=100.0)
    print("Customized flight:", customized)
