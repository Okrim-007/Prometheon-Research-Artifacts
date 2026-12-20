import sqlite3
from contextlib import contextmanager
from datetime import datetime

DB_PATH = 'auth.db'

@contextmanager
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()

# Initialize tables if not exist
with get_db_connection() as conn:
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS jwt_tokens (
            token TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL,
            expires_at TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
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


def get_user_by_username(username: str):
    with get_db_connection() as conn:
        c = conn.cursor()
        c.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
        row = c.fetchone()
        if row:
            return {
                'id': row['id'],
                'username': row['username'],
                'password_hash': row['password_hash']
            }
        return None


def store_jwt_token(token: str, user_id: int, expires_at: datetime):
    with get_db_connection() as conn:
        c = conn.cursor()
        c.execute('INSERT OR REPLACE INTO jwt_tokens (token, user_id, expires_at) VALUES (?, ?, ?)',
                  (token, user_id, expires_at.isoformat()))


def store_refresh_token(token: str, user_id: int, expires_at: datetime):
    with get_db_connection() as conn:
        c = conn.cursor()
        c.execute('INSERT OR REPLACE INTO refresh_tokens (token, user_id, expires_at, revoked) VALUES (?, ?, ?, 0)',
                  (token, user_id, expires_at.isoformat()))


def revoke_refresh_token(token: str):
    with get_db_connection() as conn:
        c = conn.cursor()
        c.execute('UPDATE refresh_tokens SET revoked = 1 WHERE token = ?', (token,))


def store_blacklisted_token(token: str):
    with get_db_connection() as conn:
        c = conn.cursor()
        c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)',
                  (token, datetime.utcnow().isoformat()))


def check_blacklisted_token(token: str) -> bool:
    with get_db_connection() as conn:
        c = conn.cursor()
        c.execute('SELECT token FROM blacklisted_tokens WHERE token = ?', (token,))
        return c.fetchone() is not None
