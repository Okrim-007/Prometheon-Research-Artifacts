import sqlite3
from datetime import datetime

DB_PATH = "cache.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS api_cache (
            id INTEGER PRIMARY KEY,
            data TEXT NOT NULL,
            fetched_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def store_api_data(data):
    """Store API data as JSON string with current timestamp."""
    import json
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    fetched_at = datetime.utcnow().isoformat()
    json_data = json.dumps(data)
    c.execute('DELETE FROM api_cache')  # Clear old cache
    c.execute('INSERT INTO api_cache (data, fetched_at) VALUES (?, ?)', (json_data, fetched_at))
    conn.commit()
    conn.close()


def retrieve_api_data():
    """Retrieve cached API data if available, else None."""
    import json
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT data, fetched_at FROM api_cache ORDER BY id DESC LIMIT 1')
    row = c.fetchone()
    conn.close()
    if row is None:
        return None
    data_json, fetched_at = row
    try:
        data = json.loads(data_json)
    except Exception:
        return None
    return data
