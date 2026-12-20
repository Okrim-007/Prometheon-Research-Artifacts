import hashlib
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, add_blacklisted_token, check_blacklisted_token

# Secret key for JWT signing
JWT_SECRET = 'your-very-secret-key'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


def verify_credentials(username: str, password: str) -> dict | None:
    user = get_user_by_username(username)
    if not user:
        return None
    password_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
    if password_hash != user['password_hash']:
        return None
    return user


def issue_jwt_token(user_id: int) -> str:
    now = datetime.utcnow()
    payload = {
        'sub': str(user_id),
        'iat': now,
        'exp': now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def issue_refresh_token(user_id: int) -> str:
    now = datetime.utcnow()
    expires_at = now + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        'sub': str(user_id),
        'iat': now,
        'exp': expires_at
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    store_refresh_token(token, user_id, expires_at)
    return token


def revoke_refresh_token(token: str) -> None:
    revoke_refresh_token(token)
    add_blacklisted_token(token)


def is_token_blacklisted(token: str) -> bool:
    return check_blacklisted_token(token)
