from src.models.weather import CityForecastReport, DailyForecast, WeatherReport

WEATHER_CODE_MAP = {
    0: "Despejado",
    1: "Mayormente despejado",
    2: "Parcialmente nublado",
    3: "Nublado",
    45: "Niebla",
    48: "Niebla con escarcha",
    51: "Llovizna ligera",
    53: "Llovizna moderada",
    55: "Llovizna intensa",
    61: "Lluvia ligera",
    63: "Lluvia moderada",
    65: "Lluvia intensa",
    71: "Nevada ligera",
    73: "Nevada moderada",
    75: "Nevada intensa",
    80: "Chubascos ligeros",
    81: "Chubascos moderados",
    82: "Chubascos violentos",
    95: "Tormenta",
}


def format_weather_report(report: WeatherReport) -> str:
    weather_desc = WEATHER_CODE_MAP.get(report.weather_code, "Condicion desconocida")
    return (
        "\n"
        "===== Clima actual =====\n"
        f"Ciudad: {report.city}, {report.country}\n"
        f"Coordenadas: {report.latitude:.4f}, {report.longitude:.4f}\n"
        f"Temperatura: {report.temperature_c} C\n"
        f"Viento: {report.wind_speed_kmh} km/h\n"
        f"Estado: {weather_desc} (codigo {report.weather_code})\n"
        f"Hora del dato: {report.time}\n"
    )


def _format_forecast_day(day: DailyForecast) -> str:
    weather_desc = WEATHER_CODE_MAP.get(day.weather_code, "Condicion desconocida")
    return (
        f"{day.date} | {weather_desc} | "
        f"Max: {day.temp_max_c} C | Min: {day.temp_min_c} C | "
        f"Prob. lluvia: {day.precipitation_prob_max}%"
    )


def format_five_day_forecast(report: CityForecastReport) -> str:
    lines = [
        "",
        "===== Pronostico 5 dias =====",
        f"Ciudad: {report.city}, {report.country}",
        f"Coordenadas: {report.latitude:.4f}, {report.longitude:.4f}",
    ]

    for day in report.days:
        lines.append(_format_forecast_day(day))

    lines.append("")
    return "\n".join(lines)


def format_next_three_days(report: CityForecastReport) -> str:
    lines = ["", "===== Proximos 3 dias =====", f"Ciudad: {report.city}, {report.country}"]

    for day in report.days[:3]:
        lines.append(_format_forecast_day(day))

    lines.append("")
    return "\n".join(lines)
