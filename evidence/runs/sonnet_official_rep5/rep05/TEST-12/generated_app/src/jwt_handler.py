import json
import base64
import hmac
import hashlib
from datetime import datetime, timedelta
import uuid
from src.config import JWT_SECRET, ACCESS_TOKEN_EXPIRY_MINUTES, REFRESH_TOKEN_EXPIRY_DAYS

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
        "exp": int((now + timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES)).timestamp()),
        "jti": str(uuid.uuid4())
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode('utf-8'))
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode('utf-8'))
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(JWT_SECRET.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def generate_refresh_token(user_id: int) -> tuple[str, datetime]:
    token = base64.urlsafe_b64encode(uuid.uuid4().bytes + uuid.uuid4().bytes).rstrip(b'=').decode('utf-8')
    expires_at = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
    return token, expires_at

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
