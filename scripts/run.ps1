param(
    [string]$City
)

if (-not (Test-Path ".venv")) {
    Write-Host "No se encontro .venv. Crea uno e instala dependencias primero."
    exit 1
}

if ($City) {
    $City | .\.venv\Scripts\python -m src.main
} else {
    .\.venv\Scripts\python -m src.main
}
