import sqlite3
from datetime import datetime, timedelta
from src.database import get_db_connection
from src.crypto import hash_password, verify_password, generate_token_hash, generate_refresh_token_string
from src.config import REFRESH_TOKEN_EXPIRY_DAYS

class User:
    def __init__(self, id: int, username: str, password_hash: str, created_at: str):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.created_at = created_at

class RefreshToken:
    def __init__(self, id: int, user_id: int, token_hash: str, expires_at: str, revoked: int):
        self.id = id
        self.user_id = user_id
        self.token_hash = token_hash
        self.expires_at = expires_at
        self.revoked = revoked

class TokenBlacklist:
    def __init__(self, id: int, token_hash: str, expires_at: str):
        self.id = id
        self.token_hash = token_hash
        self.expires_at = expires_at

class Session:
    def __init__(self, id: int, user_id: int, ip_address: str, last_activity: str):
        self.id = id
        self.user_id = user_id
        self.ip_address = ip_address
        self.last_activity = last_activity

def create_user(username: str, password: str) -> User:
    """Create a new user."""
    password_hash = hash_password(password)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash)
    )
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()
    return User(user_id, username, password_hash, datetime.utcnow().isoformat())

def get_user_by_username(username: str) -> User:
    """Get user by username."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, password_hash, created_at FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return User(row[0], row[1], row[2], row[3])
    return None

def get_user_by_id(user_id: int) -> User:
    """Get user by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, password_hash, created_at FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return User(row[0], row[1], row[2], row[3])
    return None

def create_refresh_token(user_id: int) -> str:
    """Create a new refresh token."""
    token = generate_refresh_token_string()
    token_hash = generate_token_hash(token)
    expires_at = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO refresh_tokens (user_id, token_hash, expires_at) VALUES (?, ?, ?)",
        (user_id, token_hash, expires_at.isoformat())
    )
    conn.commit()
    conn.close()
    return token

def get_refresh_token(token: str) -> RefreshToken:
    """Get refresh token by token string."""
    token_hash = generate_token_hash(token)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, user_id, token_hash, expires_at, revoked FROM refresh_tokens WHERE token_hash = ?",
        (token_hash,)
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        return RefreshToken(row[0], row[1], row[2], row[3], row[4])
    return None

def revoke_refresh_token(token: str) -> None:
    """Revoke a refresh token."""
    token_hash = generate_token_hash(token)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE refresh_tokens SET revoked = 1 WHERE token_hash = ?",
        (token_hash,)
    )
    conn.commit()
    conn.close()

def add_to_blacklist(token_hash: str, expires_at: str) -> None:
    """Add a token to the blacklist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO token_blacklist (token_hash, expires_at) VALUES (?, ?)",
        (token_hash, expires_at)
    )
    conn.commit()
    conn.close()

def is_token_blacklisted(token_hash: str) -> bool:
    """Check if a token is blacklisted."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id FROM token_blacklist WHERE token_hash = ?",
        (token_hash,)
    )
    result = cursor.fetchone()
    conn.close()
    return result is not None

def create_session(user_id: int, ip_address: str) -> Session:
    """Create a new session."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO sessions (user_id, ip_address) VALUES (?, ?)",
        (user_id, ip_address)
    )
    conn.commit()
    session_id = cursor.lastrowid
    conn.close()
    return Session(session_id, user_id, ip_address, datetime.utcnow().isoformat())

def get_session(session_id: int) -> Session:
    """Get session by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, user_id, ip_address, last_activity FROM sessions WHERE id = ?",
        (session_id,)
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        return Session(row[0], row[1], row[2], row[3])
    return None

def invalidate_session(session_id: int) -> None:
    """Invalidate a session by deleting it."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sessions WHERE id = ?", (session_id,))
    conn.commit()
    conn.close()
