import json
import base64
import hmac
import hashlib
from datetime import datetime, timedelta
import secrets
from src.config import SECRET_KEY, ACCESS_TOKEN_EXPIRATION, REFRESH_TOKEN_EXPIRATION

def _base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def _base64url_decode(data: str) -> bytes:
    padding = 4 - (len(data) % 4)
    if padding != 4:
        data += '=' * padding
    return base64.urlsafe_b64decode(data)

def generate_access_token(user_id: int, username: str) -> str:
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    payload = {
        "sub": str(user_id),
        "username": username,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(seconds=ACCESS_TOKEN_EXPIRATION)).timestamp()),
        "jti": secrets.token_hex(16)
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode())
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode())
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(SECRET_KEY.encode(), message.encode(), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def generate_refresh_token(user_id: int) -> str:
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    payload = {
        "sub": str(user_id),
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(seconds=REFRESH_TOKEN_EXPIRATION)).timestamp()),
        "type": "refresh"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode())
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode())
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(SECRET_KEY.encode(), message.encode(), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def decode_token(token: str) -> dict:
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        payload_encoded = parts[1]
        payload_json = _base64url_decode(payload_encoded)
        payload = json.loads(payload_json)
        
        return payload
    except:
        return None

def verify_token(token: str) -> dict:
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        header_encoded, payload_encoded, signature_encoded = parts
        
        message = f"{header_encoded}.{payload_encoded}"
        expected_signature = hmac.new(SECRET_KEY.encode(), message.encode(), hashlib.sha256).digest()
        expected_signature_encoded = _base64url_encode(expected_signature)
        
        if signature_encoded != expected_signature_encoded:
            return None
        
        payload_json = _base64url_decode(payload_encoded)
        payload = json.loads(payload_json)
        
        if 'exp' in payload:
            if datetime.utcnow().timestamp() > payload['exp']:
                return None
        
        return payload
    except:
        return None
