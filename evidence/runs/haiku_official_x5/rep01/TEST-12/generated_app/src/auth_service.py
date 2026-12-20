from datetime import datetime
from src.models import (
    create_user, get_user_by_username, get_user_by_id,
    create_refresh_token, get_refresh_token, revoke_refresh_token,
    add_to_blacklist, is_token_blacklisted
)
from src.crypto import (
    verify_password, generate_jwt_token, verify_jwt_token,
    decode_jwt_token, generate_token_hash
)

class AuthError(Exception):
    pass

def register_user(username: str, password: str) -> dict:
    """Register a new user."""
    if not username or not password:
        raise AuthError("Username and password required")
    if len(password) < 8:
        raise AuthError("Password must be at least 8 characters")
    
    existing_user = get_user_by_username(username)
    if existing_user:
        raise AuthError("Username already exists")
    
    user = create_user(username, password)
    return {"user_id": user.id, "username": user.username}

def login_user(username: str, password: str) -> dict:
    """Authenticate user and return tokens."""
    user = get_user_by_username(username)
    if not user or not verify_password(password, user.password_hash):
        raise AuthError("Invalid username or password")
    
    access_token = generate_jwt_token(user.id)
    refresh_token = create_refresh_token(user.id)
    
    return {
        "user_id": user.id,
        "username": user.username,
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "Bearer"
    }

def refresh_access_token(refresh_token: str) -> dict:
    """Refresh an access token using a refresh token."""
    rt = get_refresh_token(refresh_token)
    if not rt or rt.revoked:
        raise AuthError("Invalid or revoked refresh token")
    
    expires_at = datetime.fromisoformat(rt.expires_at)
    if datetime.utcnow() > expires_at:
        raise AuthError("Refresh token expired")
    
    user = get_user_by_id(rt.user_id)
    if not user:
        raise AuthError("User not found")
    
    revoke_refresh_token(refresh_token)
    new_access_token = generate_jwt_token(user.id)
    new_refresh_token = create_refresh_token(user.id)
    
    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "Bearer"
    }

def logout_user(access_token: str) -> dict:
    """Logout user by blacklisting access token."""
    payload = decode_jwt_token(access_token)
    if not payload:
        raise AuthError("Invalid token")
    
    token_hash = generate_token_hash(access_token)
    exp_timestamp = payload.get('exp')
    if exp_timestamp:
        expires_at = datetime.utcfromtimestamp(exp_timestamp).isoformat()
        add_to_blacklist(token_hash, expires_at)
    
    return {"message": "Logged out successfully"}

def validate_token(access_token: str) -> dict:
    """Validate an access token."""
    if not verify_jwt_token(access_token):
        raise AuthError("Invalid token")
    
    token_hash = generate_token_hash(access_token)
    if is_token_blacklisted(token_hash):
        raise AuthError("Token has been revoked")
    
    payload = decode_jwt_token(access_token)
    return payload

def get_current_user(access_token: str):
    """Get current user from access token."""
    payload = validate_token(access_token)
    user_id = payload.get('user_id')
    user = get_user_by_id(user_id)
    if not user:
        raise AuthError("User not found")
    return user
