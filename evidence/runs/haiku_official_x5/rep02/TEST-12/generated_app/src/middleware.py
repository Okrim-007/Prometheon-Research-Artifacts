import functools
from flask import request, jsonify
from src.crypto import verify_token, hash_token
from src.models import TokenBlacklistModel, SessionModel

def extract_token():
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return None
    return auth_header[7:]

def require_auth(f):
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        token = extract_token()
        if not token:
            return jsonify({'error': 'Missing authorization token'}), 401
        
        payload = verify_token(token)
        if not payload or payload.get('type') != 'access':
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        token_hash = hash_token(token)
        if TokenBlacklistModel.is_blacklisted(token_hash):
            return jsonify({'error': 'Token has been revoked'}), 401
        
        request.user_id = payload.get('user_id')
        return f(*args, **kwargs)
    return decorated_function

def get_current_user():
    return getattr(request, 'user_id', None)
