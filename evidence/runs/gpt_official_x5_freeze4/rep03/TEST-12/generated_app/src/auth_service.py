import hashlib
import jwt
from datetime import datetime, timedelta
from src.persistence import get_user_by_username, store_jwt_token, store_refresh_token, revoke_refresh_token, add_blacklisted_token, is_token_blacklisted
from src.models import JWTToken, RefreshToken, BlacklistedToken

# Secret key for JWT encoding/decoding
JWT_SECRET = 'your-very-secret-key'
JWT_ALGORITHM = 'HS256'
JWT_EXP_DELTA_SECONDS = 900  # 15 minutes
REFRESH_EXP_DELTA_DAYS = 7


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def authenticate_user(username: str, password: str) -> dict | None:
    user = get_user_by_username(username)
    if not user:
        return None
    if user.password_hash != _hash_password(password):
        return None

    now = datetime.utcnow()
    jwt_exp = now + timedelta(seconds=JWT_EXP_DELTA_SECONDS)
    refresh_exp = now + timedelta(days=REFRESH_EXP_DELTA_DAYS)

    jwt_payload = {
        'user_id': user.id,
        'exp': jwt_exp
    }
    jwt_token_str = jwt.encode(jwt_payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    refresh_payload = {
        'user_id': user.id,
        'exp': refresh_exp
    }
    refresh_token_str = jwt.encode(refresh_payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    jwt_token = JWTToken(token=jwt_token_str, user_id=user.id, expires_at=jwt_exp)
    refresh_token = RefreshToken(token=refresh_token_str, user_id=user.id, expires_at=refresh_exp, revoked=False)

    store_jwt_token(jwt_token)
    store_refresh_token(refresh_token)

    return {
        'access_token': jwt_token_str,
        'refresh_token': refresh_token_str
    }


def refresh_tokens(refresh_token_str: str) -> dict | None:
    try:
        payload = jwt.decode(refresh_token_str, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

    user_id = payload.get('user_id')
    if user_id is None:
        return None

    # Check if refresh token is revoked or blacklisted
    if is_token_blacklisted(refresh_token_str):
        return None

    # Revoke old refresh token
    revoke_refresh_token(refresh_token_str)

    now = datetime.utcnow()
    jwt_exp = now + timedelta(seconds=JWT_EXP_DELTA_SECONDS)
    refresh_exp = now + timedelta(days=REFRESH_EXP_DELTA_DAYS)

    jwt_payload = {
        'user_id': user_id,
        'exp': jwt_exp
    }
    new_jwt_token_str = jwt.encode(jwt_payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    refresh_payload = {
        'user_id': user_id,
        'exp': refresh_exp
    }
    new_refresh_token_str = jwt.encode(refresh_payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    jwt_token = JWTToken(token=new_jwt_token_str, user_id=user_id, expires_at=jwt_exp)
    refresh_token = RefreshToken(token=new_refresh_token_str, user_id=user_id, expires_at=refresh_exp, revoked=False)

    store_jwt_token(jwt_token)
    store_refresh_token(refresh_token)

    return {
        'access_token': new_jwt_token_str,
        'refresh_token': new_refresh_token_str
    }


def blacklist_token(token_str: str) -> None:
    blacklisted_at = datetime.utcnow()
    blacklisted_token = BlacklistedToken(token=token_str, blacklisted_at=blacklisted_at)
    add_blacklisted_token(blacklisted_token)


def validate_token(token_str: str) -> bool:
    if is_token_blacklisted(token_str):
        return False
    try:
        jwt.decode(token_str, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return True
    except jwt.ExpiredSignatureError:
        return False
    except jwt.InvalidTokenError:
        return False
