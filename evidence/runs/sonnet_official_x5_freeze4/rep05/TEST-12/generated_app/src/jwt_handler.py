import json
import base64
import hmac
import hashlib
from datetime import datetime, timedelta
import secrets
from typing import Dict, Any, Optional

def _base64url_encode(data: bytes) -> str:
    """Base64URL encode without padding."""
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def _base64url_decode(data: str) -> bytes:
    """Base64URL decode with padding restoration."""
    padding = 4 - (len(data) % 4)
    if padding != 4:
        data += '=' * padding
    return base64.urlsafe_b64decode(data)

def generate_access_token(user_id: int, username: str, secret: str, expiry_minutes: int) -> str:
    """Generate a JWT access token."""
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    payload = {
        "sub": str(user_id),
        "username": username,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=expiry_minutes)).timestamp()),
        "jti": secrets.token_urlsafe(32),
        "type": "access"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode())
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode())
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def generate_refresh_token(user_id: int, secret: str, expiry_days: int) -> str:
    """Generate a JWT refresh token."""
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    
    now = datetime.utcnow()
    payload = {
        "sub": str(user_id),
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(days=expiry_days)).timestamp()),
        "jti": secrets.token_urlsafe(32),
        "type": "refresh"
    }
    
    header_encoded = _base64url_encode(json.dumps(header, separators=(',', ':')).encode())
    payload_encoded = _base64url_encode(json.dumps(payload, separators=(',', ':')).encode())
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
    signature_encoded = _base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def verify_token(token: str, secret: str) -> bool:
    """Verify a JWT token signature and expiration."""
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return False
        
        header_encoded, payload_encoded, signature_encoded = parts
        
        # Verify signature
        message = f"{header_encoded}.{payload_encoded}"
        expected_signature = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
        expected_signature_encoded = _base64url_encode(expected_signature)
        
        if signature_encoded != expected_signature_encoded:
            return False
        
        # Check expiration
        payload = json.loads(_base64url_decode(payload_encoded))
        exp = payload.get('exp')
        if exp is None:
            return False
        
        if datetime.utcnow().timestamp() > exp:
            return False
        
        return True
    except Exception:
        return False

def extract_claims(token: str) -> Optional[Dict[str, Any]]:
    """Extract claims from a JWT token without verification."""
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        payload_encoded = parts[1]
        payload = json.loads(_base64url_decode(payload_encoded))
        return payload
    except Exception:
        return None

def extract_jti(token: str) -> Optional[str]:
    """Extract JTI (JWT ID) from a token."""
    claims = extract_claims(token)
    if claims:
        return claims.get('jti')
    return None
