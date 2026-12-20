import sqlite3
from datetime import datetime
from typing import Optional, Dict, Any

DB_PATH = 'api_cache.db'


def init_db() -> None:
    """Initialize the SQLite database and create tables if they do not exist."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS api_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT UNIQUE NOT NULL,
                data TEXT NOT NULL,
                fetched_at TEXT NOT NULL
            )
        ''')
        conn.commit()


def store_api_data(url: str, data: dict) -> None:
    """Store API data in the database with the current timestamp."""
    import json
    fetched_at = datetime.utcnow().isoformat() + 'Z'
    data_json = json.dumps(data)
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO api_data (url, data, fetched_at)
            VALUES (?, ?, ?)
            ON CONFLICT(url) DO UPDATE SET
                data=excluded.data,
                fetched_at=excluded.fetched_at
        ''', (url, data_json, fetched_at))
        conn.commit()


def retrieve_api_data(url: str) -> Optional[Dict[str, Any]]:
    """Retrieve cached API data for the given URL, or None if not found."""
    import json
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT data FROM api_data WHERE url = ?', (url,))
        row = cursor.fetchone()
        if row is None:
            return None
        data_json = row[0]
        return json.loads(data_json)
