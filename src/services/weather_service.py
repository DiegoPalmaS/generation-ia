import requests

from src.config import DEFAULT_TIMEZONE, FORECAST_BASE_URL, TIMEOUT_SECONDS
from src.models.weather import CityForecastReport, DailyForecast, WeatherReport


class WeatherServiceError(Exception):
    pass


def get_current_weather(latitude: float, longitude: float, city: str, country: str) -> WeatherReport:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ["temperature_2m", "wind_speed_10m", "weather_code"],
        "timezone": DEFAULT_TIMEZONE,
    }

    response = requests.get(FORECAST_BASE_URL, params=params, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()

    payload = response.json()
    current = payload.get("current")

    if not current:
        raise WeatherServiceError("No se pudo obtener el clima actual.")

    return WeatherReport(
        city=city,
        country=country,
        latitude=latitude,
        longitude=longitude,
        temperature_c=current["temperature_2m"],
        wind_speed_kmh=current["wind_speed_10m"],
        weather_code=current["weather_code"],
        time=current["time"],
    )


def get_five_day_forecast(latitude: float, longitude: float, city: str, country: str) -> CityForecastReport:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": ["weather_code", "temperature_2m_max", "temperature_2m_min", "precipitation_probability_max"],
        "forecast_days": 5,
        "timezone": DEFAULT_TIMEZONE,
    }

    response = requests.get(FORECAST_BASE_URL, params=params, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()

    payload = response.json()
    daily = payload.get("daily")

    if not daily:
        raise WeatherServiceError("No se pudo obtener el pronostico diario.")

    times = daily.get("time") or []
    weather_codes = daily.get("weather_code") or []
    temp_max = daily.get("temperature_2m_max") or []
    temp_min = daily.get("temperature_2m_min") or []
    precip_prob = daily.get("precipitation_probability_max") or []

    if not times:
        raise WeatherServiceError("El pronostico diario no contiene fechas.")

    lengths = {len(times), len(weather_codes), len(temp_max), len(temp_min), len(precip_prob)}
    if len(lengths) != 1:
        raise WeatherServiceError("Los datos del pronostico diario estan incompletos.")

    days = []
    for idx in range(len(times)):
        days.append(
            DailyForecast(
                date=times[idx],
                temp_max_c=temp_max[idx],
                temp_min_c=temp_min[idx],
                precipitation_prob_max=precip_prob[idx],
                weather_code=weather_codes[idx],
            )
        )

    return CityForecastReport(
        city=city,
        country=country,
        latitude=latitude,
        longitude=longitude,
        days=days,
    )
