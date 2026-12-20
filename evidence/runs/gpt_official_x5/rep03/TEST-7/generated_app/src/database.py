import sqlite3
from datetime import datetime, timezone

DB_PATH = "cache.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS api_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fetched_at TEXT NOT NULL,
            data TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def store_api_data(data_json_str: str):
    """Store API data JSON string with current timestamp."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    fetched_at = datetime.now(timezone.utc).isoformat()
    c.execute('INSERT INTO api_data (fetched_at, data) VALUES (?, ?)', (fetched_at, data_json_str))
    conn.commit()
    conn.close()


def get_cached_data():
    """Retrieve the most recent cached API data as JSON string or None if no cache."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT data FROM api_data ORDER BY fetched_at DESC LIMIT 1')
    row = c.fetchone()
    conn.close()
    if row:
        return row[0]
    return None
