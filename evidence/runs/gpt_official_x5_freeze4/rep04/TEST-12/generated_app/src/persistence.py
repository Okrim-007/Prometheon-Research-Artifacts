import sqlite3
from datetime import datetime, timedelta
import threading

_db_lock = threading.Lock()

DB_PATH = 'auth.db'

# Initialize database and tables if not exist
with _db_lock:
    conn = sqlite3.connect(DB_PATH)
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
    conn.close()


def get_user_by_username(username: str) -> dict | None:
    with _db_lock:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
        row = c.fetchone()
        conn.close()
    if row:
        return {'id': row[0], 'username': row[1], 'password_hash': row[2]}
    return None


def store_refresh_token(token: str, user_id: int, expires_at: datetime) -> None:
    with _db_lock:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            'INSERT INTO refresh_tokens (token, user_id, expires_at, revoked) VALUES (?, ?, ?, 0)',
            (token, user_id, expires_at.isoformat())
        )
        conn.commit()
        conn.close()


def revoke_refresh_token(token: str) -> None:
    with _db_lock:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('UPDATE refresh_tokens SET revoked = 1 WHERE token = ?', (token,))
        conn.commit()
        conn.close()


def add_blacklisted_token(token: str) -> None:
    now = datetime.utcnow().isoformat()
    with _db_lock:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)', (token, now))
        conn.commit()
        conn.close()


def check_blacklisted_token(token: str) -> bool:
    with _db_lock:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('SELECT 1 FROM blacklisted_tokens WHERE token = ?', (token,))
        result = c.fetchone()
        conn.close()
    return result is not None
