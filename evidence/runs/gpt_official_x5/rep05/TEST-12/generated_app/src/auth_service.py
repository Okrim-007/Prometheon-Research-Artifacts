import jwt
import datetime
import hashlib
import hmac
from src.persistence import get_user_by_username, store_refresh_token, revoke_refresh_token, is_token_blacklisted, blacklist_token_record
from src.config import JWT_SECRET, ACCESS_TOKEN_EXPIRY, REFRESH_TOKEN_EXPIRY

async def authenticate_user(username: str, password: str) -> dict | None:
    user = await get_user_by_username(username)
    if not user:
        return None
    # Verify password hash
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    if not hmac.compare_digest(password_hash, user.password_hash):
        return None

    now = datetime.datetime.utcnow()
    access_payload = {
        "sub": user.id,
        "exp": now + datetime.timedelta(seconds=ACCESS_TOKEN_EXPIRY),
        "iat": now
    }
    access_token = jwt.encode(access_payload, JWT_SECRET, algorithm="HS256")

    refresh_payload = {
        "sub": user.id,
        "exp": now + datetime.timedelta(seconds=REFRESH_TOKEN_EXPIRY),
        "iat": now
    }
    refresh_token = jwt.encode(refresh_payload, JWT_SECRET, algorithm="HS256")

    await store_refresh_token(refresh_token, user.id, now + datetime.timedelta(seconds=REFRESH_TOKEN_EXPIRY))

    return {
        "access_token": access_token,
        "refresh_token": refresh_token
    }

async def refresh_tokens(refresh_token: str) -> dict | None:
    try:
        payload = jwt.decode(refresh_token, JWT_SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

    if await is_token_blacklisted(refresh_token):
        return None

    user_id = payload.get("sub")
    if not user_id:
        return None

    # Revoke old refresh token
    await revoke_refresh_token(refresh_token)
    await blacklist_token_record(refresh_token)

    now = datetime.datetime.utcnow()
    access_payload = {
        "sub": user_id,
        "exp": now + datetime.timedelta(seconds=ACCESS_TOKEN_EXPIRY),
        "iat": now
    }
    access_token = jwt.encode(access_payload, JWT_SECRET, algorithm="HS256")

    refresh_payload = {
        "sub": user_id,
        "exp": now + datetime.timedelta(seconds=REFRESH_TOKEN_EXPIRY),
        "iat": now
    }
    new_refresh_token = jwt.encode(refresh_payload, JWT_SECRET, algorithm="HS256")

    await store_refresh_token(new_refresh_token, user_id, now + datetime.timedelta(seconds=REFRESH_TOKEN_EXPIRY))

    return {
        "access_token": access_token,
        "refresh_token": new_refresh_token
    }

async def blacklist_token(token: str) -> None:
    await blacklist_token_record(token)

async def verify_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

    if await is_token_blacklisted(token):
        return None

    return payload
