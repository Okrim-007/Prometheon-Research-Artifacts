import sqlite3
from datetime import datetime
from typing import Optional

DB_PATH = 'auth.db'

_conn = None

def get_connection():
    global _conn
    if _conn is None:
        _conn = sqlite3.connect(DB_PATH, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES)
        _conn.row_factory = sqlite3.Row
    return _conn


def create_tables() -> None:
    conn = get_connection()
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
            expires_at TIMESTAMP NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS blacklisted_tokens (
            token TEXT PRIMARY KEY,
            blacklisted_at TIMESTAMP NOT NULL
        )
    ''')
    conn.commit()


def get_user_by_username(username: str) -> Optional[dict]:
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    if row:
        return dict(row)
    return None


def store_refresh_token(token: str, user_id: int, expires_at: datetime) -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute('INSERT INTO refresh_tokens (token, user_id, expires_at) VALUES (?, ?, ?)',
              (token, user_id, expires_at))
    conn.commit()


def revoke_refresh_token(token: str) -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute('DELETE FROM refresh_tokens WHERE token = ?', (token,))
    conn.commit()


def blacklist_token(token: str) -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)',
              (token, datetime.utcnow()))
    conn.commit()


def is_token_blacklisted(token: str) -> bool:
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT 1 FROM blacklisted_tokens WHERE token = ?', (token,))
    return c.fetchone() is not None
