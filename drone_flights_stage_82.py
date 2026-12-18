# === Stage 82: Генератор демо-данных ===
# Project: DroneFlights
import random
import datetime


def _airport_code(seed):
    random.seed(seed)
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(random.choice(letters) for _ in range(3))


def _battery_id(seed):
    random.seed(seed)
    letters = "BCDEFGH"
    return "".join(random.choice(letters) for _ in range(4))


def _flight_id(seed, index):
    random.seed(seed)
    letters = "FL" + _airport_code(seed)
    return f"{letters}{index:05d}"


def _flight_duration(seed):
    random.seed(seed)
    minutes = random.randint(15, 180)
    hours, remainder = divmod(minutes, 60)
    return f"{hours}h{remainder}m"


def _flight_height(seed):
    random.seed(seed)
    meters = random.randint(10, 120)
    return f"{meters}m"


def _flight_date(seed, index):
    random.seed(seed)
    start = datetime.date(2024, 1, 1)
    delta = datetime.timedelta(days=random.randint(0, 364))
    return (start + delta).isoformat()


def generate_flights(count, seed):
    flights = []
    for index in range(count):
        flights.append({
            "flight_id": _flight_id(seed, index),
            "airport": _airport_code(seed),
            "duration": _flight_duration(seed),
            "height": _flight_height(seed),
            "date": _flight_date(seed, index),
        })
    return flights


def generate_batteries(count, seed):
    batteries = []
    for index in range(count):
        random.seed(seed)
        batteries.append({
            "battery_id": _battery_id(seed + index),
            "capacity_mah": random.randint(1500, 5000),
            "charge_percent": random.randint(5, 100),
            "cycles": random.randint(0, 300),
        })
    return batteries
