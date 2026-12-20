import sqlite3
from datetime import datetime
from typing import Optional
from src.models import User

DB_PATH = 'auth.db'

# Initialize DB and tables if not exist
def _init_db():
    with sqlite3.connect(DB_PATH) as conn:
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
                expires_at TEXT NOT NULL,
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

_init_db()


async def get_user_by_username(username: str) -> Optional[User]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
        row = c.fetchone()
        if row:
            return User(id=row[0], username=row[1], password_hash=row[2])
        return None


async def store_refresh_token(token: str, user_id: int, expires_at: datetime) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('INSERT OR REPLACE INTO refresh_tokens (token, user_id, expires_at) VALUES (?, ?, ?)',
                  (token, user_id, expires_at.isoformat()))
        conn.commit()


async def revoke_refresh_token(token: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('DELETE FROM refresh_tokens WHERE token = ?', (token,))
        conn.commit()


async def store_blacklisted_token(token: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)',
                  (token, datetime.utcnow().isoformat()))
        conn.commit()


async def is_token_blacklisted(token: str) -> bool:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT 1 FROM blacklisted_tokens WHERE token = ?', (token,))
        return c.fetchone() is not None
