import json
import base64
import hmac
import hashlib
from datetime import datetime, timedelta
import secrets
from src.config import Config

def _base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def _base64url_decode(data: str) -> bytes:
    padding = 4 - (len(data) % 4)
    if padding != 4:
        data += '=' * padding
    return base64.urlsafe_b64decode(data)

def generate_access_token(user_id: int, username: str) -> str:
    secret_key = Config.get_secret_key()
    
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    expiry = now + timedelta(minutes=Config.ACCESS_TOKEN_EXPIRY_MINUTES)
    
    payload = {
        "sub": str(user_id),
        "username": username,
        "iat": int(now.timestamp()),
        "exp": int(expiry.timestamp()),
        "jti": secrets.token_hex(16),
        "type": "access"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode('utf-8'))
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode('utf-8'))
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(secret_key.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def generate_refresh_token(user_id: int, username: str) -> tuple[str, str]:
    secret_key = Config.get_secret_key()
    
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    expiry = now + timedelta(days=Config.REFRESH_TOKEN_EXPIRY_DAYS)
    jti = secrets.token_hex(16)
    
    payload = {
        "sub": str(user_id),
        "username": username,
        "iat": int(now.timestamp()),
        "exp": int(expiry.timestamp()),
        "jti": jti,
        "type": "refresh"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode('utf-8'))
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode('utf-8'))
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(secret_key.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    token = f"{message}.{signature_encoded}"
    return token, jti

def verify_token(token: str) -> bool:
    try:
        secret_key = Config.get_secret_key()
        parts = token.split('.')
        if len(parts) != 3:
            return False
        
        header_encoded, payload_encoded, signature_encoded = parts
        message = f"{header_encoded}.{payload_encoded}"
        
        expected_signature = hmac.new(secret_key.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
        expected_signature_encoded = _base64url_encode(expected_signature)
        
        if not hmac.compare_digest(signature_encoded, expected_signature_encoded):
            return False
        
        payload = json.loads(_base64url_decode(payload_encoded))
        exp = payload.get('exp')
        if exp and datetime.utcnow().timestamp() > exp:
            return False
        
        return True
    except:
        return False

def extract_claims(token: str) -> dict:
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return {}
        payload_encoded = parts[1]
        payload = json.loads(_base64url_decode(payload_encoded))
        return payload
    except:
        return {}

def extract_jti(token: str) -> str:
    claims = extract_claims(token)
    return claims.get('jti', '')
