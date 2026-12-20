import sqlite3
from datetime import datetime
from src.models import User, RefreshToken, BlacklistedToken

DB_PATH = 'auth.db'

# Initialize DB and tables if not exist
conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
)''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS refresh_tokens (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL,
    issued_at TEXT NOT NULL,
    revoked INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY(user_id) REFERENCES users(id)
)''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS blacklisted_tokens (
    token TEXT PRIMARY KEY,
    blacklisted_at TEXT NOT NULL
)''')
conn.commit()


def get_user_by_username(username: str) -> User | None:
    cur = conn.cursor()
    cur.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
    row = cur.fetchone()
    if row:
        return User(id=row[0], username=row[1], password_hash=row[2])
    return None


def store_refresh_token(token: RefreshToken) -> None:
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO refresh_tokens (token, user_id, issued_at, revoked) VALUES (?, ?, ?, ?)',
        (token.token, token.user_id, token.issued_at.isoformat(), int(token.revoked))
    )
    conn.commit()


def mark_refresh_token_revoked(token_str: str) -> None:
    cur = conn.cursor()
    cur.execute('UPDATE refresh_tokens SET revoked = 1 WHERE token = ?', (token_str,))
    conn.commit()


def get_refresh_token(token_str: str) -> RefreshToken | None:
    cur = conn.cursor()
    cur.execute('SELECT token, user_id, issued_at, revoked FROM refresh_tokens WHERE token = ?', (token_str,))
    row = cur.fetchone()
    if row:
        return RefreshToken(
            token=row[0],
            user_id=row[1],
            issued_at=datetime.fromisoformat(row[2]),
            revoked=bool(row[3])
        )
    return None


def add_blacklisted_token(token_str: str) -> None:
    cur = conn.cursor()
    cur.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)',
                (token_str, datetime.utcnow().isoformat()))
    conn.commit()


def is_token_blacklisted(token_str: str) -> bool:
    cur = conn.cursor()
    cur.execute('SELECT 1 FROM blacklisted_tokens WHERE token = ?', (token_str,))
    return cur.fetchone() is not None
