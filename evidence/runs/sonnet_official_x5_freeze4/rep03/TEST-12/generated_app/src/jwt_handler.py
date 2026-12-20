import json
import base64
import hmac
import hashlib
from datetime import datetime, timedelta
import secrets
from src.config import JWT_SECRET, ACCESS_TOKEN_EXPIRY_MINUTES, REFRESH_TOKEN_EXPIRY_DAYS

def _base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def _base64url_decode(data: str) -> bytes:
    padding = 4 - (len(data) % 4)
    if padding != 4:
        data += '=' * padding
    return base64.urlsafe_b64decode(data.encode('utf-8'))

def generate_access_token(user_id: int, username: str) -> str:
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    exp = now + timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES)
    jti = secrets.token_urlsafe(32)
    
    payload = {
        "sub": str(user_id),
        "username": username,
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
        "jti": jti,
        "type": "access"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode('utf-8'))
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode('utf-8'))
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(JWT_SECRET.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def generate_refresh_token(user_id: int, username: str) -> tuple[str, str, datetime]:
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    exp = now + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    jti = secrets.token_urlsafe(32)
    
    payload = {
        "sub": str(user_id),
        "username": username,
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
        "jti": jti,
        "type": "refresh"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode('utf-8'))
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode('utf-8'))
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(JWT_SECRET.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    token = f"{message}.{signature_encoded}"
    return token, jti, exp

def verify_token(token: str) -> bool:
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return False
        
        header_encoded, payload_encoded, signature_encoded = parts
        
        message = f"{header_encoded}.{payload_encoded}"
        expected_signature = hmac.new(JWT_SECRET.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
        expected_signature_encoded = _base64url_encode(expected_signature)
        
        if signature_encoded != expected_signature_encoded:
            return False
        
        payload = json.loads(_base64url_decode(payload_encoded).decode('utf-8'))
        
        if 'exp' in payload:
            exp = payload['exp']
            if datetime.utcnow().timestamp() > exp:
                return False
        
        return True
    except Exception:
        return False

def extract_claims(token: str) -> dict:
    parts = token.split('.')
    if len(parts) != 3:
        raise ValueError("Invalid token format")
    
    payload_encoded = parts[1]
    payload = json.loads(_base64url_decode(payload_encoded).decode('utf-8'))
    return payload

def extract_jti(token: str) -> str:
    claims = extract_claims(token)
    return claims.get('jti', '')
