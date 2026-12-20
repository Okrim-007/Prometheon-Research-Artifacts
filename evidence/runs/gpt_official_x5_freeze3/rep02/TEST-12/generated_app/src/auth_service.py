import jwt
from datetime import datetime, timedelta
from src.persistence import (
    get_user_by_username, store_jwt_token, store_refresh_token, revoke_refresh_token, add_blacklisted_token, is_token_blacklisted
)
from src.models import User, JWTToken, RefreshToken
import hashlib

# Secret key for JWT encoding/decoding
JWT_SECRET = 'your-very-secret-key'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def authenticate_user(username: str, password: str) -> tuple[str, str] | None:
    user = get_user_by_username(username)
    if not user:
        return None
    if user.password_hash != _hash_password(password):
        return None

    access_token = _create_access_token(user.id)
    refresh_token = _create_refresh_token(user.id)

    return access_token, refresh_token


def _create_access_token(user_id: int) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        'sub': str(user_id),
        'exp': expire
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    jwt_token = JWTToken(token=token, user_id=user_id, expires_at=expire)
    store_jwt_token(jwt_token)
    return token


def _create_refresh_token(user_id: int) -> str:
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        'sub': str(user_id),
        'exp': expire,
        'type': 'refresh'
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    refresh_token = RefreshToken(token=token, user_id=user_id, expires_at=expire, revoked=False)
    store_refresh_token(refresh_token)
    return token


def refresh_tokens(refresh_token_str: str) -> tuple[str, str] | None:
    try:
        payload = jwt.decode(refresh_token_str, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        if payload.get('type') != 'refresh':
            return None
        user_id = int(payload['sub'])
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None

    # Check if refresh token is revoked or blacklisted
    if is_token_blacklisted(refresh_token_str):
        return None

    # Revoke old refresh token
    revoke_refresh_token(refresh_token_str)
    add_blacklisted_token(refresh_token_str)

    # Issue new tokens
    access_token = _create_access_token(user_id)
    new_refresh_token = _create_refresh_token(user_id)

    return access_token, new_refresh_token


def blacklist_token(token: str) -> None:
    add_blacklisted_token(token)


def validate_token(token: str) -> bool:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return False

    if is_token_blacklisted(token):
        return False

    return True
