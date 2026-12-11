# Espacio Confluence: Smart Climate Monitor

## 1. Inicio
Proyecto académico para desarrollar un sistema de monitoreo ambiental con adquisición simulada, arquitectura cliente-servidor y persistencia SQLite.

## 2. Objetivo y alcance
Generar, almacenar y visualizar temperatura y humedad relativa. La entrega actual es digital y no incluye conexión física con Raspberry Pi, Grove Pi+ o sensores.

## 3. Requerimientos
Consultar `requirements.md` para RF01-RF08 y RNF01-RNF05.

## 4. Historias de usuario y mapa
- Épica E1 Adquisición: SM-01.
- Épica E2 Backend/API: SM-06.
- Épica E3 Persistencia: SM-02, SM-03.
- Épica E4 Dashboard: SM-04, SM-05.
- Épica E5 Calidad: SM-08.
- Épica E6 Integración/documentación: SM-07, SM-09.

## 5. Arquitectura
Sensor virtual → Flask REST → SQLite → navegador. Detalles y endpoints en `architecture.md`.

## 6. Plan Scrum
Se propone un equipo unipersonal con responsabilidades diferenciadas:
- Product Owner: define valor y prioriza backlog.
- Scrum Master: facilita el proceso y elimina bloqueos.
- Developer: implementa los componentes.
- QA: diseña y ejecuta pruebas.

Sprint 1 (planificado, 1 semana): simulación, arquitectura y base de datos.
Sprint 2 (planificado, 1 semana): API e interfaz.
Sprint 3 (planificado, 1 semana): pruebas, integración y documentación.
La construcción acelerada de esta entrega se realiza en dos horas; esto no equivale a la duración planificada de los Sprint.

## 7. Versiones
- V1.0 MVP: simulador, API, SQLite, dashboard y pruebas básicas.
- V1.1: mejoras de visualización, filtros y estadísticas.
- V2.0: integración con Raspberry Pi/Grove Pi+ físicos.

## 8. Riesgos
| Riesgo | Prob. | Impacto | Mitigación |
| No disponer de hardware | Alta | Medio | Simulador explícito y adaptador intercambiable |
| Tiempo limitado | Alta | Alto | Priorizar MVP y evidencias |
| Fallo de dependencias | Media | Alto | Entorno virtual y requirements |
| Datos simulados confundidos con reales | Media | Alto | Etiquetado persistente `source=simulated` |

## 9. Pruebas
Consultar `testing.md`; ejecutar Pytest y conservar evidencia de la salida.

## 10. Instalación y uso
Seguir instrucciones del README. Abrir el dashboard local y generar mediciones con el botón.

## 11. Limitaciones y trabajo futuro
No se valida exactitud metrológica ni calibración. La lectura es sintética. El siguiente incremento debe incorporar hardware real y pruebas de integración física.
