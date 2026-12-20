import hashlib
import secrets
from datetime import datetime, timedelta
from src.models import BlacklistedTokenModel
from src.config import JWT_SECRET, ACCESS_TOKEN_EXPIRY_MINUTES, REFRESH_TOKEN_EXPIRY_DAYS

try:
    import jwt
except ImportError:
    import json
    import base64
    import hmac
    
    class jwt:
        @staticmethod
        def encode(payload, secret, algorithm='HS256'):
            header = {'typ': 'JWT', 'alg': algorithm}
            header_b64 = base64.urlsafe_b64encode(json.dumps(header).encode()).decode().rstrip('=')
            payload_b64 = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip('=')
            message = f"{header_b64}.{payload_b64}"
            signature = base64.urlsafe_b64encode(
                hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
            ).decode().rstrip('=')
            return f"{message}.{signature}"
        
        @staticmethod
        def decode(token, secret, algorithms=['HS256']):
            parts = token.split('.')
            if len(parts) != 3:
                raise Exception('Invalid token')
            header_b64, payload_b64, signature_b64 = parts
            message = f"{header_b64}.{payload_b64}"
            expected_signature = base64.urlsafe_b64encode(
                hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
            ).decode().rstrip('=')
            if signature_b64 != expected_signature:
                raise Exception('Invalid signature')
            padding = '=' * (4 - len(payload_b64) % 4)
            payload_json = base64.urlsafe_b64decode(payload_b64 + padding).decode()
            return json.loads(payload_json)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, password_hash):
    return hash_password(password) == password_hash

def generate_access_token(user_id, username):
    jti = secrets.token_urlsafe(32)
    expires_at = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES)
    payload = {
        'user_id': user_id,
        'username': username,
        'jti': jti,
        'exp': int(expires_at.timestamp()),
        'type': 'access'
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm='HS256')
    return token

def generate_refresh_token(user_id, username):
    jti = secrets.token_urlsafe(32)
    expires_at = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    payload = {
        'user_id': user_id,
        'username': username,
        'jti': jti,
        'exp': int(expires_at.timestamp()),
        'type': 'refresh'
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm='HS256')
    return token, jti, expires_at.isoformat()

def verify_access_token(token):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
        if payload.get('type') != 'access':
            return None
        if is_token_blacklisted(payload.get('jti')):
            return None
        return payload
    except Exception:
        return None

def verify_refresh_token(token):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
        if payload.get('type') != 'refresh':
            return None
        return payload
    except Exception:
        return None

def is_token_blacklisted(jti):
    if not jti:
        return False
    return BlacklistedTokenModel.is_blacklisted(jti)
