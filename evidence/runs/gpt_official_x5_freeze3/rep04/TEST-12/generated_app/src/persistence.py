import sqlite3
from dataclasses import asdict
from src.models import User, RefreshToken, BlacklistedToken
from datetime import datetime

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
                issued_at TEXT NOT NULL,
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

_init_db()

def get_user_by_username(username: str) -> User | None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
        row = c.fetchone()
        if row:
            return User(id=row[0], username=row[1], password_hash=row[2])
        return None


def store_refresh_token(token: RefreshToken) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            'INSERT INTO refresh_tokens (token, user_id, issued_at, revoked) VALUES (?, ?, ?, ?)',
            (token.token, token.user_id, token.issued_at.isoformat(), int(token.revoked))
        )
        conn.commit()


def revoke_refresh_token(token_str: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('UPDATE refresh_tokens SET revoked = 1 WHERE token = ?', (token_str,))
        conn.commit()


def is_token_blacklisted(token_str: str) -> bool:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT 1 FROM blacklisted_tokens WHERE token = ?', (token_str,))
        return c.fetchone() is not None


def add_token_to_blacklist(token: BlacklistedToken) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)',
                  (token.token, token.blacklisted_at.isoformat()))
        conn.commit()
