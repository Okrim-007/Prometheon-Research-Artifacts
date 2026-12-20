from src.models import UserModel, RefreshTokenModel, BlacklistedTokenModel
from src.auth import hash_password, verify_password
from src.tokens import (
    generate_access_token,
    generate_refresh_token,
    validate_access_token,
    validate_refresh_token,
    extract_claims
)
from datetime import datetime

def register_user(username, password):
    if not username or not password:
        return {'success': False, 'error': 'Username and password required'}
    
    if len(password) < 8:
        return {'success': False, 'error': 'Password must be at least 8 characters'}
    
    password_hash = hash_password(password)
    user_id = UserModel.create(username, password_hash)
    
    if user_id is None:
        return {'success': False, 'error': 'Username already exists'}
    
    return {'success': True, 'user_id': user_id, 'username': username}

def login_user(username, password):
    user = UserModel.get_by_username(username)
    
    if not user:
        return {'success': False, 'error': 'Invalid credentials'}
    
    if not verify_password(password, user['password_hash']):
        return {'success': False, 'error': 'Invalid credentials'}
    
    access_token = generate_access_token(user['id'], user['username'])
    refresh_token, refresh_jti, refresh_expires = generate_refresh_token(user['id'], user['username'])
    
    RefreshTokenModel.create(user['id'], refresh_jti, refresh_expires)
    
    return {
        'success': True,
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user_id': user['id'],
        'username': user['username']
    }

def refresh_tokens(refresh_token):
    payload = validate_refresh_token(refresh_token)
    
    if not payload:
        return {'success': False, 'error': 'Invalid or expired refresh token'}
    
    jti = payload.get('jti')
    stored_token = RefreshTokenModel.get_by_jti(jti)
    
    if not stored_token:
        return {'success': False, 'error': 'Refresh token not found or already used'}
    
    user_id = payload.get('sub')
    username = payload.get('username')
    
    RefreshTokenModel.delete_by_jti(jti)
    
    new_access_token = generate_access_token(user_id, username)
    new_refresh_token, new_refresh_jti, new_refresh_expires = generate_refresh_token(user_id, username)
    
    RefreshTokenModel.create(user_id, new_refresh_jti, new_refresh_expires)
    
    return {
        'success': True,
        'access_token': new_access_token,
        'refresh_token': new_refresh_token
    }

def revoke_tokens(user_id, access_token=None):
    RefreshTokenModel.delete_by_user_id(user_id)
    
    if access_token:
        claims = extract_claims(access_token)
        if claims and claims.get('jti'):
            BlacklistedTokenModel.create(claims['jti'])
    
    return {'success': True, 'message': 'All tokens revoked'}

def authorize_request(access_token):
    payload = validate_access_token(access_token)
    
    if not payload:
        return {'success': False, 'error': 'Invalid or expired access token'}
    
    jti = payload.get('jti')
    if BlacklistedTokenModel.is_blacklisted(jti):
        return {'success': False, 'error': 'Token has been revoked'}
    
    return {
        'success': True,
        'user_id': payload.get('sub'),
        'username': payload.get('username')
    }
