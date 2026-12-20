import hashlib
import hmac
import secrets
from datetime import datetime, timedelta
import jwt
from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, add_blacklisted_token, is_token_blacklisted
from src.config import JWT_SECRET, ACCESS_TOKEN_EXPIRY_SECONDS, REFRESH_TOKEN_EXPIRY_SECONDS


def _hash_password(password: str) -> str:
    # Use SHA256 with a salt for password hashing
    salt = b'static_salt_for_demo'
    return hmac.new(salt, password.encode(), hashlib.sha256).hexdigest()


def authenticate_user(username: str, password: str) -> bool:
    user = get_user_by_username(username)
    if not user:
        return False
    hashed = _hash_password(password)
    return hmac.compare_digest(user.password_hash, hashed)


def issue_tokens(username: str) -> dict:
    user = get_user_by_username(username)
    if not user:
        raise ValueError("User not found")

    now = datetime.utcnow()
    access_payload = {
        "sub": user.username,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(seconds=ACCESS_TOKEN_EXPIRY_SECONDS)).timestamp())
    }
    access_token = jwt.encode(access_payload, JWT_SECRET, algorithm="HS256")

    refresh_token_value = secrets.token_urlsafe(32)
    refresh_expires_at = now + timedelta(seconds=REFRESH_TOKEN_EXPIRY_SECONDS)
    store_refresh_token(refresh_token_value, user.id, refresh_expires_at)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token_value
    }


def refresh_tokens(refresh_token: str) -> dict | None:
    if is_token_blacklisted(refresh_token):
        return None

    # Validate refresh token existence and expiry
    conn = None
    import sqlite3
    from src.config import DATABASE_PATH
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        c = conn.cursor()
        c.execute('SELECT user_id, expires_at FROM refresh_tokens WHERE token = ?', (refresh_token,))
        row = c.fetchone()
        if not row:
            return None
        user_id, expires_at_str = row
        expires_at = datetime.fromisoformat(expires_at_str)
        if expires_at < datetime.utcnow():
            revoke_refresh_token(refresh_token)
            return None

        # Rotate refresh token
        revoke_refresh_token(refresh_token)
        new_refresh_token = secrets.token_urlsafe(32)
        new_expires_at = datetime.utcnow() + timedelta(seconds=REFRESH_TOKEN_EXPIRY_SECONDS)
        store_refresh_token(new_refresh_token, user_id, new_expires_at)

        # Get username
        c.execute('SELECT username FROM users WHERE id = ?', (user_id,))
        user_row = c.fetchone()
        if not user_row:
            return None
        username = user_row[0]

        now = datetime.utcnow()
        access_payload = {
            "sub": username,
            "iat": int(now.timestamp()),
            "exp": int((now + timedelta(seconds=ACCESS_TOKEN_EXPIRY_SECONDS)).timestamp())
        }
        access_token = jwt.encode(access_payload, JWT_SECRET, algorithm="HS256")

        return {
            "access_token": access_token,
            "refresh_token": new_refresh_token
        }
    finally:
        if conn:
            conn.close()


def revoke_token(token: str) -> None:
    # Blacklist the token
    add_blacklisted_token(token)
    # Also revoke refresh token if it exists
    revoke_refresh_token(token)
