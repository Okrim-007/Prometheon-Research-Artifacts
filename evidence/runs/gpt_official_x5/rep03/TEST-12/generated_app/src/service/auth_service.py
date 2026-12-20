import datetime
from typing import Optional, Tuple
import hashlib

from persistence.user_repo import get_user_by_username
from persistence.token_repo import store_refresh_token, revoke_refresh_token, is_refresh_token_revoked, add_blacklisted_token, is_token_blacklisted
from utils.jwt_utils import create_access_token, decode_token, validate_token

REFRESH_TOKEN_EXPIRE_DAYS = 7


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def authenticate_user(username: str, password: str) -> Optional[Tuple[str, str]]:
    user = get_user_by_username(username)
    if not user:
        return None
    hashed = _hash_password(password)
    if hashed != user['password_hash']:
        return None
    access_token = create_access_token({'sub': username})
    refresh_token = create_access_token(
        {'sub': username, 'type': 'refresh'},
        expires_delta=datetime.timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    )
    expires_at = int((datetime.datetime.utcnow() + datetime.timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)).timestamp())
    store_refresh_token(refresh_token, user['id'], expires_at)
    return access_token, refresh_token


def refresh_tokens(refresh_token: str) -> Optional[Tuple[str, str]]:
    if is_refresh_token_revoked(refresh_token):
        return None
    payload = decode_token(refresh_token)
    if not payload or payload.get('type') != 'refresh':
        return None
    username = payload.get('sub')
    if not username:
        return None
    # Revoke old refresh token
    revoke_refresh_token(refresh_token)
    # Issue new tokens
    access_token = create_access_token({'sub': username})
    new_refresh_token = create_access_token(
        {'sub': username, 'type': 'refresh'},
        expires_delta=datetime.timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    )
    expires_at = int((datetime.datetime.utcnow() + datetime.timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)).timestamp())
    user = get_user_by_username(username)
    if not user:
        return None
    store_refresh_token(new_refresh_token, user['id'], expires_at)
    return access_token, new_refresh_token


def revoke_token(token: str) -> None:
    # Blacklist access token
    add_blacklisted_token(token)
    # Also revoke refresh token if it is one
    payload = decode_token(token)
    if payload and payload.get('type') == 'refresh':
        revoke_refresh_token(token)


def is_token_blacklisted(token: str) -> bool:
    return is_token_blacklisted(token)
