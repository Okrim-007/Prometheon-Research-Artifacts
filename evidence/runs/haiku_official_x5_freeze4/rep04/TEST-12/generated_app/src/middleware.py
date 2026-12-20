from functools import wraps
from src.jwt_handler import validate_token
from src.auth_service import is_token_blacklisted

def extract_bearer_token(request):
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return None
    return auth_header[7:]

def require_auth(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        from flask import request, jsonify
        
        token = extract_bearer_token(request)
        if not token:
            return jsonify({'error': 'Missing authorization token'}), 401
        
        claims = validate_token(token)
        if not claims:
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        if is_token_blacklisted(token):
            return jsonify({'error': 'Token has been revoked'}), 401
        
        request.user_id = claims.get('user_id')
        request.username = claims.get('username')
        return f(*args, **kwargs)
    
    return decorated_function
