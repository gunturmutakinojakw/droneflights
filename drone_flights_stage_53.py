# === Stage 53: Настройки из окружения ===
# Project: DroneFlights
import os
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


PROJECT_ENV_PREFIX = "DRONEFLIGHTS_"


@dataclass
class FlightConfig:
    max_flight_time: float = 20.0
    max_altitude: float = 120.0
    min_battery_percent: int = 20
    auto_save: bool = True
    log_format: str = "json"

    @classmethod
    def from_env(cls, prefix: str = PROJECT_ENV_PREFIX) -> "FlightConfig":
        defaults = {
            "max_flight_time": 20.0,
            "max_altitude": 120.0,
            "min_battery_percent": 20,
            "auto_save": True,
            "log_format": "json",
        }
        raw: Dict[str, Any] = {}
        for key, value in defaults.items():
            env_key = f"{prefix}{key.upper()}"
            env_value = os.environ.get(env_key)
            raw[key] = _coerce_value(key, env_value, value)
        return cls(**raw)


def _coerce_value(key: str, env_value: Optional[str], default: Any) -> Any:
    if env_value is None:
        return default
    return _parse_value(key, env_value, default)


def _parse_value(key: str, value: str, default: Any) -> Any:
    stripped = value.strip()
    if stripped.lower() in ("true", "false"):
        return stripped.lower() == "true"
    if default is None or isinstance(default, bool):
        return stripped
    try:
        return int(stripped)
    except ValueError:
        pass
    try:
        return float(stripped)
    except ValueError:
        pass
    return stripped


@dataclass
class LocationConfig:
    name: str = "default"
    max_altitude: float = 120.0
    no_fly_zones: List[str] = field(default_factory=list)

    @classmethod
    def from_env(cls, prefix: str = PROJECT_ENV_PREFIX) -> "LocationConfig":
        name = os.environ.get(f"{prefix}LOCATION_NAME", "default")
        max_altitude = _coerce_value(
            "max_altitude", os.environ.get(f"{prefix}LOCATION_MAX_ALTITUDE"), 120.0
        )
        no_fly_zones_raw = os.environ.get(f"{prefix}NO_FLY_ZONES", "")
        no_fly_zones = [
            zone.strip()
            for zone in no_fly_zones_raw.split(",")
            if zone.strip()
        ]
        return cls(name=name, max_altitude=max_altitude, no_fly_zones=no_fly_zones)
