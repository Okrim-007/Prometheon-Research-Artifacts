import sqlite3
from typing import List, Dict, Optional

DB_PATH = "cache.db"


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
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
    finally:
        conn.close()


def store_api_data(data: List[Dict]) -> None:
    """Store list of posts into the database, replacing existing entries."""
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        # Replace existing entries by id
        for item in data:
            c.execute(
                "REPLACE INTO posts (id, userId, title, body) VALUES (?, ?, ?, ?)",
                (item.get('id'), item.get('userId'), item.get('title'), item.get('body'))
            )
        conn.commit()
    finally:
        conn.close()


def retrieve_api_data() -> List[Dict]:
    """Retrieve all posts from the database."""
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        c.execute("SELECT id, userId, title, body FROM posts ORDER BY id ASC")
        rows = c.fetchall()
        result = []
        for row in rows:
            result.append({
                'id': row[0],
                'userId': row[1],
                'title': row[2],
                'body': row[3]
            })
        return result
    finally:
        conn.close()
