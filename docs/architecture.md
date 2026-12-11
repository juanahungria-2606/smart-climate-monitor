# Arquitectura y componentes
## Arquitectura lógica
1. **Adquisición:** `sensor_simulator.py` produce temperatura y humedad sintéticas.
2. **Servidor:** Flask expone rutas HTTP y valida entradas.
3. **Persistencia:** `database.py` almacena mediciones en SQLite.
4. **Presentación:** navegador consume JSON y representa indicadores, historial y gráficas.

Flujo: sensor virtual → API Flask → SQLite → API Flask → dashboard web.

## Hardware propuesto y sustitución
- Raspberry Pi: computador embebido que ejecutaría el proceso de adquisición.
- Grove Pi+: interfaz de expansión para conectar módulos Grove.
- Sensor de temperatura/humedad: fuente de las dos variables.
- Estado en esta entrega: ninguno de esos componentes físicos está conectado. La adquisición se simula en software.
- Evolución: implementar un adaptador `read_sensor()` específico para la librería y el modelo de sensor instalado; conservar el contrato de salida `temperature`, `humidity`, `source`.

## API
| Método | Endpoint | Propósito |
| GET | `/api/measurements` | Consultar historial |
| GET | `/api/measurements/latest` | Última lectura |
| POST | `/api/measurements` | Crear lectura simulada o validada |
| GET | `/api/statistics` | Estadísticas agregadas |

## Base de datos
Tabla `measurements`: `id` PK, `temperature` REAL, `humidity` REAL, `measured_at` TEXT ISO-8601, `source` TEXT.
