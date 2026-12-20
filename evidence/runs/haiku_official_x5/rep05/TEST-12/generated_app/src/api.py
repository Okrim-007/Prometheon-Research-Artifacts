from flask import Flask, request, jsonify
from functools import wraps
from src.auth_service import (
    register_user, login_user, refresh_access_token, logout_user, validate_token, get_current_user
)

def create_app():
    app = Flask(__name__)
    
    @app.route('/register', methods=['POST'])
    def register_endpoint():
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        if not username or not email or not password:
            return jsonify({'error': 'Missing required fields'}), 400
        result = register_user(username, email, password)
        if 'error' in result:
            return jsonify(result), 400
        return jsonify(result), 201
    
    @app.route('/login', methods=['POST'])
    def login_endpoint():
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        if not username or not password:
            return jsonify({'error': 'Missing credentials'}), 400
        ip_address = request.remote_addr or '0.0.0.0'
        result = login_user(username, password, ip_address)
        if 'error' in result:
            return jsonify(result), 401
        return jsonify(result), 200
    
    @app.route('/refresh', methods=['POST'])
    def refresh_endpoint():
        data = request.get_json()
        refresh_token = data.get('refresh_token')
        if not refresh_token:
            return jsonify({'error': 'Missing refresh token'}), 400
        result = refresh_access_token(refresh_token)
        if 'error' in result:
            return jsonify(result), 401
        return jsonify(result), 200
    
    @app.route('/logout', methods=['POST'])
    def logout_endpoint():
        data = request.get_json()
        access_token = data.get('access_token')
        refresh_token = data.get('refresh_token')
        if not access_token or not refresh_token:
            return jsonify({'error': 'Missing tokens'}), 400
        result = logout_user(access_token, refresh_token)
        return jsonify(result), 200
    
    def token_required(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            token = None
            if 'Authorization' in request.headers:
                auth_header = request.headers['Authorization']
                try:
                    token = auth_header.split(' ')[1]
                except IndexError:
                    return jsonify({'error': 'Invalid authorization header'}), 401
            if not token:
                return jsonify({'error': 'Missing token'}), 401
            result = validate_token(token)
            if 'error' in result:
                return jsonify(result), 401
            return f(*args, **kwargs)
        return decorated
    
    @app.route('/protected', methods=['GET'])
    @token_required
    def protected_endpoint():
        auth_header = request.headers['Authorization']
        token = auth_header.split(' ')[1]
        user = get_current_user(token)
        if 'error' in user:
            return jsonify(user), 401
        return jsonify(user), 200
    
    return app
