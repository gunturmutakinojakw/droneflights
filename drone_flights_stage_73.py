# === Stage 73: Ближайшая неделя ===
# Project: DroneFlights
from datetime import date, timedelta, datetime


class WeekSchedule:
    """Group drone flights into a 7-day plan by calendar day."""

    def __init__(self, flights):
        self.flights = list(flights)

    def group_by_day(self):
        days = {}
        for flight in sorted(self.flights, key=self._flight_date):
            key = self._flight_date(flight)
            bucket = days.setdefault(key, [])
            bucket.append(flight)
        return days

    def summary(self):
        grouped = self.group_by_day()
        plan = {}
        for day, flights in grouped.items():
            total_battery = sum(getattr(f, "battery", 0) for f in flights)
            total_duration = sum(getattr(f, "duration", 0) for f in flights)
            plan[day] = {
                "flights": len(flights),
                "battery": total_battery,
                "duration": total_duration,
            }
        return plan

    @staticmethod
    def _flight_date(flight):
        value = getattr(flight, "date", None)
        if isinstance(value, datetime):
            return value.date()
        return value
