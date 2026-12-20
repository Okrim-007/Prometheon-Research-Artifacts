import hashlib
import hmac
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, add_blacklisted_token, check_blacklisted_token
from src.models import RefreshToken

JWT_SECRET = 'your_jwt_secret_key'
JWT_ALGORITHM = 'HS256'
JWT_EXP_DELTA_SECONDS = 900  # 15 minutes
REFRESH_TOKEN_EXP_DAYS = 7


def verify_credentials(username: str, password: str) -> bool:
    user = get_user_by_username(username)
    if not user:
        return False
    # Password hash verification using HMAC SHA256
    password_hash = hmac.new(key=username.encode(), msg=password.encode(), digestmod=hashlib.sha256).hexdigest()
    return hmac.compare_digest(password_hash, user.password_hash)


def issue_jwt_token(user_id: int) -> str:
    now = datetime.utcnow()
    payload = {
        'user_id': user_id,
        'iat': now,
        'exp': now + timedelta(seconds=JWT_EXP_DELTA_SECONDS)
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def issue_refresh_token(user_id: int) -> str:
    now = datetime.utcnow()
    expires = now + timedelta(days=REFRESH_TOKEN_EXP_DAYS)
    token_payload = f'{user_id}:{now.timestamp()}'
    token = hmac.new(key=JWT_SECRET.encode(), msg=token_payload.encode(), digestmod=hashlib.sha256).hexdigest()
    refresh_token = RefreshToken(
        token=token,
        user_id=user_id,
        issued_at=now,
        expires_at=expires
    )
    store_refresh_token(refresh_token)
    return token


def rotate_refresh_token(old_token: str) -> str | None:
    # Revoke old token
    revoke_refresh_token(old_token)
    # We need user_id from old token
    # Since token is HMAC hash, we must look up in DB
    # For simplicity, we query refresh_tokens table
    # But we revoked old_token already, so we must query before revoke
    # Adjust logic: first get user_id, then revoke
    # So we implement helper here
    user_id = _get_user_id_by_refresh_token(old_token)
    if user_id is None:
        return None
    revoke_refresh_token(old_token)
    return issue_refresh_token(user_id)


def _get_user_id_by_refresh_token(token: str) -> int | None:
    import sqlite3
    conn = sqlite3.connect('auth.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_id FROM refresh_tokens WHERE token = ?', (token,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return row[0]
    return None


def blacklist_token(token: str) -> None:
    add_blacklisted_token(token)


def is_token_blacklisted(token: str) -> bool:
    return check_blacklisted_token(token)
