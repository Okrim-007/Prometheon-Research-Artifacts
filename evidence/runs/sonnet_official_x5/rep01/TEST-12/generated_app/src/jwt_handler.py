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
    jti = secrets.token_urlsafe(16)
    now = datetime.utcnow()
    exp = now + timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES)
    
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {
        "sub": str(user_id),
        "username": username,
        "jti": jti,
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
        "type": "access"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode('utf-8'))
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode('utf-8'))
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(JWT_SECRET.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def generate_refresh_token(user_id: int) -> tuple[str, str, datetime]:
    jti = secrets.token_urlsafe(16)
    now = datetime.utcnow()
    exp = now + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {
        "sub": str(user_id),
        "jti": jti,
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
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
        
        message = f"{parts[0]}.{parts[1]}"
        signature = _base64url_decode(parts[2])
        
        expected_signature = hmac.new(JWT_SECRET.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
        
        if not hmac.compare_digest(signature, expected_signature):
            return False
        
        payload = json.loads(_base64url_decode(parts[1]).decode('utf-8'))
        exp = payload.get('exp')
        if exp and datetime.utcnow().timestamp() > exp:
            return False
        
        return True
    except Exception:
        return False

def extract_jti(token: str) -> str:
    parts = token.split('.')
    payload = json.loads(_base64url_decode(parts[1]).decode('utf-8'))
    return payload.get('jti', '')

def decode_token(token: str) -> dict:
    parts = token.split('.')
    payload = json.loads(_base64url_decode(parts[1]).decode('utf-8'))
    return payload
