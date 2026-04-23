from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

from src.services.geocoding_service import GeocodingError, get_coordinates
from src.services.weather_service import WeatherServiceError, get_current_weather, get_five_day_forecast
from src.ui.formatter import format_five_day_forecast, format_next_three_days, format_weather_report
from src.utils.validators import validate_city_names


def _fetch_weather_for_city(city: str):
    latitude, longitude, resolved_city, country = get_coordinates(city)
    current_report = get_current_weather(latitude, longitude, resolved_city, country)
    forecast_report = get_five_day_forecast(latitude, longitude, resolved_city, country)
    return current_report, forecast_report


def run() -> None:
    print("Aplicacion del clima (Open-Meteo)")
    city_input = input("Ingresa una o varias ciudades (separadas por coma): ")

    try:
        cities = validate_city_names(city_input)
    except ValueError as exc:
        print(f"Error de validacion: {exc}")
        return

    print(f"Consultando clima para {len(cities)} ciudad(es)...")

    reports_by_city = {}
    errors_by_city = {}
    max_workers = min(5, len(cities))

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(_fetch_weather_for_city, city): city for city in cities}

        for future in as_completed(futures):
            city = futures[future]
            try:
                reports_by_city[city] = future.result()
            except GeocodingError as exc:
                errors_by_city[city] = f"Error de geocodificacion: {exc}"
            except WeatherServiceError as exc:
                errors_by_city[city] = f"Error de clima: {exc}"
            except requests.RequestException as exc:
                errors_by_city[city] = f"Error de red/API: {exc}"

    for city in cities:
        reports = reports_by_city.get(city)
        if reports:
            current_report, forecast_report = reports
            print(format_weather_report(current_report))
            print(format_five_day_forecast(forecast_report))
            print(format_next_three_days(forecast_report))
            continue

        error = errors_by_city.get(city, "Error desconocido.")
        print(f"\nCiudad solicitada: {city}\n{error}")


if __name__ == "__main__":
    run()
