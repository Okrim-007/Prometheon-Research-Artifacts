import sqlite3
import threading

DB_PATH = "cache.db"

_lock = threading.Lock()


def init_db():
    """Initialize the SQLite database and create tables if not exist."""
    with _lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS api_data (
                id INTEGER PRIMARY KEY,
                userId INTEGER,
                title TEXT,
                body TEXT
            )
        """)
        conn.commit()


def store_api_data(data):
    """Store API data into the database.

    Args:
        data (list of dict): List of posts with keys 'id', 'userId', 'title', 'body'
    """
    with _lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM api_data")  # Clear old data
        for item in data:
            c.execute(
                "INSERT INTO api_data (id, userId, title, body) VALUES (?, ?, ?, ?)",
                (item.get('id'), item.get('userId'), item.get('title'), item.get('body'))
            )
        conn.commit()


def retrieve_api_data():
    """Retrieve cached API data from the database.

    Returns:
        list of dict: Cached posts
    """
    with _lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT id, userId, title, body FROM api_data ORDER BY id")
        rows = c.fetchall()
        return [
            {"id": row[0], "userId": row[1], "title": row[2], "body": row[3]} for row in rows
        ]
