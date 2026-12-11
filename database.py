import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from contextlib import contextmanager

DB_PATH = Path(__file__).with_name("climate.db")

@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_db():
    with connect() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL NOT NULL CHECK(temperature BETWEEN -40 AND 85),
            humidity REAL NOT NULL CHECK(humidity BETWEEN 0 AND 100),
            measured_at TEXT NOT NULL,
            source TEXT NOT NULL DEFAULT 'simulated'
        )
        """)

def insert_measurement(temperature, humidity, source="simulated"):
    timestamp = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    with connect() as conn:
        cur = conn.execute(
            """INSERT INTO measurements
            (temperature, humidity, measured_at, source)
            VALUES (?, ?, ?, ?)""",
            (temperature, humidity, timestamp, source)
        )
        return cur.lastrowid

def get_measurements(limit=50):
    with connect() as conn:
        rows = conn.execute(
            "SELECT * FROM measurements ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
        return [dict(r) for r in rows][::-1]

def get_latest():
    with connect() as conn:
        row = conn.execute(
            "SELECT * FROM measurements ORDER BY id DESC LIMIT 1"
        ).fetchone()
        return dict(row) if row else None

def get_statistics():
    with connect() as conn:
        row = conn.execute("""
            SELECT COUNT(*) AS count,
                   ROUND(AVG(temperature), 2) AS avg_temperature,
                   ROUND(AVG(humidity), 2) AS avg_humidity,
                   ROUND(MIN(temperature), 2) AS min_temperature,
                   ROUND(MAX(temperature), 2) AS max_temperature
            FROM measurements
        """).fetchone()
        return dict(row)
