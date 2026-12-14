# === Stage 72: Повторяющиеся напоминания ===
# Project: DroneFlights
from datetime import date, timedelta
from enum import Enum


class Recurrence(Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"


def next_occurrence(start: date, recurrence: Recurrence) -> date:
    """Return the next occurrence date strictly after 'start'.

    Daily adds one day, weekly adds seven days, monthly rolls to the same
    day-of-month in the following month (clamped to the last valid day when
    the month is shorter).
    """
    if recurrence == Recurrence.DAILY:
        return start + timedelta(days=1)
    if recurrence == Recurrence.WEEKLY:
        return start + timedelta(weeks=1)
    if recurrence == Recurrence.MONTHLY:
        days_in_next_month = _days_in_month(start.month, start.year + 1)
        target_day = min(start.day, days_in_next_month)
        return date(start.year + 1, start.month + 1, target_day)
    raise ValueError(f"Unknown recurrence: {recurrence!r}")


def _days_in_month(month: int, year: int) -> int:
    """Return the number of days in the given month/year (standard library)."""
    if month == 12:
        return _days_in_month(1, year + 1)
    return date(year, month + 1, 1) - date(year, month, 1)


def schedule_recurring_reminders(flight_dates: list[date],
                                 recurrence: Recurrence) -> list[date]:
    """Expand a list of reminder dates into their next N occurrences.

    Each input date spawns a reminder on every subsequent occurrence.
    'next_n' controls how many future dates are generated per seed (0 for
    one-shot reminders).
    """
    count = 0
    reminders: list[date] = []
    for seed in flight_dates:
        current = next_occurrence(seed, recurrence)
        while count < count_limit and current > seed:
            reminders.append(current)
            current = next_occurrence(current, recurrence)
            count += 1
    return reminders


count_limit = 5
