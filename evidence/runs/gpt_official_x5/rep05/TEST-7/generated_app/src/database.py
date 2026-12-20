import sqlite3
from datetime import datetime
from typing import Optional, List, Dict, Any

DB_PATH = 'cache.db'


def init_db() -> None:
    """Initialize the SQLite database and create tables if they do not exist."""
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS api_cache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT UNIQUE NOT NULL,
                data TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')
        conn.commit()


def store_api_data(url: str, data: dict) -> None:
    """Store API data in the database with the current timestamp."""
    import json
    timestamp = datetime.utcnow().isoformat()
    data_json = json.dumps(data)
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('''
            INSERT INTO api_cache (url, data, timestamp) 
            VALUES (?, ?, ?)
            ON CONFLICT(url) DO UPDATE SET data=excluded.data, timestamp=excluded.timestamp
        ''', (url, data_json, timestamp))
        conn.commit()


def retrieve_api_data(url: str) -> Optional[dict]:
    """Retrieve cached API data for the given URL, or None if not found."""
    import json
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT data FROM api_cache WHERE url = ?', (url,))
        row = c.fetchone()
        if row is None:
            return None
        return json.loads(row[0])
