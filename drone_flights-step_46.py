# === Stage 46: Восстановление из копии ===
# Project: DroneFlights
import json
import os
import shutil
from datetime import datetime


BACKUP_FILE = "droneflights_backup.json"


class BackupError(Exception):
    pass


class BackupManager:

    def __init__(self, backup_path=BACKUP_FILE):
        self.backup_path = backup_path

    def create_backup(self, data):
        try:
            with open(self.backup_path, "w", encoding="utf-8") as fh:
                json.dump(data, fh, indent=2, ensure_ascii=False)
        except OSError as err:
            raise BackupError(f"cannot write backup file: {err}")

    def restore(self, source_path):
        return self._load_and_validate(source_path)

    def _load_and_validate(self, source_path):
        if not os.path.isfile(source_path):
            raise BackupError(f"backup file not found: {source_path}")

        try:
            with open(source_path, "r", encoding="utf-8") as fh:
                loaded = json.load(fh)
        except (OSError, ValueError) as err:
            raise BackupError(f"cannot read backup file: {err}")

        if not isinstance(loaded, dict):
            raise BackupError("backup structure is invalid: expected a JSON object")

        if "flights" not in loaded:
            raise BackupError("backup structure is missing the 'flights' section")

        flights = loaded["flights"]
        if not isinstance(flights, list):
            raise BackupError("backup 'flights' section must be a list")

        for index, flight in enumerate(flights):
            if not isinstance(flight, dict):
                raise BackupError(f"flight at index {index} is not an object")
            required_fields = ("place", "duration", "height", "date")
            missing = [field for field in required_fields if field not in flight]
            if missing:
                raise BackupError(
                    f"flight at index {index} is missing fields: {', '.join(missing)}"
                )

        return loaded


def copy_backup(data, backup_path=BACKUP_FILE):
    manager = BackupManager(backup_path)
    manager.create_backup(data)
    print(f"Backup saved to {backup_path}")


def restore_backup(source_path):
    manager = BackupManager()
    restored = manager.restore(source_path)
    print(f"Backup restored: {len(restored['flights'])} flights loaded")
    return restored


def validate_backup_structure(data):
    return BackupManager().validate_structure(data)


def validate_structure(data):
    if not isinstance(data, dict):
        return False
    if "flights" not in data:
        return False
    if not isinstance(data["flights"], list):
        return False
    for index, flight in enumerate(data["flights"]):
        if not isinstance(flight, dict):
            return False
        required_fields = ("place", "duration", "height", "date")
        if any(field not in flight for field in required_fields):
            return False
    return True
