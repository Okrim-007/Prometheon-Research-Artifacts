from datetime import datetime, timedelta, timezone
from src.models import User, RefreshToken, TokenBlacklist, Session
from src.crypto import hash_password, verify_password, generate_jwt_token, validate_jwt_token, hash_token, generate_token_string
from src.config import REFRESH_TOKEN_EXPIRY_DAYS

def register_user(username: str, password: str) -> dict:
    """Register new user."""
    if User.get_by_username(username):
        raise ValueError('Username already exists')
    
    password_hash = hash_password(password)
    user = User.create(username, password_hash)
    return {'user_id': user.id, 'username': user.username}

def login_user(username: str, password: str) -> dict:
    """Authenticate user and issue tokens."""
    user = User.get_by_username(username)
    if not user or not verify_password(password, user.password_hash):
        raise ValueError('Invalid credentials')
    
    access_token = generate_jwt_token(user.id, 'access')
    refresh_token_string = generate_token_string()
    refresh_token_hash = hash_token(refresh_token_string)
    expires_at = (datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
    
    RefreshToken.create(user.id, refresh_token_hash, expires_at)
    Session.create(user.id, refresh_token_hash)
    
    return {
        'access_token': access_token,
        'refresh_token': refresh_token_string,
        'token_type': 'Bearer'
    }

def refresh_access_token(refresh_token: str) -> dict:
    """Issue new access token using refresh token."""
    refresh_token_hash = hash_token(refresh_token)
    token_record = RefreshToken.get_by_hash(refresh_token_hash)
    
    if not token_record or token_record.revoked:
        raise ValueError('Invalid or revoked refresh token')
    
    expires_at_dt = datetime.fromisoformat(token_record.expires_at)
    if datetime.now(timezone.utc) > expires_at_dt:
        raise ValueError('Refresh token expired')
    
    new_access_token = generate_jwt_token(token_record.user_id, 'access')
    new_refresh_token_string = generate_token_string()
    new_refresh_token_hash = hash_token(new_refresh_token_string)
    new_expires_at = (datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
    
    token_record.revoke()
    RefreshToken.create(token_record.user_id, new_refresh_token_hash, new_expires_at)
    Session.create(token_record.user_id, new_refresh_token_hash)
    
    return {
        'access_token': new_access_token,
        'refresh_token': new_refresh_token_string,
        'token_type': 'Bearer'
    }

def logout_user(access_token: str):
    """Blacklist access token on logout."""
    payload = validate_jwt_token(access_token)
    token_hash = hash_token(access_token)
    expires_at = datetime.fromtimestamp(payload['exp'], tz=timezone.utc).isoformat()
    TokenBlacklist.create(token_hash, expires_at)

def validate_token(access_token: str) -> dict:
    """Validate access token and return payload."""
    token_hash = hash_token(access_token)
    if TokenBlacklist.is_blacklisted(token_hash):
        raise ValueError('Token is blacklisted')
    
    payload = validate_jwt_token(access_token)
    if payload.get('token_type') != 'access':
        raise ValueError('Invalid token type')
    
    return payload

def blacklist_token(token: str):
    """Add token to blacklist."""
    payload = validate_jwt_token(token)
    token_hash = hash_token(token)
    expires_at = datetime.fromtimestamp(payload['exp'], tz=timezone.utc).isoformat()
    TokenBlacklist.create(token_hash, expires_at)
