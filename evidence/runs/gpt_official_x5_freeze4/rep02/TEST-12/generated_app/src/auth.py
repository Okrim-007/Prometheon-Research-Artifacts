import hashlib
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_refresh_token, mark_refresh_token_revoked, get_refresh_token, add_blacklisted_token, is_token_blacklisted
from src.models import RefreshToken

JWT_SECRET = 'your_jwt_secret_key'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


def verify_credentials(username: str, password: str) -> bool:
    user = get_user_by_username(username)
    if not user:
        return False
    hashed = hashlib.sha256(password.encode('utf-8')).hexdigest()
    return hashed == user.password_hash


def issue_access_token(user_id: int) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        'sub': str(user_id),
        'exp': expire
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def issue_refresh_token(user_id: int) -> str:
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        'sub': str(user_id),
        'exp': expire,
        'iat': datetime.utcnow()
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    refresh_token = RefreshToken(token=token, user_id=user_id, issued_at=datetime.utcnow(), revoked=False)
    store_refresh_token(refresh_token)
    return token


def revoke_refresh_token(token_str: str) -> None:
    mark_refresh_token_revoked(token_str)
    add_blacklisted_token(token_str)


def is_token_blacklisted(token_str: str) -> bool:
    return is_token_blacklisted(token_str)
