import hashlib
from datetime import datetime
from src.auth import hash_password, verify_password, generate_access_token, generate_refresh_token, verify_access_token, verify_refresh_token
from src.models import UserModel, RefreshTokenModel, BlacklistedTokenModel

def register_user(username, password):
    if not username or not password:
        return {'success': False, 'error': 'Username and password required'}
    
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
    refresh_token, jti, expires_at = generate_refresh_token(user['id'], user['username'])
    
    token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
    RefreshTokenModel.create(user['id'], token_hash, expires_at)
    
    return {
        'success': True,
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user_id': user['id'],
        'username': user['username']
    }

def refresh_tokens(refresh_token):
    payload = verify_refresh_token(refresh_token)
    if not payload:
        return {'success': False, 'error': 'Invalid refresh token'}
    
    token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
    stored_token = RefreshTokenModel.get_by_token_hash(token_hash)
    
    if not stored_token:
        return {'success': False, 'error': 'Refresh token not found'}
    
    expires_at = datetime.fromisoformat(stored_token['expires_at'])
    if datetime.utcnow() > expires_at:
        RefreshTokenModel.delete_by_token_hash(token_hash)
        return {'success': False, 'error': 'Refresh token expired'}
    
    user = UserModel.get_by_id(payload['user_id'])
    if not user:
        return {'success': False, 'error': 'User not found'}
    
    RefreshTokenModel.delete_by_token_hash(token_hash)
    
    new_access_token = generate_access_token(user['id'], user['username'])
    new_refresh_token, jti, new_expires_at = generate_refresh_token(user['id'], user['username'])
    
    new_token_hash = hashlib.sha256(new_refresh_token.encode()).hexdigest()
    RefreshTokenModel.create(user['id'], new_token_hash, new_expires_at)
    
    return {
        'success': True,
        'access_token': new_access_token,
        'refresh_token': new_refresh_token
    }

def logout_user(access_token):
    payload = verify_access_token(access_token)
    if not payload:
        return {'success': False, 'error': 'Invalid access token'}
    
    jti = payload.get('jti')
    exp = payload.get('exp')
    
    if jti and exp:
        expires_at = datetime.utcfromtimestamp(exp).isoformat()
        BlacklistedTokenModel.create(jti, expires_at)
    
    RefreshTokenModel.delete_by_user_id(payload['user_id'])
    
    return {'success': True, 'message': 'Logged out successfully'}

def validate_access(access_token):
    payload = verify_access_token(access_token)
    if not payload:
        return {'success': False, 'error': 'Invalid or expired access token'}
    
    return {
        'success': True,
        'user_id': payload['user_id'],
        'username': payload['username']
    }
