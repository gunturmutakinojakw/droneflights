# === Stage 75: Тесты запросов ===
# Project: DroneFlights
from datetime import date


def filter_by_location(flights, location):
    return [f for f in flights if f["location"] == location]


def filter_by_min_duration(flights, minutes):
    return [f for f in flights if f["duration"] >= minutes]


def filter_by_date_range(flights, start, end):
    return [f for f in flights if start <= f["date"] <= end]


def filter_by_battery(flights, battery_id):
    return [f for f in flights if f["battery_id"] == battery_id]


def sort_by_duration(flights, ascending=True):
    return sorted(flights, key=lambda f: f["duration"], reverse=not ascending)


def sort_by_date(flights, ascending=True):
    return sorted(flights, key=lambda f: f["date"], reverse=not ascending)


def sort_by_height(flights, ascending=True):
    return sorted(flights, key=lambda f: f["altitude"], reverse=not ascending)


def search_by_location(flights, query):
    return [f for f in flights if query in f["location"].lower()]


def search_by_battery(flights, query):
    return [f for f in flights if query in f["battery_id"].lower()]


def search_by_date(flights, query):
    return [f for f in flights if query in f["date"]]


def combined_search(flights, location=None, battery_id=None, start=None, end=None):
    result = flights
    if location is not None:
        result = filter_by_location(result, location)
    if battery_id is not None:
        result = filter_by_battery(result, battery_id)
    if start is not None:
        result = filter_by_date_range(result, start, end)
    return result
