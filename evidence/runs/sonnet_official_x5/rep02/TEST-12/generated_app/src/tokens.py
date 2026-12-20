import jwt
from datetime import datetime, timedelta
import uuid
import secrets
from src.config import config

def generate_access_token(user_id, username):
    jti = str(uuid.uuid4())
    now = datetime.utcnow()
    expires = now + timedelta(seconds=config.access_token_lifetime)
    
    payload = {
        'jti': jti,
        'sub': user_id,
        'username': username,
        'type': 'access',
        'iat': now,
        'exp': expires
    }
    
    token = jwt.encode(payload, config.jwt_secret, algorithm='HS256')
    return token

def generate_refresh_token(user_id, username):
    jti = str(uuid.uuid4())
    now = datetime.utcnow()
    expires = now + timedelta(seconds=config.refresh_token_lifetime)
    
    payload = {
        'jti': jti,
        'sub': user_id,
        'username': username,
        'type': 'refresh',
        'iat': now,
        'exp': expires
    }
    
    token = jwt.encode(payload, config.jwt_secret, algorithm='HS256')
    return token, jti, expires

def validate_access_token(token):
    try:
        payload = jwt.decode(token, config.jwt_secret, algorithms=['HS256'])
        if payload.get('type') != 'access':
            return None
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def validate_refresh_token(token):
    try:
        payload = jwt.decode(token, config.jwt_secret, algorithms=['HS256'])
        if payload.get('type') != 'refresh':
            return None
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def extract_claims(token):
    try:
        payload = jwt.decode(token, config.jwt_secret, algorithms=['HS256'], options={'verify_exp': False})
        return payload
    except jwt.InvalidTokenError:
        return None
