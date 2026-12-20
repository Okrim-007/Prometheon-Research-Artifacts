from datetime import datetime, timedelta, timezone
from src.models import (
    create_user, get_user_by_username, get_user_by_id, create_refresh_token,
    get_refresh_token, revoke_refresh_token, add_to_blacklist, is_token_blacklisted,
    create_session
)
from src.crypto import (
    hash_password, verify_password, generate_access_token, generate_refresh_token,
    verify_token, hash_token, get_token_claims
)
from src.config import REFRESH_TOKEN_EXPIRY_DAYS

def register_user(username: str, email: str, password: str) -> dict:
    if get_user_by_username(username):
        return {'error': 'Username already exists'}
    password_hash = hash_password(password)
    user = create_user(username, email, password_hash)
    return {'user_id': user.id, 'username': user.username, 'email': user.email}

def login_user(username: str, password: str, ip_address: str) -> dict:
    user = get_user_by_username(username)
    if not user or not verify_password(password, user.password_hash):
        return {'error': 'Invalid credentials'}
    access_token = generate_access_token(user.id, user.username)
    refresh_token = generate_refresh_token(user.id)
    expires_at = (datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
    create_refresh_token(user.id, refresh_token, expires_at)
    session = create_session(user.id, ip_address)
    return {
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user_id': user.id,
        'username': user.username,
        'session_id': session.id
    }

def refresh_access_token(refresh_token: str) -> dict:
    token_hash = hash_token(refresh_token)
    rt = get_refresh_token(token_hash)
    if not rt:
        return {'error': 'Invalid refresh token'}
    expires_at = datetime.fromisoformat(rt.expires_at)
    if expires_at < datetime.now(timezone.utc):
        return {'error': 'Refresh token expired'}
    user = get_user_by_id(rt.user_id)
    if not user:
        return {'error': 'User not found'}
    revoke_refresh_token(token_hash)
    new_access_token = generate_access_token(user.id, user.username)
    new_refresh_token = generate_refresh_token(user.id)
    new_expires_at = (datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
    create_refresh_token(user.id, new_refresh_token, new_expires_at)
    return {
        'access_token': new_access_token,
        'refresh_token': new_refresh_token
    }

def logout_user(access_token: str, refresh_token: str) -> dict:
    access_hash = hash_token(access_token)
    refresh_hash = hash_token(refresh_token)
    claims = get_token_claims(access_token)
    if claims:
        expires_at = claims.get('exp')
        add_to_blacklist(access_hash, expires_at)
    revoke_refresh_token(refresh_hash)
    return {'message': 'Logged out successfully'}

def validate_token(token: str) -> dict:
    token_hash = hash_token(token)
    if is_token_blacklisted(token_hash):
        return {'error': 'Token is blacklisted'}
    claims = get_token_claims(token)
    if not claims:
        return {'error': 'Invalid token'}
    exp = claims.get('exp')
    if exp and datetime.fromisoformat(exp) < datetime.now(timezone.utc):
        return {'error': 'Token expired'}
    return {'valid': True, 'user_id': claims.get('user_id'), 'username': claims.get('username')}

def get_current_user(token: str) -> dict:
    result = validate_token(token)
    if 'error' in result:
        return result
    user_id = result.get('user_id')
    user = get_user_by_id(user_id)
    if not user:
        return {'error': 'User not found'}
    return {'user_id': user.id, 'username': user.username, 'email': user.email}
