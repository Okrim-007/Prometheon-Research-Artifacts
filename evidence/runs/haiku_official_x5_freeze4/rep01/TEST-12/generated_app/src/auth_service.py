from datetime import datetime, timedelta
from src.models import User, RefreshToken, TokenBlacklist
from src.jwt_handler import (
    generate_access_token, generate_refresh_token, validate_token,
    get_token_hash, REFRESH_TOKEN_EXPIRY_DAYS
)

def register_user(username, password):
    if not username or not password:
        return {'success': False, 'error': 'Username and password required'}
    
    user = User.create(username, password)
    if not user:
        return {'success': False, 'error': 'Username already exists'}
    
    return {'success': True, 'user_id': user['id'], 'username': user['username']}

def login_user(username, password):
    user = User.get_by_username(username)
    if not user:
        return {'success': False, 'error': 'Invalid credentials'}
    
    if not User.verify_password(password, user['password_hash']):
        return {'success': False, 'error': 'Invalid credentials'}
    
    access_token = generate_access_token(user['id'], user['username'])
    refresh_token, token_string = generate_refresh_token(user['id'])
    
    token_hash = get_token_hash(refresh_token)
    expires_at = (datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
    RefreshToken.create(user['id'], token_hash, expires_at)
    
    return {
        'success': True,
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user_id': user['id']
    }

def refresh_access_token(refresh_token):
    claims = validate_token(refresh_token)
    if not claims or claims.get('type') != 'refresh':
        return {'success': False, 'error': 'Invalid refresh token'}
    
    token_hash = get_token_hash(refresh_token)
    stored_token = RefreshToken.get_by_hash(token_hash)
    if not stored_token:
        return {'success': False, 'error': 'Refresh token not found'}
    
    user_id = claims['user_id']
    user = User.get_by_username(claims.get('username', ''))
    if not user:
        return {'success': False, 'error': 'User not found'}
    
    RefreshToken.delete(token_hash)
    TokenBlacklist.add(token_hash, stored_token['expires_at'])
    
    new_access_token = generate_access_token(user_id, user['username'])
    new_refresh_token, _ = generate_refresh_token(user_id)
    new_token_hash = get_token_hash(new_refresh_token)
    new_expires_at = (datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
    RefreshToken.create(user_id, new_token_hash, new_expires_at)
    
    return {
        'success': True,
        'access_token': new_access_token,
        'refresh_token': new_refresh_token
    }

def logout_user(refresh_token):
    token_hash = get_token_hash(refresh_token)
    stored_token = RefreshToken.get_by_hash(token_hash)
    if stored_token:
        RefreshToken.delete(token_hash)
        TokenBlacklist.add(token_hash, stored_token['expires_at'])
    return {'success': True}

def is_token_blacklisted(token):
    token_hash = get_token_hash(token)
    return TokenBlacklist.is_blacklisted(token_hash)

def cleanup_expired_blacklist():
    TokenBlacklist.cleanup_expired()
