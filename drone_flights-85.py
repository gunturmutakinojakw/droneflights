# === Stage 85: Вспомогательные функции ===
# Project: DroneFlights
def format_flight(flight):
    return (
        f"Flight {flight['id']}: "
        f"location={flight['location']}, "
        f"duration={flight['duration']}min, "
        f"altitude={flight['altitude']}m, "
        f"date={flight['date']}"
    )


def flight_summary(flight):
    return {
        "id": flight["id"],
        "location": flight["location"],
        "duration": flight["duration"],
        "altitude": flight["altitude"],
        "date": flight["date"],
    }


def validate_flight(flight):
    required = ("id", "location", "duration", "altitude", "date")
    missing = [key for key in required if key not in flight]
    if missing:
        raise ValueError(f"Flight is missing fields: {', '.join(missing)}")
    if flight["duration"] <= 0:
        raise ValueError("Flight duration must be positive")
    if flight["altitude"] < 0:
        raise ValueError("Flight altitude must be non-negative")
    return True


def format_battery(battery):
    return (
        f"Battery {battery['id']}: "
        f"charge={battery['charge']}%, "
        f"capacity={battery['capacity']}mAh, "
        f"health={battery['health']}%"
    )


def battery_summary(battery):
    return {
        "id": battery["id"],
        "charge": battery["charge"],
        "capacity": battery["capacity"],
        "health": battery["health"],
    }


def validate_battery(battery):
    required = ("id", "charge", "capacity", "health")
    missing = [key for key in required if key not in battery]
    if missing:
        raise ValueError(f"Battery is missing fields: {', '.join(missing)}")
    if not 0 <= battery["charge"] <= 100:
        raise ValueError("Battery charge must be between 0 and 100")
    if battery["capacity"] <= 0:
        raise ValueError("Battery capacity must be positive")
    if not 0 <= battery["health"] <= 100:
        raise ValueError("Battery health must be between 0 and 100")
    return True


def battery_charge_level(battery):
    charge = battery["charge"]
    if charge >= 80:
        return "high"
    if charge >= 20:
        return "low"
    return "critical"


def battery_status(battery):
    return {
        "id": battery["id"],
        "charge": battery["charge"],
        "level": battery_charge_level(battery),
    }


def flight_date_sort_key(flight):
    return flight["date"]


def battery_sort_key(battery):
    return (-battery["health"], battery["id"])
