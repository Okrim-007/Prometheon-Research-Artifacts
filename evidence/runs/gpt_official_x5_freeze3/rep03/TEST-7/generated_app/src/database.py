import sqlite3
import json
from typing import List, Optional

DB_PATH = "cache.db"


def init_db() -> None:
    """Initialize the SQLite database and create tables if not exist."""
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS api_data (
                id INTEGER PRIMARY KEY,
                data TEXT NOT NULL
            )
        """)
        conn.commit()


def store_api_data(data: List[dict]) -> None:
    """Store API data into the database, replacing any existing data."""
    serialized = json.dumps(data)
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM api_data")
        c.execute("INSERT INTO api_data (data) VALUES (?)", (serialized,))
        conn.commit()


def retrieve_api_data() -> Optional[List[dict]]:
    """Retrieve cached API data from the database, or None if no data."""
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT data FROM api_data LIMIT 1")
        row = c.fetchone()
        if row is None:
            return None
        return json.loads(row[0])
