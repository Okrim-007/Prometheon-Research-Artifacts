from datetime import datetime, timedelta
from src.models import UserModel, RefreshTokenModel, BlacklistedTokenModel
from src.crypto import hash_password, verify_password, hash_token
from src.jwt_handler import generate_access_token, generate_refresh_token, verify_token
from src.config import REFRESH_TOKEN_EXPIRATION

class AuthService:
    @staticmethod
    def register(username: str, password: str) -> dict:
        existing_user = UserModel.get_by_username(username)
        if existing_user:
            return {'success': False, 'error': 'Username already exists'}
        
        password_hash = hash_password(password)
        user_id = UserModel.create(username, password_hash)
        
        return {'success': True, 'user_id': user_id, 'username': username}
    
    @staticmethod
    def login(username: str, password: str) -> dict:
        user = UserModel.get_by_username(username)
        if not user:
            return {'success': False, 'error': 'Invalid credentials'}
        
        if not verify_password(password, user['password_hash']):
            return {'success': False, 'error': 'Invalid credentials'}
        
        access_token = generate_access_token(user['id'], user['username'])
        refresh_token = generate_refresh_token(user['id'])
        
        token_hash = hash_token(refresh_token)
        expires_at = (datetime.utcnow() + timedelta(seconds=REFRESH_TOKEN_EXPIRATION)).isoformat()
        RefreshTokenModel.create(user['id'], token_hash, expires_at)
        
        return {
            'success': True,
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user_id': user['id'],
            'username': user['username']
        }
    
    @staticmethod
    def refresh(refresh_token: str) -> dict:
        payload = verify_token(refresh_token)
        if not payload:
            return {'success': False, 'error': 'Invalid or expired refresh token'}
        
        if payload.get('type') != 'refresh':
            return {'success': False, 'error': 'Invalid token type'}
        
        token_hash = hash_token(refresh_token)
        stored_token = RefreshTokenModel.get_by_hash(token_hash)
        
        if not stored_token:
            return {'success': False, 'error': 'Refresh token not found'}
        
        user_id = int(payload['sub'])
        user = UserModel.get_by_id(user_id)
        
        if not user:
            return {'success': False, 'error': 'User not found'}
        
        RefreshTokenModel.delete_by_hash(token_hash)
        
        new_access_token = generate_access_token(user['id'], user['username'])
        new_refresh_token = generate_refresh_token(user['id'])
        
        new_token_hash = hash_token(new_refresh_token)
        expires_at = (datetime.utcnow() + timedelta(seconds=REFRESH_TOKEN_EXPIRATION)).isoformat()
        RefreshTokenModel.create(user['id'], new_token_hash, expires_at)
        
        return {
            'success': True,
            'access_token': new_access_token,
            'refresh_token': new_refresh_token
        }
    
    @staticmethod
    def logout(access_token: str) -> dict:
        payload = verify_token(access_token)
        if not payload:
            return {'success': False, 'error': 'Invalid token'}
        
        jti = payload.get('jti')
        if jti:
            BlacklistedTokenModel.create(jti)
        
        user_id = int(payload['sub'])
        RefreshTokenModel.delete_by_user_id(user_id)
        
        return {'success': True}
    
    @staticmethod
    def verify_access_token(access_token: str) -> dict:
        payload = verify_token(access_token)
        if not payload:
            return {'success': False, 'error': 'Invalid or expired token'}
        
        jti = payload.get('jti')
        if jti and BlacklistedTokenModel.is_blacklisted(jti):
            return {'success': False, 'error': 'Token has been revoked'}
        
        return {'success': True, 'payload': payload}
