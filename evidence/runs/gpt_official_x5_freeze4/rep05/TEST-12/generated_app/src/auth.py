import hashlib
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, blacklist_token, is_token_blacklisted

JWT_SECRET = 'your_jwt_secret_key'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


def authenticate_user(username: str, password: str) -> dict | None:
    user = get_user_by_username(username)
    if not user:
        return None
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    if password_hash != user['password_hash']:
        return None
    return user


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
        'exp': expire
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    store_refresh_token(token, user_id, expire)
    return token


def verify_refresh_token(token: str) -> int | None:
    if is_token_blacklisted(token):
        return None
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        user_id = int(payload.get('sub'))
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, ValueError):
        return None
    # Check if token is in DB
    # We do a simple query to confirm token exists
    from src.persistence import get_connection
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT user_id FROM refresh_tokens WHERE token = ?', (token,))
    row = c.fetchone()
    if not row or row['user_id'] != user_id:
        return None
    return user_id


def revoke_refresh_token(token: str) -> None:
    revoke_refresh_token(token)
    blacklist_token(token)


def is_token_blacklisted(token: str) -> bool:
    return is_token_blacklisted(token)
