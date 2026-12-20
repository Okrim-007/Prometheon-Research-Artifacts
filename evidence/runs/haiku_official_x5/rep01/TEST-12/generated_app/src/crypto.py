import bcrypt
import jwt
import secrets
import hashlib
from datetime import datetime, timedelta
from src.config import JWT_SECRET_KEY, ACCESS_TOKEN_EXPIRY_MINUTES, REFRESH_TOKEN_EXPIRY_DAYS, BCRYPT_ROUNDS

def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    salt = bcrypt.gensalt(rounds=BCRYPT_ROUNDS)
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(password: str, password_hash: str) -> bool:
    """Verify a password against its hash."""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

def generate_token_hash(token: str) -> str:
    """Generate a hash of a token for storage."""
    return hashlib.sha256(token.encode('utf-8')).hexdigest()

def generate_jwt_token(user_id: int, expires_in_minutes: int = ACCESS_TOKEN_EXPIRY_MINUTES) -> str:
    """Generate a JWT access token."""
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(minutes=expires_in_minutes),
        'iat': datetime.utcnow()
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm='HS256')

def verify_jwt_token(token: str) -> bool:
    """Verify a JWT token is valid."""
    try:
        jwt.decode(token, JWT_SECRET_KEY, algorithms=['HS256'])
        return True
    except jwt.InvalidTokenError:
        return False

def decode_jwt_token(token: str) -> dict:
    """Decode a JWT token and return payload."""
    try:
        return jwt.decode(token, JWT_SECRET_KEY, algorithms=['HS256'])
    except jwt.InvalidTokenError:
        return None

def generate_refresh_token_string() -> str:
    """Generate a random refresh token string."""
    return secrets.token_urlsafe(32)
