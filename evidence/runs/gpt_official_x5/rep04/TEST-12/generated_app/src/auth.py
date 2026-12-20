import datetime
import hashlib
import hmac
import secrets
import jwt
from src.persistence import get_user_by_username, store_refresh_token, mark_refresh_token_revoked, store_blacklisted_token, is_token_blacklisted_db
from src.models import User

JWT_SECRET = 'your_jwt_secret_key'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


def authenticate_user(username: str, password: str) -> User | None:
    user = get_user_by_username(username)
    if not user:
        return None
    # Verify password using HMAC SHA256
    hashed_input = hashlib.sha256(password.encode('utf-8')).hexdigest()
    if hmac.compare_digest(hashed_input, user.hashed_password):
        return user
    return None


def create_access_token(user_id: int) -> dict:
    expire = datetime.datetime.utcnow() + datetime.timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": str(user_id),
        "exp": expire
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return {"access_token": token, "token_type": "bearer", "expires_at": expire}


def create_refresh_token(user_id: int) -> str:
    token = secrets.token_urlsafe(32)
    expires_at = datetime.datetime.utcnow() + datetime.timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    store_refresh_token(token, user_id, expires_at)
    return token


def verify_refresh_token(token: str) -> int | None:
    # Check if token is blacklisted
    if is_token_blacklisted(token):
        return None
    # Check if token exists and not revoked and not expired
    with_refresh = None
    import sqlite3
    from src.persistence import DB_PATH
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT user_id, expires_at, revoked FROM refresh_tokens WHERE token = ?", (token,))
        row = c.fetchone()
        if not row:
            return None
        user_id, expires_at_str, revoked = row
        expires_at = datetime.datetime.fromisoformat(expires_at_str)
        if revoked or expires_at < datetime.datetime.utcnow():
            return None
        return user_id


def revoke_token(token: str) -> None:
    # Mark refresh token revoked
    mark_refresh_token_revoked(token)
    # Blacklist the token
    store_blacklisted_token(token, datetime.datetime.utcnow())


def is_token_blacklisted(token: str) -> bool:
    return is_token_blacklisted_db(token)
