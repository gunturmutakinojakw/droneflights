# === Stage 56: Проверка условий ===
# Project: DroneFlights
def evaluate_flight_conditions(location, wind_speed, wind_direction,
                              visibility, temperature):
    """Check weather and visibility against safety limits before a flight.

    Returns a tuple (approved, reasons) where reasons is a list of strings.
    An empty reasons list means the flight is approved.
    """
    reasons = []

    if temperature is not None:
        if temperature < -20:
            reasons.append("temperature too low")
        elif temperature > 50:
            reasons.append("temperature too high")

    if visibility is not None:
        if visibility < 0.5:
            reasons.append("visibility too low")

    if wind_speed is not None:
        if wind_speed > 15:
            reasons.append("wind speed too high")

    if wind_direction is not None:
        if wind_direction == 180:
            reasons.append("headwind into landing zone")

    approved = not reasons
    return approved, reasons


def plan_flight(location, wind_speed, wind_direction, visibility,
                temperature, limits):
    """Approve or reject a planned flight and log the decision."""
    approved, reasons = evaluate_flight_conditions(
        location, wind_speed, wind_direction, visibility, temperature)
    if approved:
        print(f"Flight at {location} approved")
    else:
        print(f"Flight at {location} rejected: {', '.join(reasons)}")
    return approved
