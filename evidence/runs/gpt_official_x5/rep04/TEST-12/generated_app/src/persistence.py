import sqlite3
from datetime import datetime
from typing import Optional
from src.models import User

DB_PATH = "auth.db"

# Initialize DB and tables if not exist
def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                hashed_password TEXT NOT NULL
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS refresh_tokens (
                token TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                expires_at TEXT NOT NULL,
                revoked INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS blacklisted_tokens (
                token TEXT PRIMARY KEY,
                blacklisted_at TEXT NOT NULL
            )
        ''')
        conn.commit()

init_db()

def get_user_by_username(username: str) -> Optional[User]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT id, username, hashed_password FROM users WHERE username = ?", (username,))
        row = c.fetchone()
        if row:
            return User(id=row[0], username=row[1], hashed_password=row[2])
        return None


def store_refresh_token(token: str, user_id: int, expires_at: datetime) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO refresh_tokens (token, user_id, expires_at, revoked) VALUES (?, ?, ?, 0)",
            (token, user_id, expires_at.isoformat())
        )
        conn.commit()


def mark_refresh_token_revoked(token: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("UPDATE refresh_tokens SET revoked = 1 WHERE token = ?", (token,))
        conn.commit()


def store_blacklisted_token(token: str, blacklisted_at: datetime) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            "INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)"
            , (token, blacklisted_at.isoformat())
        )
        conn.commit()


def is_token_blacklisted_db(token: str) -> bool:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT 1 FROM blacklisted_tokens WHERE token = ?", (token,))
        return c.fetchone() is not None
