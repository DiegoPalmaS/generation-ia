import unittest
from unittest.mock import Mock, patch

from src.services.weather_service import WeatherServiceError, get_current_weather, get_five_day_forecast


class TestWeatherService(unittest.TestCase):
    @patch("src.services.weather_service.requests.get")
    def test_get_current_weather_ok(self, mock_get: Mock) -> None:
        fake_response = Mock()
        fake_response.json.return_value = {
            "current": {
                "temperature_2m": 22.4,
                "wind_speed_10m": 13.7,
                "weather_code": 1,
                "time": "2026-04-23T12:00",
            }
        }
        fake_response.raise_for_status.return_value = None
        mock_get.return_value = fake_response

        result = get_current_weather(-34.6, -58.4, "Buenos Aires", "Argentina")

        self.assertEqual(result.city, "Buenos Aires")
        self.assertEqual(result.country, "Argentina")
        self.assertEqual(result.temperature_c, 22.4)

    @patch("src.services.weather_service.requests.get")
    def test_get_current_weather_without_current(self, mock_get: Mock) -> None:
        fake_response = Mock()
        fake_response.json.return_value = {}
        fake_response.raise_for_status.return_value = None
        mock_get.return_value = fake_response

        with self.assertRaises(WeatherServiceError):
            get_current_weather(-34.6, -58.4, "Buenos Aires", "Argentina")

    @patch("src.services.weather_service.requests.get")
    def test_get_five_day_forecast_ok(self, mock_get: Mock) -> None:
        fake_response = Mock()
        fake_response.json.return_value = {
            "daily": {
                "time": [
                    "2026-04-23",
                    "2026-04-24",
                    "2026-04-25",
                    "2026-04-26",
                    "2026-04-27",
                ],
                "weather_code": [1, 2, 3, 61, 0],
                "temperature_2m_max": [22.0, 23.0, 24.0, 20.0, 19.0],
                "temperature_2m_min": [14.0, 15.0, 16.0, 13.0, 12.0],
                "precipitation_probability_max": [10, 20, 30, 80, 5],
            }
        }
        fake_response.raise_for_status.return_value = None
        mock_get.return_value = fake_response

        result = get_five_day_forecast(-34.6, -58.4, "Buenos Aires", "Argentina")

        self.assertEqual(result.city, "Buenos Aires")
        self.assertEqual(len(result.days), 5)
        self.assertEqual(result.days[0].date, "2026-04-23")

    @patch("src.services.weather_service.requests.get")
    def test_get_five_day_forecast_without_daily(self, mock_get: Mock) -> None:
        fake_response = Mock()
        fake_response.json.return_value = {}
        fake_response.raise_for_status.return_value = None
        mock_get.return_value = fake_response

        with self.assertRaises(WeatherServiceError):
            get_five_day_forecast(-34.6, -58.4, "Buenos Aires", "Argentina")


if __name__ == "__main__":
    unittest.main()
