# === Stage 88: Версия и список изменений ===
# Project: DroneFlights
VERSION = "0.1.0"

CHANGELOG = [
    ("0.1.0", "Initial release: DroneFlights flight journal module."),
    ("0.1.1", "Added VERSION constant and project changelog structure."),
    ("0.1.2", "Added print_changes() to display the changelog."),
]


def print_changes():
    print("DroneFlights project changes:")
    for version, description in CHANGELOG:
        print(f"  {version}: {description}")


print_changes()
