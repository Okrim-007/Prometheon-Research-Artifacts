from datetime import datetime
from src.models import UserModel, RefreshTokenModel, TokenBlacklistModel, SessionModel
from src.crypto import (
    hash_password, verify_password, generate_access_token,
    generate_refresh_token, verify_token, hash_token
)

def register_user(username: str, email: str, password: str) -> dict:
    if UserModel.get_by_username(username):
        return {'success': False, 'error': 'Username already exists'}
    if UserModel.get_by_email(email):
        return {'success': False, 'error': 'Email already exists'}
    
    password_hash = hash_password(password)
    user_id = UserModel.create(username, email, password_hash)
    return {'success': True, 'user_id': user_id}

def login_user(username: str, password: str, ip_address: str = None, user_agent: str = None) -> dict:
    user = UserModel.get_by_username(username)
    if not user or not verify_password(password, user['password_hash']):
        return {'success': False, 'error': 'Invalid credentials'}
    
    user_id = user['id']
    access_token = generate_access_token(user_id)
    refresh_token = generate_refresh_token(user_id)
    
    refresh_token_hash = hash_token(refresh_token)
    RefreshTokenModel.create(user_id, refresh_token_hash)
    SessionModel.create(user_id, refresh_token_hash, ip_address, user_agent)
    
    return {
        'success': True,
        'user_id': user_id,
        'access_token': access_token,
        'refresh_token': refresh_token
    }

def refresh_access_token(refresh_token: str) -> dict:
    payload = verify_token(refresh_token, token_type='refresh')
    if not payload:
        return {'success': False, 'error': 'Invalid or expired refresh token'}
    
    user_id = payload['user_id']
    refresh_token_hash = hash_token(refresh_token)
    
    token_record = RefreshTokenModel.get_by_hash(refresh_token_hash)
    if not token_record:
        return {'success': False, 'error': 'Refresh token not found'}
    
    RefreshTokenModel.delete_by_hash(refresh_token_hash)
    
    new_access_token = generate_access_token(user_id)
    new_refresh_token = generate_refresh_token(user_id)
    new_refresh_token_hash = hash_token(new_refresh_token)
    
    RefreshTokenModel.create(user_id, new_refresh_token_hash)
    SessionModel.create(user_id, new_refresh_token_hash)
    
    return {
        'success': True,
        'access_token': new_access_token,
        'refresh_token': new_refresh_token
    }

def logout_user(refresh_token: str) -> dict:
    payload = verify_token(refresh_token, token_type='refresh')
    if not payload:
        return {'success': False, 'error': 'Invalid refresh token'}
    
    refresh_token_hash = hash_token(refresh_token)
    RefreshTokenModel.delete_by_hash(refresh_token_hash)
    
    return {'success': True}

def validate_token(access_token: str) -> dict:
    payload = verify_token(access_token, token_type='access')
    if not payload:
        return {'valid': False}
    
    access_token_hash = hash_token(access_token)
    if TokenBlacklistModel.is_blacklisted(access_token_hash):
        return {'valid': False}
    
    user = UserModel.get_by_id(payload['user_id'])
    if not user:
        return {'valid': False}
    
    return {'valid': True, 'user_id': payload['user_id']}
