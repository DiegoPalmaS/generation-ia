def validate_city_name(raw_city: str) -> str:
    city = raw_city.strip()
    if not city:
        raise ValueError("Debes ingresar una ciudad.")
    if len(city) < 2:
        raise ValueError("El nombre de la ciudad es demasiado corto.")
    return city


def validate_city_names(raw_cities: str) -> list[str]:
    parts = [part.strip() for part in raw_cities.split(",")]
    cities = [part for part in parts if part]

    if not cities:
        raise ValueError("Debes ingresar al menos una ciudad.")

    return [validate_city_name(city) for city in cities]
