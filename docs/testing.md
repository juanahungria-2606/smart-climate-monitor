# Plan de pruebas de caja negra
| ID | Entrada/acción | Resultado esperado |
| CP01 | POST vacío a `/api/measurements` | HTTP 201, lectura simulada almacenada |
| CP02 | POST temperatura 120 °C | HTTP 400, mensaje de rango |
| CP03 | POST humedad 120 % | HTTP 400, mensaje de rango |
| CP04 | GET `/api/measurements` después de insertar | Lista incluye registro |
| CP05 | GET `/api/measurements/latest` | Devuelve última medición |
| CP06 | GET `/api/statistics` | Devuelve conteo y promedios |
| CP07 | Recargar la página | Dashboard recupera datos desde API/SQLite |

Automatización: ejecutar `pytest -q`. Registrar la salida real como evidencia; no marcar pruebas como aprobadas antes de ejecutarlas.
