# Requerimientos
## Funcionales
- RF01: El sistema genera lecturas virtuales de temperatura.
- RF02: El sistema genera lecturas virtuales de humedad relativa.
- RF03: El backend valida rangos de temperatura (-40 a 85 °C) y humedad (0 a 100 %).
- RF04: El sistema registra fecha, hora y origen de cada lectura.
- RF05: El sistema almacena las lecturas en SQLite.
- RF06: El usuario consulta la última lectura y el historial.
- RF07: El dashboard muestra indicadores y gráficas.
- RF08: El usuario puede solicitar una nueva medición.

## No funcionales
- RNF01: La aplicación se ejecuta localmente en Python.
- RNF02: La API intercambia datos en JSON sobre HTTP.
- RNF03: La base de datos persiste entre reinicios.
- RNF04: El código se organiza en módulos.
- RNF05: El origen simulado se identifica explícitamente.
