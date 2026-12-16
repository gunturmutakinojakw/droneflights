# === Stage 78: Проверки на случайных данных ===
# Project: DroneFlights
import random


def generate_random_flight(seed_value):
    random.seed(seed_value)
    location = random.choice(
        ["Central Park", "Riverside", "Airport", "Beach", "Mountain"]
    )
    duration = random.randint(5, 30)
    altitude = round(random.uniform(5.0, 120.0), 1)
    date = random.randint(1, 28)
    return {
        "location": location,
        "duration": duration,
        "altitude": altitude,
        "date": date,
    }


def generate_random_battery(seed_value):
    random.seed(seed_value)
    capacity = round(random.uniform(1000.0, 6000.0), 1)
    current = round(random.uniform(0.0, capacity), 1)
    charge_level = round((current / capacity) * 100.0, 1)
    return {
        "capacity": capacity,
        "current": current,
        "charge_level": charge_level,
    }


def assert_valid_flight(flight):
    assert flight["location"], "Flight location must not be empty"
    assert isinstance(flight["duration"], int) and flight["duration"] > 0, (
        "Duration must be a positive integer"
    )
    assert 0.0 <= flight["altitude"] <= 500.0, "Altitude must be between 0 and 500"
    assert 1 <= flight["date"] <= 31, "Date must be between 1 and 31"


def assert_valid_battery(battery):
    assert battery["capacity"] > 0, "Battery capacity must be positive"
    assert 0.0 <= battery["current"] <= battery["capacity"], (
        "Current charge must not exceed capacity"
    )
    assert 0.0 <= battery["charge_level"] <= 100.0, "Charge level must be 0-100"


if __name__ == "__main__":
    seeds = [0, 1, 42, 100, 2024]
    for seed in seeds:
        flight = generate_random_flight(seed)
        assert_valid_flight(flight)
        print(f"Flight {seed}: {flight}")
        battery = generate_random_battery(seed)
        assert_valid_battery(battery)
        print(f"Battery {seed}: {battery}")
