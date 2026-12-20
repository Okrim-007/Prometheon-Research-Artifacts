import datetime
from src.models import UserModel, RefreshTokenModel, TokenBlacklistModel, SessionModel
from src.crypto import (
    hash_password, verify_password, generate_access_token,
    generate_refresh_token, verify_token, hash_token
)
from src.config import ACCESS_TOKEN_EXPIRY_MINUTES, REFRESH_TOKEN_EXPIRY_DAYS

def register_user(username, email, password):
    if UserModel.get_by_username(username):
        return {'success': False, 'error': 'Username already exists'}
    
    password_hash = hash_password(password)
    user_id = UserModel.create(username, email, password_hash)
    
    if user_id:
        return {'success': True, 'user_id': user_id}
    return {'success': False, 'error': 'Failed to create user'}

def login_user(username, password, ip_address=None, user_agent=None):
    user = UserModel.get_by_username(username)
    if not user:
        return {'success': False, 'error': 'Invalid credentials'}
    
    if not verify_password(password, user['password_hash']):
        return {'success': False, 'error': 'Invalid credentials'}
    
    access_token = generate_access_token(user['id'], ACCESS_TOKEN_EXPIRY_MINUTES)
    refresh_token = generate_refresh_token(user['id'], REFRESH_TOKEN_EXPIRY_DAYS)
    
    refresh_token_hash = hash_token(refresh_token)
    expires_at = datetime.datetime.utcnow() + datetime.timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    RefreshTokenModel.create(user['id'], refresh_token_hash, expires_at)
    
    session_id = SessionModel.create(user['id'], refresh_token_hash, ip_address, user_agent)
    
    return {
        'success': True,
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user_id': user['id']
    }

def refresh_access_token(refresh_token):
    payload = verify_token(refresh_token)
    if not payload or payload.get('type') != 'refresh':
        return {'success': False, 'error': 'Invalid refresh token'}
    
    token_hash = hash_token(refresh_token)
    if TokenBlacklistModel.is_blacklisted(token_hash):
        return {'success': False, 'error': 'Token has been revoked'}
    
    rt_record = RefreshTokenModel.get_by_hash(token_hash)
    if not rt_record:
        return {'success': False, 'error': 'Refresh token not found'}
    
    user_id = payload['user_id']
    new_access_token = generate_access_token(user_id, ACCESS_TOKEN_EXPIRY_MINUTES)
    new_refresh_token = generate_refresh_token(user_id, REFRESH_TOKEN_EXPIRY_DAYS)
    
    new_refresh_token_hash = hash_token(new_refresh_token)
    expires_at = datetime.datetime.utcnow() + datetime.timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    RefreshTokenModel.create(user_id, new_refresh_token_hash, expires_at)
    
    RefreshTokenModel.delete_by_hash(token_hash)
    TokenBlacklistModel.add(token_hash, datetime.datetime.fromisoformat(str(payload['exp'])))
    
    SessionModel.update_activity(new_refresh_token_hash)
    
    return {
        'success': True,
        'access_token': new_access_token,
        'refresh_token': new_refresh_token
    }

def logout_user(refresh_token):
    payload = verify_token(refresh_token)
    if not payload:
        return {'success': False, 'error': 'Invalid token'}
    
    token_hash = hash_token(refresh_token)
    RefreshTokenModel.delete_by_hash(token_hash)
    
    if payload.get('exp'):
        TokenBlacklistModel.add(token_hash, datetime.datetime.utcfromtimestamp(payload['exp']))
    
    return {'success': True}

def validate_token(access_token):
    payload = verify_token(access_token)
    if not payload or payload.get('type') != 'access':
        return {'valid': False, 'error': 'Invalid access token'}
    
    user_id = payload.get('user_id')
    user = UserModel.get_by_id(user_id)
    if not user:
        return {'valid': False, 'error': 'User not found'}
    
    return {'valid': True, 'user_id': user_id, 'user': dict(user)}
