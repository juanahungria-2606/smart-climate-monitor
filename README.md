# Smart Climate Monitor
Sistema web de monitoreo de temperatura y humedad con sensor virtual, API REST y persistencia SQLite.

> **Alcance honesto:** este prototipo genera datos sintéticos. No hay conexión física con Raspberry Pi, Grove Pi+ ni sensores. La capa `sensor_simulator.py` permite demostrar el flujo de adquisición y puede sustituirse por un adaptador de hardware posteriormente.

## Requisitos
- Python 3.10 o superior
- Navegador web

## Instalación (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Abre http://127.0.0.1:5000

Si PowerShell bloquea la activación, ejecuta directamente:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## API
- `GET /api/measurements?limit=50` — historial
- `GET /api/measurements/latest` — última lectura
- `POST /api/measurements` — genera una lectura simulada si el JSON está vacío; también acepta `{"temperature": 23.5, "humidity": 50}`
- `GET /api/statistics` — estadísticas agregadas

Ejemplo:
```bash
curl -X POST http://127.0.0.1:5000/api/measurements -H "Content-Type: application/json" -d "{}"
```

## Pruebas
```bash
pytest -q
```

## Arquitectura
Sensor virtual → Flask (servicios/API) → SQLite → navegador (HTML/CSS/JS + Chart.js).

## Esquema de datos
`measurements(id, temperature, humidity, measured_at, source)`

## Extensión a hardware
Sustituir `generate_reading()` por un adaptador que lea el sensor conectado a Raspberry Pi/Grove Pi+, manteniendo el contrato `{temperature, humidity, source}`. Ver `docs/architecture.md`.
