import sqlite3
from datetime import datetime
from src.models import User, JWTToken, RefreshToken, BlacklistedToken

DB_PATH = 'auth.db'

# Initialize DB and tables if not exist
conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS refresh_tokens (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL,
    issued_at TEXT NOT NULL,
    expires_at TEXT NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS blacklisted_tokens (
    token TEXT PRIMARY KEY,
    blacklisted_at TEXT NOT NULL
)
''')

conn.commit()


def get_user_by_username(username: str) -> User | None:
    cursor.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
    row = cursor.fetchone()
    if row:
        return User(id=row[0], username=row[1], password_hash=row[2])
    return None


def store_refresh_token(token: RefreshToken) -> None:
    cursor.execute(
        'INSERT INTO refresh_tokens (token, user_id, issued_at, expires_at) VALUES (?, ?, ?, ?)',
        (token.token, token.user_id, token.issued_at.isoformat(), token.expires_at.isoformat())
    )
    conn.commit()


def revoke_refresh_token(token_str: str) -> None:
    cursor.execute('DELETE FROM refresh_tokens WHERE token = ?', (token_str,))
    conn.commit()


def add_blacklisted_token(token: str) -> None:
    now = datetime.utcnow().isoformat()
    cursor.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)', (token, now))
    conn.commit()


def check_blacklisted_token(token: str) -> bool:
    cursor.execute('SELECT token FROM blacklisted_tokens WHERE token = ?', (token,))
    return cursor.fetchone() is not None
