import sqlite3
from typing import List, Dict, Any

DB_PATH = "cache.db"


def init_db() -> None:
    """Initialize the SQLite database and create tables if not exist."""
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY,
                userId INTEGER NOT NULL,
                title TEXT NOT NULL,
                body TEXT NOT NULL
            )
        """)
        conn.commit()


def store_api_data(data: List[Dict[str, Any]]) -> None:
    """Store API data into the database, replacing existing entries."""
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM posts")
        for item in data:
            c.execute(
                "INSERT INTO posts (id, userId, title, body) VALUES (?, ?, ?, ?)",
                (item["id"], item["userId"], item["title"], item["body"])
            )
        conn.commit()


def retrieve_api_data() -> List[Dict[str, Any]]:
    """Retrieve cached API data from the database."""
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT id, userId, title, body FROM posts ORDER BY id")
        rows = c.fetchall()
    return [
        {"id": row[0], "userId": row[1], "title": row[2], "body": row[3]} for row in rows
    ]
