# === Stage 54: Журнал действий ===
# Project: DroneFlights
import logging
import logging.handlers
from pathlib import Path


def configure_flight_logger(name: str, log_dir: str | None = None,
                           level: int = logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.handlers.clear()

    if log_dir:
        log_path = Path(log_dir)
        log_path.mkdir(parents=True, exist_ok=True)
        file_handler = logging.handlers.RotatingFileHandler(
            log_path / f"{name}.log",
            maxBytes=1_048_576,
            backupCount=3,
            encoding="utf-8",
        )
        file_handler.setFormatter(
            logging.Formatter(
                "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
            )
        )
        logger.addHandler(file_handler)
    else:
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(
            logging.Formatter("%(levelname)-8s | %(message)s")
        )
        logger.addHandler(stream_handler)

    logger.propagate = False
    return logger


def emit_flight_event(logger: logging.Logger, message: str,
                      level: int = logging.INFO) -> None:
    getattr(logger, level.lower())(message)


def build_default_config(log_dir: str | None = None) -> dict:
    return {
        "name": "droneflights",
        "log_dir": log_dir,
        "level": logging.INFO,
    }
