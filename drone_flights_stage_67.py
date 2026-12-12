# === Stage 67: Пошаговый ввод ===
# Project: DroneFlights
from datetime import datetime


def prompt_flight_record():
    """Step-by-step wizard to collect a new flight record.

    Prompts the user for each field, re-asking when invalid input is
    supplied, and returns a dict describing the flight.
    """
    location = prompt_choice("location", "Where did the flight take place?")

    duration = prompt_int("duration_minutes", "How long did the flight last (minutes)?")

    altitude = prompt_float("altitude_m", "At what altitude did the flight occur (meters)?")

    flight_date = prompt_date("flight_date", "When did the flight occur (YYYY-MM-DD)?")

    return {
        "location": location,
        "duration_minutes": duration,
        "altitude_m": altitude,
        "flight_date": flight_date,
    }


def prompt_choice(field, message):
    """Ask for a location name and validate it is non-empty."""
    while True:
        try:
            value = input(message).strip()
        except (EOFError, KeyboardInterrupt):
            raise SystemExit
        if value:
            return value
        print("Location cannot be empty. Please try again.")


def prompt_int(field, message):
    """Ask for an integer number of minutes, re-asking on error."""
    while True:
        try:
            value = input(message).strip()
        except (EOFError, KeyboardInterrupt):
            raise SystemExit
        if value:
            try:
                return int(value)
            except ValueError:
                print("That is not a whole number. Please try again.")
        else:
            print("This field cannot be empty. Please try again.")


def prompt_float(field, message):
    """Ask for a floating point altitude in meters, re-asking on error."""
    while True:
        try:
            value = input(message).strip()
        except (EOFError, KeyboardInterrupt):
            raise SystemExit
        if value:
            try:
                return float(value)
            except ValueError:
                print("That is not a number. Please try again.")
        else:
            print("This field cannot be empty. Please try again.")


def prompt_date(field, message):
    """Ask for a flight date, re-asking until the format is valid."""
    while True:
        try:
            value = input(message).strip()
        except (EOFError, KeyboardInterrupt):
            raise SystemExit
        if value:
            try:
                return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
            except ValueError:
                print("Use the format YYYY-MM-DD. Please try again.")
        else:
            print("This field cannot be empty. Please try again.")


if __name__ == "__main__":
    record = prompt_flight_record()
    print("Flight recorded:", record)
