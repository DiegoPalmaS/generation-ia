import unittest

from src.utils.validators import validate_city_name, validate_city_names


class TestValidators(unittest.TestCase):
    def test_validate_city_name_ok(self) -> None:
        self.assertEqual(validate_city_name("  Madrid  "), "Madrid")

    def test_validate_city_name_empty(self) -> None:
        with self.assertRaises(ValueError):
            validate_city_name("   ")

    def test_validate_city_name_too_short(self) -> None:
        with self.assertRaises(ValueError):
            validate_city_name("A")

    def test_validate_city_names_ok(self) -> None:
        self.assertEqual(validate_city_names("Madrid, Lima, Bogota"), ["Madrid", "Lima", "Bogota"])

    def test_validate_city_names_ignores_empty_items(self) -> None:
        self.assertEqual(validate_city_names("Madrid, ,  Lima  ,"), ["Madrid", "Lima"])

    def test_validate_city_names_empty(self) -> None:
        with self.assertRaises(ValueError):
            validate_city_names("  ,   ")


if __name__ == "__main__":
    unittest.main()
