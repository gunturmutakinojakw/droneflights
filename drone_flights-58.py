# === Stage 58: Интерактивное меню ===
# Project: DroneFlights
FLIGHT_MENU = {
    "1": "show flights",
    "2": "add flight",
    "3": "list locations",
    "4": "back",
}

LOCATION_LIST = ["warehouse", "park", "rooftop", "field"]


def show_flight_menu():
    print("Drone flights")
    for key, value in FLIGHT_MENU.items():
        print(f"{key}) {value}")


def get_flight_choice():
    choice = input("Command: ").strip()
    return choice


def show_flights():
    print("No flights recorded yet.")


def add_flight():
    print("Add a flight")
    location = input("Location: ").strip()
    if location not in LOCATION_LIST:
        print("Unknown location.")
        return
    duration = input("Duration (minutes): ").strip()
    height = input("Height (m): ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()
    print(f"Flight added: {location}, {duration}, {height}, {date}")


def list_locations():
    for location in LOCATION_LIST:
        print(location)


def main():
    while True:
        show_flight_menu()
        choice = get_flight_choice()
        if choice in FLIGHT_MENU:
            command = FLIGHT_MENU[choice]
            if command == "show flights":
                show_flights()
            elif command == "add flight":
                add_flight()
            elif command == "list locations":
                list_locations()
            elif command == "back":
                break
        else:
            print("Unknown command. Try again.")


if __name__ == "__main__":
    main()
