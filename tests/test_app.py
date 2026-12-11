import os
import tempfile
import pytest
import database

@pytest.fixture()
def client(monkeypatch):
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    monkeypatch.setattr(database, "DB_PATH", __import__("pathlib").Path(path))
    database.init_db()
    from app import app
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    os.unlink(path)

def test_create_simulated_measurement(client):
    response = client.post("/api/measurements", json={})
    assert response.status_code == 201
    assert response.json["source"] == "simulated"

def test_reject_invalid_temperature(client):
    response = client.post("/api/measurements", json={"temperature": 120, "humidity": 50})
    assert response.status_code == 400

def test_persist_and_list(client):
    client.post("/api/measurements", json={"temperature": 22.5, "humidity": 48})
    response = client.get("/api/measurements")
    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]["temperature"] == 22.5

def test_latest_and_statistics(client):
    client.post("/api/measurements", json={"temperature": 24, "humidity": 60})
    assert client.get("/api/measurements/latest").json["humidity"] == 60
    assert client.get("/api/statistics").json["count"] == 1
