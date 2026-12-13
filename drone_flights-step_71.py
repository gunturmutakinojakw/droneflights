# === Stage 71: Напоминания ===
# Project: DroneFlights
from datetime import date


def add_reminder(flight, reminder_date):
    flight.reminder_date = reminder_date
    return flight


def list_overdue_reminders(flights, today=None):
    if today is None:
        today = date.today()
    overdue = []
    for flight in flights:
        reminder = getattr(flight, "reminder_date", None)
        if reminder is not None and reminder < today:
            overdue.append(flight)
    return overdue


def format_overdue(flight, today):
    days_left = (today - flight.reminder_date).days
    return (
        f"  - {flight.location} | {flight.duration} min "
        f"@ {flight.altitude} m | reminder {flight.reminder_date.isoformat()} "
        f"({days_left} days overdue)"
    )
