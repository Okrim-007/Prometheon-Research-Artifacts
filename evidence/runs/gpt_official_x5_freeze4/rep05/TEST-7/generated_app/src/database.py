import sqlite3
from datetime import datetime, timedelta

DB_PATH = 'api_cache.db'


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS api_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                fetched_at TEXT NOT NULL
            )
        ''')
        conn.commit()
    finally:
        conn.close()


def store_api_data(data: dict) -> None:
    import json
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        fetched_at = datetime.utcnow().isoformat()
        c.execute('INSERT INTO api_data (data, fetched_at) VALUES (?, ?)', (json.dumps(data), fetched_at))
        conn.commit()
    finally:
        conn.close()


def get_cached_data(max_age_minutes: int = 10) -> dict | None:
    import json
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        c.execute('SELECT data, fetched_at FROM api_data ORDER BY fetched_at DESC LIMIT 1')
        row = c.fetchone()
        if row is None:
            return None
        data_json, fetched_at_str = row
        fetched_at = datetime.fromisoformat(fetched_at_str)
        if datetime.utcnow() - fetched_at > timedelta(minutes=max_age_minutes):
            return None
        return json.loads(data_json)
    finally:
        conn.close()
