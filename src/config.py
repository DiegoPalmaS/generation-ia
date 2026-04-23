import os

GEOCODING_BASE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_BASE_URL = "https://api.open-meteo.com/v1/forecast"
DEFAULT_LANGUAGE = "es"
DEFAULT_TIMEZONE = "auto"
TIMEOUT_SECONDS = int(os.getenv("APP_TIMEOUT_SECONDS", "10"))
