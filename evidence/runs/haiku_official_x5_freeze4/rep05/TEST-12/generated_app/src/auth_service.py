from datetime import datetime
from src.models import (
    create_user, get_user_by_username, get_user_by_id,
    create_refresh_token, get_refresh_token, revoke_refresh_token,
    add_to_blacklist, is_token_blacklisted, create_session
)
from src.crypto import (
    verify_password, generate_jwt_token, verify_jwt_token,
    decode_jwt_token, generate_refresh_token_string, generate_token_hash
)

class AuthError(Exception):
    pass

def register_user(username: str, password: str) -> dict:
    """Register a new user."""
    if get_user_by_username(username):
        raise AuthError("Username already exists")
    if len(password) < 8:
        raise AuthError("Password must be at least 8 characters")
    user = create_user(username, password)
    return {"user_id": user.id, "username": user.username}

def login_user(username: str, password: str, ip_address: str = None) -> dict:
    """Authenticate user and return tokens."""
    user = get_user_by_username(username)
    if not user or not verify_password(password, user.password_hash):
        raise AuthError("Invalid username or password")
    
    access_token = generate_jwt_token(user.id)
    refresh_token_string = generate_refresh_token_string()
    refresh_token = create_refresh_token(user.id, refresh_token_string)
    
    if ip_address:
        create_session(user.id, ip_address)
    
    return {
        "user_id": user.id,
        "username": user.username,
        "access_token": access_token,
        "refresh_token": refresh_token_string,
        "token_type": "Bearer"
    }

def refresh_access_token(refresh_token_string: str) -> dict:
    """Refresh access token using refresh token."""
    token_hash = generate_token_hash(refresh_token_string)
    refresh_token = get_refresh_token(token_hash)
    
    if not refresh_token or refresh_token.revoked:
        raise AuthError("Invalid or revoked refresh token")
    
    if datetime.fromisoformat(refresh_token.expires_at) < datetime.utcnow():
        raise AuthError("Refresh token expired")
    
    user = get_user_by_id(refresh_token.user_id)
    if not user:
        raise AuthError("User not found")
    
    new_access_token = generate_jwt_token(user.id)
    revoke_refresh_token(token_hash)
    
    new_refresh_token_string = generate_refresh_token_string()
    new_refresh_token = create_refresh_token(user.id, new_refresh_token_string)
    
    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token_string,
        "token_type": "Bearer"
    }

def logout_user(access_token: str):
    """Logout user by blacklisting access token."""
    payload = decode_jwt_token(access_token)
    if not payload:
        raise AuthError("Invalid token")
    
    token_hash = generate_token_hash(access_token)
    expires_at = datetime.fromtimestamp(payload['exp']).isoformat()
    add_to_blacklist(token_hash, expires_at)

def validate_token(token: str) -> dict:
    """Validate access token."""
    if not verify_jwt_token(token):
        raise AuthError("Invalid token")
    
    token_hash = generate_token_hash(token)
    if is_token_blacklisted(token_hash):
        raise AuthError("Token has been revoked")
    
    payload = decode_jwt_token(token)
    return payload

def get_current_user(token: str):
    """Get current user from token."""
    payload = validate_token(token)
    user = get_user_by_id(payload['user_id'])
    if not user:
        raise AuthError("User not found")
    return user
