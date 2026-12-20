import sqlite3
import asyncio
from datetime import datetime
from src.config import DATABASE_PATH
from src.models import User, RefreshToken, BlacklistedToken

_lock = asyncio.Lock()

async def _run_db(query, params=(), fetchone=False, fetchall=False, commit=False):
    async with _lock:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute(query, params)
        result = None
        if fetchone:
            result = cur.fetchone()
        elif fetchall:
            result = cur.fetchall()
        if commit:
            conn.commit()
        cur.close()
        conn.close()
        return result

async def get_user_by_username(username: str) -> User | None:
    row = await _run_db(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username,),
        fetchone=True
    )
    if row:
        return User(id=row["id"], username=row["username"], password_hash=row["password_hash"])
    return None

async def store_refresh_token(token: str, user_id: int, expires_at: datetime) -> None:
    await _run_db(
        "INSERT INTO refresh_tokens (token, user_id, expires_at) VALUES (?, ?, ?)"
        , (token, user_id, expires_at.isoformat())
        , commit=True
    )

async def revoke_refresh_token(token: str) -> None:
    await _run_db(
        "DELETE FROM refresh_tokens WHERE token = ?",
        (token,),
        commit=True
    )

async def is_token_blacklisted(token: str) -> bool:
    row = await _run_db(
        "SELECT token FROM blacklisted_tokens WHERE token = ?",
        (token,),
        fetchone=True
    )
    return row is not None

async def blacklist_token_record(token: str) -> None:
    now = datetime.utcnow().isoformat()
    await _run_db(
        "INSERT INTO blacklisted_tokens (token, blacklisted_at) VALUES (?, ?)"
        , (token, now)
        , commit=True
    )

async def initialize_database() -> None:
    async with _lock:
        conn = sqlite3.connect(DATABASE_PATH)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS refresh_tokens (
                token TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                expires_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS blacklisted_tokens (
                token TEXT PRIMARY KEY,
                blacklisted_at TEXT NOT NULL
            )
        """)
        conn.commit()
        cur.close()
        conn.close()
