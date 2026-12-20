import jwt
import datetime
import hashlib
import secrets
from src.persistence import (
    get_user_by_username,
    store_refresh_token,
    revoke_refresh_token,
    blacklist_token,
    is_token_blacklisted
)
from src.config import JWT_SECRET, ACCESS_TOKEN_EXPIRY, REFRESH_TOKEN_EXPIRY

async def authenticate_user(username: str, password: str):
    user = await get_user_by_username(username)
    if not user:
        return None
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if hashed_password != user.password_hash:
        return None
    return user

async def issue_tokens(user):
    now = datetime.datetime.utcnow()
    access_payload = {
        "sub": user.username,
        "iat": now,
        "exp": now + datetime.timedelta(seconds=ACCESS_TOKEN_EXPIRY)
    }
    access_token = jwt.encode(access_payload, JWT_SECRET, algorithm="HS256")

    refresh_token = secrets.token_urlsafe(32)
    refresh_expiry = now + datetime.timedelta(seconds=REFRESH_TOKEN_EXPIRY)
    await store_refresh_token(user.username, refresh_token, refresh_expiry)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

async def refresh_tokens(refresh_token: str):
    if await is_token_blacklisted(refresh_token):
        return None
    # Validate refresh token in DB
    user = await get_user_by_refresh_token(refresh_token)
    if not user:
        return None
    # Revoke old refresh token
    await revoke_refresh_token(refresh_token)
    await blacklist_token(refresh_token)
    # Issue new tokens
    return await issue_tokens(user)

async def revoke_token(token: str):
    await blacklist_token(token)
    await revoke_refresh_token(token)

async def is_token_blacklisted(token: str) -> bool:
    return await is_token_blacklisted(token)

# Helper function to get user by refresh token
from src.persistence import get_user_by_refresh_token
