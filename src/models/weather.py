from dataclasses import dataclass


@dataclass
class WeatherReport:
    city: str
    country: str
    latitude: float
    longitude: float
    temperature_c: float
    wind_speed_kmh: float
    weather_code: int
    time: str


@dataclass
class DailyForecast:
    date: str
    temp_max_c: float
    temp_min_c: float
    precipitation_prob_max: int
    weather_code: int


@dataclass
class CityForecastReport:
    city: str
    country: str
    latitude: float
    longitude: float
    days: list[DailyForecast]
