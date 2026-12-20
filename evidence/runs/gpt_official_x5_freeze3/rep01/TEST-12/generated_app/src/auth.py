import jwt
import hashlib
import hmac
from datetime import datetime, timedelta
from typing import Optional

from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, is_token_blacklisted, add_blacklisted_token
from src.config import JWT_SECRET, ACCESS_TOKEN_EXPIRY_SECONDS, REFRESH_TOKEN_EXPIRY_SECONDS


def authenticate_user(username: str, password: str) -> Optional[int]:
    user = get_user_by_username(username)
    if not user:
        return None
    # Password verification using HMAC SHA256
    password_hash = hmac.new(JWT_SECRET.encode(), password.encode(), hashlib.sha256).hexdigest()
    if hmac.compare_digest(password_hash, user.password_hash):
        return user.id
    return None


def issue_access_token(user_id: int) -> str:
    now = datetime.utcnow()
    payload = {
        "sub": str(user_id),
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(seconds=ACCESS_TOKEN_EXPIRY_SECONDS)).timestamp())
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")
    return token


def issue_refresh_token(user_id: int) -> str:
    now = datetime.utcnow()
    expires_at = now + timedelta(seconds=REFRESH_TOKEN_EXPIRY_SECONDS)
    payload = {
        "sub": str(user_id),
        "iat": int(now.timestamp()),
        "exp": int(expires_at.timestamp())
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")
    store_refresh_token(token, user_id, expires_at)
    return token


def verify_refresh_token(token: str) -> Optional[int]:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        user_id = int(payload.get("sub"))
        exp = payload.get("exp")
        if exp is None or datetime.utcnow().timestamp() > exp:
            return None
        if is_token_blacklisted(token):
            return None
        # Check if token exists in DB
        # We do a simple query to confirm token presence
        from src.persistence import initialize_database
        initialize_database()  # ensure DB exists
        import sqlite3
        from src.config import DATABASE_PATH
        conn = sqlite3.connect(DATABASE_PATH)
        c = conn.cursor()
        c.execute('SELECT token FROM refresh_tokens WHERE token = ?', (token,))
        row = c.fetchone()
        conn.close()
        if row is None:
            return None
        return user_id
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, ValueError):
        return None


def revoke_refresh_token(token: str) -> None:
    revoke_refresh_token(token)
    add_blacklisted_token(token)


def is_token_blacklisted(token: str) -> bool:
    return is_token_blacklisted(token)
