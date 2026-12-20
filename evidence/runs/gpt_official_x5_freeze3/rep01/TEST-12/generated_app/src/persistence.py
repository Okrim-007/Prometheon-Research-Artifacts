import sqlite3
from dataclasses import dataclass
from typing import Optional
from datetime import datetime

from src.models import User
from src.config import DATABASE_PATH


def initialize_database() -> None:
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS refresh_tokens (
            token TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL,
            expires_at INTEGER NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS blacklisted_tokens (
            token TEXT PRIMARY KEY,
            blacklisted_at INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def get_user_by_username(username: str) -> Optional[User]:
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    conn.close()
    if row:
        return User(id=row[0], username=row[1], password_hash=row[2])
    return None


def store_refresh_token(token: str, user_id: int, expires_at: datetime) -> None:
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO refresh_tokens (token, user_id, expires_at) VALUES (?, ?, ?)',
              (token, user_id, int(expires_at.timestamp())))
    conn.commit()
    conn.close()


def revoke_refresh_token(token: str) -> None:
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute('DELETE FROM refresh_tokens WHERE token = ?', (token,))
    conn.commit()
    conn.close()


def add_blacklisted_token(token: str) -> None:
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    now_ts = int(datetime.utcnow().timestamp())
    c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)', (token, now_ts))
    conn.commit()
    conn.close()


def is_token_blacklisted(token: str) -> bool:
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute('SELECT token FROM blacklisted_tokens WHERE token = ?', (token,))
    row = c.fetchone()
    conn.close()
    return row is not None
