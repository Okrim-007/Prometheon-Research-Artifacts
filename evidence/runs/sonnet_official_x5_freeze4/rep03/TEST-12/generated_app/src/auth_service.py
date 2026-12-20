from src.models import UserModel, RefreshTokenModel, BlacklistedTokenModel
from src.crypto import hash_password, verify_password, hash_token
from src.jwt_handler import generate_access_token, generate_refresh_token, verify_token, extract_claims
from datetime import datetime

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
        refresh_token, jti, expires_at = generate_refresh_token(user['id'], user['username'])
        
        token_hash = hash_token(refresh_token)
        RefreshTokenModel.create(user['id'], token_hash, jti, expires_at)
        
        return {
            'success': True,
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user_id': user['id'],
            'username': user['username']
        }
    
    @staticmethod
    def refresh(refresh_token: str) -> dict:
        if not verify_token(refresh_token):
            return {'success': False, 'error': 'Invalid or expired refresh token'}
        
        try:
            claims = extract_claims(refresh_token)
        except Exception:
            return {'success': False, 'error': 'Invalid token format'}
        
        if claims.get('type') != 'refresh':
            return {'success': False, 'error': 'Token is not a refresh token'}
        
        jti = claims.get('jti')
        if BlacklistedTokenModel.is_blacklisted(jti):
            return {'success': False, 'error': 'Token has been revoked'}
        
        stored_token = RefreshTokenModel.get_by_jti(jti)
        if not stored_token:
            return {'success': False, 'error': 'Token not found'}
        
        token_hash = hash_token(refresh_token)
        if token_hash != stored_token['token_hash']:
            return {'success': False, 'error': 'Token mismatch'}
        
        user_id = int(claims['sub'])
        username = claims['username']
        
        RefreshTokenModel.delete_by_jti(jti)
        BlacklistedTokenModel.create(jti)
        
        new_access_token = generate_access_token(user_id, username)
        new_refresh_token, new_jti, new_expires_at = generate_refresh_token(user_id, username)
        
        new_token_hash = hash_token(new_refresh_token)
        RefreshTokenModel.create(user_id, new_token_hash, new_jti, new_expires_at)
        
        return {
            'success': True,
            'access_token': new_access_token,
            'refresh_token': new_refresh_token
        }
    
    @staticmethod
    def revoke(refresh_token: str) -> dict:
        if not verify_token(refresh_token):
            return {'success': False, 'error': 'Invalid token'}
        
        try:
            claims = extract_claims(refresh_token)
        except Exception:
            return {'success': False, 'error': 'Invalid token format'}
        
        jti = claims.get('jti')
        
        RefreshTokenModel.delete_by_jti(jti)
        BlacklistedTokenModel.create(jti)
        
        return {'success': True, 'message': 'Token revoked successfully'}
    
    @staticmethod
    def verify_access_token(access_token: str) -> dict:
        if not verify_token(access_token):
            return {'success': False, 'error': 'Invalid or expired access token'}
        
        try:
            claims = extract_claims(access_token)
        except Exception:
            return {'success': False, 'error': 'Invalid token format'}
        
        if claims.get('type') != 'access':
            return {'success': False, 'error': 'Token is not an access token'}
        
        jti = claims.get('jti')
        if BlacklistedTokenModel.is_blacklisted(jti):
            return {'success': False, 'error': 'Token has been revoked'}
        
        return {
            'success': True,
            'user_id': int(claims['sub']),
            'username': claims['username']
        }
