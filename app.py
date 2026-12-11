from flask import Flask, jsonify, request, render_template
from database import init_db, insert_measurement, get_measurements, get_latest, get_statistics
from sensor_simulator import generate_reading

app = Flask(__name__)
init_db()

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/measurements")
def measurements():
    limit = request.args.get("limit", default=50, type=int)
    limit = max(1, min(limit, 500))
    return jsonify(get_measurements(limit))

@app.get("/api/measurements/latest")
def latest():
    row = get_latest()
    return jsonify(row or {})

@app.post("/api/measurements")
def create_measurement():
    payload = request.get_json(silent=True) or {}
    if "temperature" in payload and "humidity" in payload:
        try:
            temperature = float(payload["temperature"])
            humidity = float(payload["humidity"])
        except (TypeError, ValueError):
            return jsonify({"error": "temperature y humidity deben ser numéricos"}), 400
        if not (-40 <= temperature <= 85):
            return jsonify({"error": "temperatura fuera del rango permitido (-40 a 85 °C)"}), 400
        if not (0 <= humidity <= 100):
            return jsonify({"error": "humedad fuera del rango permitido (0 a 100 %)"}), 400
        reading = {"temperature": temperature, "humidity": humidity, "source": "simulated"}
    else:
        reading = generate_reading()
    row_id = insert_measurement(reading["temperature"], reading["humidity"], reading["source"])
    return jsonify({"id": row_id, **reading}), 201

@app.get("/api/statistics")
def statistics():
    return jsonify(get_statistics())

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
