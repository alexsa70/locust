import os
from pathlib import Path
from configparser import ConfigParser
from dotenv import load_dotenv
import logging

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_EMAIL = os.getenv("API_EMAIL")
API_PASSWORD = os.getenv("API_PASSWORD")
DEVICE_IMEI = os.getenv("IMEI")

config = ConfigParser()
config.read(BASE_DIR / "config.ini")

TELEMETRY_WEIGHT = config.getint("tasks", "telemetry_weight", fallback=3)
CAMERA_WEIGHT = config.getint("tasks", "camera_weight", fallback=3)
GPS_WEIGHT = config.getint("tasks", "gps_weight", fallback=3)
AUDIT_WEIGHT = config.getint("tasks", "audit_weight", fallback=1)
MAX_REQUESTS = config.getint("stop", "max_requests", fallback=100)

AUDIT_START = config.get("audit", "start", fallback="2025-01-01T00:00:00.000Z")
AUDIT_END = config.get("audit", "end", fallback="2026-01-01T00:00:00.000Z")
AUDIT_LIMIT = config.getint("audit", "limit", fallback=100)

GPS_START = config.get("gps", "start", fallback="2026-01-01T00:00:00Z")
GPS_END = config.get("gps", "end", fallback="2026-12-31T23:59:59Z")

logger = logging.getLogger(__name__)

__all__ = [
    "API_EMAIL",
    "API_PASSWORD",
    "DEVICE_IMEI",
    "TELEMETRY_WEIGHT",
    "CAMERA_WEIGHT",
    "GPS_WEIGHT",
    "AUDIT_WEIGHT",
    "MAX_REQUESTS",
    "AUDIT_START",
    "AUDIT_END",
    "AUDIT_LIMIT",
    "GPS_START",
    "GPS_END",
    "logger",
]
