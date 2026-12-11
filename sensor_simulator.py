import random
from datetime import datetime

# Sensor virtual: datos sintéticos, NO mediciones físicas.
_temperature = 24.0
_humidity = 55.0

def generate_reading(seed=None):
    global _temperature, _humidity
    if seed is not None:
        rng = random.Random(seed)
        temperature = round(rng.uniform(19, 30), 2)
        humidity = round(rng.uniform(35, 75), 2)
    else:
        _temperature = min(30, max(19, _temperature + random.uniform(-0.8, 0.8)))
        _humidity = min(75, max(35, _humidity + random.uniform(-2.0, 2.0)))
        temperature, humidity = round(_temperature, 2), round(_humidity, 2)
    return {"temperature": temperature, "humidity": humidity, "source": "simulated"}
