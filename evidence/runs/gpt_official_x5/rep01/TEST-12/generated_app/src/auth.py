import hashlib
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, is_token_blacklisted

SECRET_KEY = 'your-very-secret-key'
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


async def authenticate_user(username: str, password: str) -> bool:
    user = await get_user_by_username(username)
    if not user:
        return False
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    return hashed_password == user.password_hash


async def issue_access_token(user_id: int) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        'sub': str(user_id),
        'exp': expire
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


async def issue_refresh_token(user_id: int) -> str:
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        'sub': str(user_id),
        'exp': expire
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    await store_refresh_token(token, user_id, expire)
    return token


async def verify_refresh_token(token: str) -> int | None:
    try:
        if await is_token_blacklisted(token):
            return None
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload.get('sub'))
        return user_id
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None


async def revoke_refresh_token(token: str) -> None:
    await revoke_refresh_token(token)
    await store_blacklisted_token(token)


async def is_token_blacklisted(token: str) -> bool:
    return await is_token_blacklisted(token)
