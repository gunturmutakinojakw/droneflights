# === Stage 43: Сохранение в файл ===
# Project: DroneFlights
import json
import os
import tempfile


class FlightJournalStorage:
    def __init__(self, path):
        self.path = path

    def load(self):
        if not os.path.exists(self.path):
            return {"flights": [], "batteries": []}
        with open(self.path, "r", encoding="utf-8") as handle:
            return json.load(handle)

    def save(self, state):
        directory = os.path.dirname(os.path.abspath(self.path))
        filename = os.path.basename(self.path)
        file_handle = None
        try:
            file_descriptor, temp_path = tempfile.mkstemp(
                prefix=".droneflights-", suffix=".tmp", dir=directory
            )
            file_handle = open(file_descriptor, "w", encoding="utf-8")
            json.dump(state, file_handle, ensure_ascii=False, indent=2)
            file_handle.flush()
            os.fsync(file_handle.fileno())
            os.replace(temp_path, self.path)
        except OSError:
            if file_handle is not None:
                file_handle.close()
            if os.path.exists(temp_path):
                os.remove(temp_path)
            raise
        else:
            if file_handle is not None:
                file_handle.close()
