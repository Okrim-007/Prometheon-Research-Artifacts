from datetime import datetime, timedelta
from typing import Optional, Dict, Any, Tuple
import secrets
from src.models import UserModel, RefreshTokenModel, BlacklistedTokenModel
from src.crypto import hash_password, verify_password, hash_token
from src.jwt_handler import (
    generate_access_token,
    generate_refresh_token,
    verify_token,
    extract_claims,
    extract_jti
)

class AuthService:
    """Business logic for authentication flows."""
    
    def __init__(self, jwt_secret: str, access_expiry_minutes: int, refresh_expiry_days: int):
        self.jwt_secret = jwt_secret
        self.access_expiry_minutes = access_expiry_minutes
        self.refresh_expiry_days = refresh_expiry_days
    
    def register(self, username: str, password: str) -> Tuple[bool, Optional[str]]:
        """Register a new user."""
        if not username or not password:
            return False, "Username and password are required"
        
        if len(password) < 6:
            return False, "Password must be at least 6 characters"
        
        # Generate salt and hash password
        salt = secrets.token_hex(16)
        password_hash = hash_password(password, salt)
        
        # Create user
        user_id = UserModel.create(username, password_hash, salt)
        if user_id is None:
            return False, "Username already exists"
        
        return True, "User registered successfully"
    
    def login(self, username: str, password: str) -> Tuple[bool, Optional[Dict[str, str]], Optional[str]]:
        """Authenticate user and return tokens."""
        user = UserModel.get_by_username(username)
        if not user:
            return False, None, "Invalid username or password"
        
        # Verify password
        if not verify_password(password, user['salt'], user['password_hash']):
            return False, None, "Invalid username or password"
        
        # Generate tokens
        access_token = generate_access_token(
            user['id'],
            user['username'],
            self.jwt_secret,
            self.access_expiry_minutes
        )
        
        refresh_token = generate_refresh_token(
            user['id'],
            self.jwt_secret,
            self.refresh_expiry_days
        )
        
        # Store refresh token hash
        token_hash = hash_token(refresh_token)
        expires_at = datetime.utcnow() + timedelta(days=self.refresh_expiry_days)
        RefreshTokenModel.create(user['id'], token_hash, expires_at)
        
        return True, {
            'access_token': access_token,
            'refresh_token': refresh_token,
            'token_type': 'Bearer'
        }, None
    
    def refresh(self, refresh_token: str) -> Tuple[bool, Optional[Dict[str, str]], Optional[str]]:
        """Refresh access token using refresh token."""
        # Verify token signature and expiration
        if not verify_token(refresh_token, self.jwt_secret):
            return False, None, "Invalid or expired refresh token"
        
        # Extract claims
        claims = extract_claims(refresh_token)
        if not claims or claims.get('type') != 'refresh':
            return False, None, "Invalid token type"
        
        # Check if token is blacklisted
        jti = claims.get('jti')
        if jti and BlacklistedTokenModel.is_blacklisted(jti):
            return False, None, "Token has been revoked"
        
        # Verify token exists in database
        token_hash = hash_token(refresh_token)
        stored_token = RefreshTokenModel.get_by_token_hash(token_hash)
        if not stored_token:
            return False, None, "Token not found"
        
        user_id = int(claims['sub'])
        user = UserModel.get_by_id(user_id)
        if not user:
            return False, None, "User not found"
        
        # Generate new tokens
        new_access_token = generate_access_token(
            user['id'],
            user['username'],
            self.jwt_secret,
            self.access_expiry_minutes
        )
        
        new_refresh_token = generate_refresh_token(
            user['id'],
            self.jwt_secret,
            self.refresh_expiry_days
        )
        
        # Invalidate old refresh token and store new one
        RefreshTokenModel.delete_by_token_hash(token_hash)
        new_token_hash = hash_token(new_refresh_token)
        expires_at = datetime.utcnow() + timedelta(days=self.refresh_expiry_days)
        RefreshTokenModel.create(user['id'], new_token_hash, expires_at)
        
        return True, {
            'access_token': new_access_token,
            'refresh_token': new_refresh_token,
            'token_type': 'Bearer'
        }, None
    
    def revoke(self, refresh_token: str) -> Tuple[bool, Optional[str]]:
        """Revoke a refresh token."""
        # Verify token
        if not verify_token(refresh_token, self.jwt_secret):
            return False, "Invalid or expired refresh token"
        
        claims = extract_claims(refresh_token)
        if not claims or claims.get('type') != 'refresh':
            return False, "Invalid token type"
        
        # Delete from database
        token_hash = hash_token(refresh_token)
        deleted = RefreshTokenModel.delete_by_token_hash(token_hash)
        
        # Add to blacklist
        jti = claims.get('jti')
        if jti:
            exp = claims.get('exp')
            if exp:
                expires_at = datetime.utcfromtimestamp(exp)
                BlacklistedTokenModel.create(jti, expires_at)
        
        if deleted:
            return True, "Token revoked successfully"
        return False, "Token not found"
    
    def verify_access_token(self, access_token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
        """Verify an access token and return user info."""
        # Verify token signature and expiration
        if not verify_token(access_token, self.jwt_secret):
            return False, None, "Invalid or expired access token"
        
        # Extract claims
        claims = extract_claims(access_token)
        if not claims or claims.get('type') != 'access':
            return False, None, "Invalid token type"
        
        # Check if token is blacklisted
        jti = claims.get('jti')
        if jti and BlacklistedTokenModel.is_blacklisted(jti):
            return False, None, "Token has been revoked"
        
        user_id = int(claims['sub'])
        user = UserModel.get_by_id(user_id)
        if not user:
            return False, None, "User not found"
        
        return True, {
            'user_id': user['id'],
            'username': user['username']
        }, None
