import hashlib
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, is_token_blacklisted, add_token_to_blacklist
from src.models import User, RefreshToken, BlacklistedToken

# Secret key for JWT encoding/decoding
JWT_SECRET = 'your-very-secret-key'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def authenticate_user(username: str, password: str) -> User | None:
    user = get_user_by_username(username)
    if not user:
        return None
    if user.password_hash != _hash_password(password):
        return None
    return user


def issue_access_token(user: User) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        'sub': user.username,
        'exp': expire,
        'iat': datetime.utcnow()
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def issue_refresh_token(user: User) -> str:
    issued_at = datetime.utcnow()
    expire = issued_at + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        'sub': user.username,
        'iat': issued_at,
        'exp': expire
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    refresh_token = RefreshToken(token=token, user_id=user.id, issued_at=issued_at, revoked=False)
    store_refresh_token(refresh_token)
    return token


def validate_access_token(token: str) -> User | None:
    try:
        if is_token_blacklisted(token):
            return None
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        username = payload.get('sub')
        if not username:
            return None
        user = get_user_by_username(username)
        return user
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None


def rotate_refresh_token(old_token_str: str) -> str | None:
    try:
        payload = jwt.decode(old_token_str, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        username = payload.get('sub')
        if not username:
            return None
        user = get_user_by_username(username)
        if not user:
            return None
        # Check if old token is revoked
        # We revoke old token and issue new one
        revoke_refresh_token(old_token_str)
        new_token = issue_refresh_token(user)
        return new_token
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None


def blacklist_token(token_str: str) -> None:
    blacklisted = BlacklistedToken(token=token_str, blacklisted_at=datetime.utcnow())
    add_token_to_blacklist(blacklisted)
