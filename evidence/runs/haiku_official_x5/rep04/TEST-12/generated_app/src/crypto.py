import bcrypt
import jwt
import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from src.config import JWT_SECRET, JWT_ALGORITHM, ACCESS_TOKEN_EXPIRY_MINUTES, REFRESH_TOKEN_EXPIRY_DAYS, BCRYPT_ROUNDS

def hash_password(password: str) -> str:
    """Hash password using bcrypt."""
    salt = bcrypt.gensalt(rounds=BCRYPT_ROUNDS)
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(password: str, password_hash: str) -> bool:
    """Verify password against bcrypt hash."""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

def generate_token_string() -> str:
    """Generate random token string."""
    return secrets.token_urlsafe(32)

def hash_token(token: str) -> str:
    """Hash token using SHA256."""
    return hashlib.sha256(token.encode('utf-8')).hexdigest()

def generate_jwt_token(user_id: str, token_type: str = 'access') -> str:
    """Generate JWT token."""
    now = datetime.now(timezone.utc)
    if token_type == 'access':
        expires_at = now + timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES)
    else:
        expires_at = now + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    
    payload = {
        'user_id': user_id,
        'token_type': token_type,
        'iat': now,
        'exp': expires_at
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def validate_jwt_token(token: str) -> dict:
    """Validate JWT token and return payload."""
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError('Token expired')
    except jwt.InvalidTokenError:
        raise ValueError('Invalid token')
