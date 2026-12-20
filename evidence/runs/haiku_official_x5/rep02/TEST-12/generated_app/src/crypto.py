import hashlib
import secrets
import datetime
from src.config import JWT_SECRET_KEY, BCRYPT_ROUNDS

try:
    import bcrypt
except ImportError:
    bcrypt = None

try:
    import jwt
except ImportError:
    jwt = None

def hash_password(password):
    if bcrypt is None:
        raise RuntimeError('bcrypt not installed')
    salt = bcrypt.gensalt(rounds=BCRYPT_ROUNDS)
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(password, password_hash):
    if bcrypt is None:
        raise RuntimeError('bcrypt not installed')
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

def generate_access_token(user_id, expires_in_minutes=15):
    if jwt is None:
        raise RuntimeError('PyJWT not installed')
    payload = {
        'user_id': user_id,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=expires_in_minutes),
        'iat': datetime.datetime.utcnow(),
        'type': 'access'
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm='HS256')

def generate_refresh_token(user_id, expires_in_days=7):
    if jwt is None:
        raise RuntimeError('PyJWT not installed')
    payload = {
        'user_id': user_id,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=expires_in_days),
        'iat': datetime.datetime.utcnow(),
        'type': 'refresh',
        'jti': secrets.token_urlsafe(16)
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm='HS256')

def verify_token(token):
    if jwt is None:
        raise RuntimeError('PyJWT not installed')
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def hash_token(token):
    return hashlib.sha256(token.encode('utf-8')).hexdigest()
