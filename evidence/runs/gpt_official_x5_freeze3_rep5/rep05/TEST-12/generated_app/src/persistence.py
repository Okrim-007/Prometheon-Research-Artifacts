import sqlite3
import asyncio
from datetime import datetime
from src.models import User, RefreshToken, BlacklistedToken
from src.config import DATABASE_URL

_db_lock = asyncio.Lock()

async def init_db():
    async with _db_lock:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS refresh_tokens (
                token TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                FOREIGN KEY(username) REFERENCES users(username)
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS blacklisted_tokens (
                token TEXT PRIMARY KEY
            )
        ''')
        conn.commit()
        conn.close()

async def get_user_by_username(username: str):
    async with _db_lock:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute('SELECT username, password_hash FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(username=row[0], password_hash=row[1])
        return None

async def store_refresh_token(username: str, token: str, expires_at: datetime):
    async with _db_lock:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO refresh_tokens (token, username, expires_at) VALUES (?, ?, ?)',
            (token, username, expires_at.isoformat())
        )
        conn.commit()
        conn.close()

async def revoke_refresh_token(token: str):
    async with _db_lock:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE token = ?', (token,))
        conn.commit()
        conn.close()

async def blacklist_token(token: str):
    async with _db_lock:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute('INSERT OR IGNORE INTO blacklisted_tokens (token) VALUES (?)', (token,))
        conn.commit()
        conn.close()

async def is_token_blacklisted(token: str) -> bool:
    async with _db_lock:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute('SELECT token FROM blacklisted_tokens WHERE token = ?', (token,))
        row = cursor.fetchone()
        conn.close()
        return row is not None

async def get_user_by_refresh_token(token: str):
    async with _db_lock:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute('SELECT username, expires_at FROM refresh_tokens WHERE token = ?', (token,))
        row = cursor.fetchone()
        conn.close()
        if not row:
            return None
        username, expires_at_str = row
        expires_at = datetime.fromisoformat(expires_at_str)
        if expires_at < datetime.utcnow():
            # Token expired
            return None
        from src.models import User
        return User(username=username, password_hash=None)  # password_hash not needed here
