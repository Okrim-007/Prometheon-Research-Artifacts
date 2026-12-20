from flask import Blueprint, request, jsonify
from src.auth_service import (
    register_user, login_user, refresh_access_token, logout_user
)
from src.middleware import require_auth, extract_bearer_token

register_bp = Blueprint('register', __name__, url_prefix='/api/auth')
login_bp = Blueprint('login', __name__, url_prefix='/api/auth')
refresh_bp = Blueprint('refresh', __name__, url_prefix='/api/auth')
logout_bp = Blueprint('logout', __name__, url_prefix='/api/auth')
protected_bp = Blueprint('protected', __name__, url_prefix='/api')

@register_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    
    result = register_user(username, password)
    if result['success']:
        return jsonify(result), 201
    return jsonify(result), 400

@login_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    
    result = login_user(username, password)
    if result['success']:
        return jsonify(result), 200
    return jsonify(result), 401

@refresh_bp.route('/refresh', methods=['POST'])
def refresh():
    data = request.get_json() or {}
    refresh_token = data.get('refresh_token')
    
    if not refresh_token:
        return jsonify({'error': 'Refresh token required'}), 400
    
    result = refresh_access_token(refresh_token)
    if result['success']:
        return jsonify(result), 200
    return jsonify(result), 401

@logout_bp.route('/logout', methods=['POST'])
def logout():
    token = extract_bearer_token(request)
    if not token:
        return jsonify({'error': 'Missing authorization token'}), 401
    
    result = logout_user(token)
    return jsonify(result), 200

@protected_bp.route('/protected', methods=['GET'])
@require_auth
def protected_resource():
    return jsonify({
        'message': 'Access granted',
        'user_id': request.user_id,
        'username': request.username
    }), 200
