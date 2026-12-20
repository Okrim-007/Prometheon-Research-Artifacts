import hashlib
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_jwt_token, store_refresh_token, revoke_refresh_token, check_blacklisted_token, store_blacklisted_token

SECRET_KEY = 'your-very-secret-key'
ALGORITHM = 'HS256'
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
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        'sub': str(user_id),
        'exp': expire
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    store_jwt_token(token, user_id, expire)
    return token


def rotate_refresh_token(old_token: str, user_id: int) -> str | None:
    # Revoke old refresh token
    revoke_refresh_token(old_token)
    # Issue new refresh token
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        'sub': str(user_id),
        'exp': expire
    }
    new_token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    store_refresh_token(new_token, user_id, expire)
    return new_token


def is_token_blacklisted(token: str) -> bool:
    return check_blacklisted_token(token)


def blacklist_token(token: str):
    store_blacklisted_token(token)
