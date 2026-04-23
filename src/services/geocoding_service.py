from typing import Tuple

import requests

from src.config import DEFAULT_LANGUAGE, GEOCODING_BASE_URL, TIMEOUT_SECONDS


class GeocodingError(Exception):
    pass


def get_coordinates(city: str) -> Tuple[float, float, str, str]:
    params = {
        "name": city,
        "count": 1,
        "language": DEFAULT_LANGUAGE,
        "format": "json",
    }

    response = requests.get(GEOCODING_BASE_URL, params=params, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()

    payload = response.json()
    results = payload.get("results") or []

    if not results:
        raise GeocodingError(f"No se encontraron resultados para '{city}'.")

    first = results[0]
    latitude = first["latitude"]
    longitude = first["longitude"]
    city_name = first.get("name", city)
    country = first.get("country", "Desconocido")
    return latitude, longitude, city_name, country
