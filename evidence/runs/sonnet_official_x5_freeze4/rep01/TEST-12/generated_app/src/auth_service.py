from src.models import UserModel, RefreshTokenModel, BlacklistedTokenModel
from src.crypto import hash_password, verify_password, hash_token
from src.jwt_handler import generate_access_token, generate_refresh_token, verify_token, extract_claims
from datetime import datetime, timedelta
from src.config import Config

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
        refresh_token, jti = generate_refresh_token(user['id'], user['username'])
        
        token_hash = hash_token(refresh_token)
        expires_at = (datetime.utcnow() + timedelta(days=Config.REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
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
            return {'success': False, 'error': 'Invalid or expired token'}
        
        claims = extract_claims(refresh_token)
        jti = claims.get('jti')
        token_type = claims.get('type')
        
        if token_type != 'refresh':
            return {'success': False, 'error': 'Not a refresh token'}
        
        if BlacklistedTokenModel.is_blacklisted(jti):
            return {'success': False, 'error': 'Token has been revoked'}
        
        stored_token = RefreshTokenModel.get_by_jti(jti)
        if not stored_token:
            return {'success': False, 'error': 'Token not found'}
        
        if stored_token['revoked']:
            return {'success': False, 'error': 'Token has been revoked'}
        
        user_id = int(claims.get('sub'))
        username = claims.get('username')
        
        RefreshTokenModel.revoke(jti)
        
        new_access_token = generate_access_token(user_id, username)
        new_refresh_token, new_jti = generate_refresh_token(user_id, username)
        
        token_hash = hash_token(new_refresh_token)
        expires_at = (datetime.utcnow() + timedelta(days=Config.REFRESH_TOKEN_EXPIRY_DAYS)).isoformat()
        RefreshTokenModel.create(user_id, token_hash, new_jti, expires_at)
        
        return {
            'success': True,
            'access_token': new_access_token,
            'refresh_token': new_refresh_token
        }
    
    @staticmethod
    def revoke_refresh_token(refresh_token: str) -> dict:
        if not verify_token(refresh_token):
            return {'success': False, 'error': 'Invalid token'}
        
        claims = extract_claims(refresh_token)
        jti = claims.get('jti')
        
        RefreshTokenModel.revoke(jti)
        
        return {'success': True, 'message': 'Token revoked'}
    
    @staticmethod
    def revoke_access_token(access_token: str) -> dict:
        if not verify_token(access_token):
            return {'success': False, 'error': 'Invalid token'}
        
        claims = extract_claims(access_token)
        jti = claims.get('jti')
        exp = claims.get('exp')
        
        if exp:
            expires_at = datetime.utcfromtimestamp(exp).isoformat()
        else:
            expires_at = (datetime.utcnow() + timedelta(minutes=Config.ACCESS_TOKEN_EXPIRY_MINUTES)).isoformat()
        
        BlacklistedTokenModel.add(jti, expires_at)
        
        return {'success': True, 'message': 'Token revoked'}
    
    @staticmethod
    def verify_access_token(access_token: str) -> dict:
        if not verify_token(access_token):
            return {'success': False, 'error': 'Invalid or expired token'}
        
        claims = extract_claims(access_token)
        jti = claims.get('jti')
        token_type = claims.get('type')
        
        if token_type != 'access':
            return {'success': False, 'error': 'Not an access token'}
        
        if BlacklistedTokenModel.is_blacklisted(jti):
            return {'success': False, 'error': 'Token has been revoked'}
        
        return {
            'success': True,
            'user_id': int(claims.get('sub')),
            'username': claims.get('username')
        }
