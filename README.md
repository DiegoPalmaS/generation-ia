# Aplicacion del Clima (CLI) con Open-Meteo

Aplicacion de linea de comandos en Python para consultar clima actual y pronostico diario por ciudad usando Open-Meteo.

## Resumen

- Consulta una o varias ciudades en una sola ejecucion.
- Realiza llamadas concurrentes para mejorar tiempos cuando hay varias ciudades.
- Muestra tres bloques por ciudad:
  - Clima actual.
  - Pronostico de 5 dias.
  - Resumen de los proximos 3 dias.
- No requiere API key para este caso de uso.

## Estructura

- `src/main.py`: flujo principal y concurrencia por ciudad.
- `src/services/geocoding_service.py`: geocodificacion de ciudad a coordenadas.
- `src/services/weather_service.py`: clima actual y pronostico diario.
- `src/models/weather.py`: modelos de datos (`WeatherReport`, `DailyForecast`, `CityForecastReport`).
- `src/ui/formatter.py`: formateo legible para consola.
- `src/utils/validators.py`: validacion de entrada.
- `scripts/run.ps1`: script de ejecucion en PowerShell.
- `tests/`: pruebas unitarias.

## Requisitos

- Python 3.10 o superior.
- `pip`.

## Instalacion

```powershell
Set-Location E:\Developer\generation-IA
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Nota: el archivo correcto es `requirements.txt`.

## Como Ejecutar

Ejecuta siempre desde la raiz del proyecto:

```powershell
Set-Location E:\Developer\generation-IA
.\.venv\Scripts\python.exe -m src.main
```

Alternativa con script:

```powershell
Set-Location E:\Developer\generation-IA
.\scripts\run.ps1
```

Tambien puedes pasar ciudad por parametro:

```powershell
Set-Location E:\Developer\generation-IA
.\scripts\run.ps1 -City "Santiago de Chile"
```

## Guia de Uso

1. Ingresa una ciudad o varias separadas por coma.
2. La app valida entrada.
3. Geocodifica cada ciudad.
4. Consulta en paralelo clima actual y pronostico diario.
5. Imprime resultado por ciudad.

Ejemplos de entrada:

- `Santiago de Chile`
- `Madrid, Lima, Bogota`

## Ejemplo de Salida

```text
Aplicacion del clima (Open-Meteo)
Ingresa una o varias ciudades (separadas por coma): Santiago de Chile
Consultando clima para 1 ciudad(es)...

===== Clima actual =====
Ciudad: Santiago de Chile, Chile
Coordenadas: -33.4569, -70.6483
Temperatura: 23.3 C
Viento: 14.3 km/h
Estado: Despejado (codigo 0)
Hora del dato: 2026-04-23T14:30

===== Pronostico 5 dias =====
Ciudad: Santiago de Chile, Chile
Coordenadas: -33.4569, -70.6483
2026-04-23 | Mayormente despejado | Max: 23.3 C | Min: 6.0 C | Prob. lluvia: 0%
2026-04-24 | Niebla | Max: 22.1 C | Min: 6.7 C | Prob. lluvia: 0%
2026-04-25 | Niebla | Max: 22.5 C | Min: 5.7 C | Prob. lluvia: 0%
2026-04-26 | Despejado | Max: 22.5 C | Min: 5.7 C | Prob. lluvia: 0%
2026-04-27 | Despejado | Max: 25.1 C | Min: 3.8 C | Prob. lluvia: 0%

===== Proximos 3 dias =====
Ciudad: Santiago de Chile, Chile
2026-04-23 | Mayormente despejado | Max: 23.3 C | Min: 6.0 C | Prob. lluvia: 0%
2026-04-24 | Niebla | Max: 22.1 C | Min: 6.7 C | Prob. lluvia: 0%
2026-04-25 | Niebla | Max: 22.5 C | Min: 5.7 C | Prob. lluvia: 0%
```

## Funcionalidades

- Consulta de clima actual por ciudad.
- Pronostico de 5 dias por ciudad.
- Vista resumida de los proximos 3 dias por ciudad.
- Soporte para multiples ciudades en paralelo.
- Mapeo de `weather_code` a descripcion en espanol.
- Manejo de errores por ciudad (no detiene toda la ejecucion si una falla).
- Validacion de entrada de usuario.

## Pruebas

```powershell
Set-Location E:\Developer\generation-IA
.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_*.py"
```

Estado actual: 10 pruebas unitarias en verde.

## Configuracion

Variables en `src/config.py`:

- `GEOCODING_BASE_URL`
- `FORECAST_BASE_URL`
- `DEFAULT_LANGUAGE`
- `DEFAULT_TIMEZONE`
- `TIMEOUT_SECONDS` (sobrescribible con `APP_TIMEOUT_SECONDS`)

## APIs Utilizadas

- Geocoding: `https://geocoding-api.open-meteo.com/v1/search`
- Forecast: `https://api.open-meteo.com/v1/forecast`

## Notas Importantes

- Si escribes solo `Santiago`, Open-Meteo puede resolver otra ciudad homonima.
- Para Chile, usa `Santiago de Chile`.
- No ejecutes la app desde `.venv\Scripts`; ejecuta desde la raiz del proyecto.

## Mejoras Futuras

- Agregar humedad relativa actual en la salida.
- Permitir filtrar por pais/codigo ISO desde entrada (ejemplo `Ciudad|CL`).
- Registrar respuestas y errores en archivo.
- Permitir salida JSON opcional.
- Agregar mas pruebas para errores HTTP y geocodificacion.
