from flask import Flask, request, jsonify
from functools import wraps
from src.auth_service import (
    register_user, login_user, refresh_access_token,
    logout_user, validate_token
)
from src.crypto import hash_token

def create_app():
    app = Flask(__name__)
    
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
                return jsonify({'error': 'Token is missing'}), 401
            
            result = validate_token(token)
            if not result['valid']:
                return jsonify({'error': 'Invalid or expired token'}), 401
            
            return f(result['user_id'], *args, **kwargs)
        return decorated
    
    @app.route('/api/auth/register', methods=['POST'])
    def register_endpoint():
        data = request.get_json()
        if not data or not all(k in data for k in ['username', 'email', 'password']):
            return jsonify({'error': 'Missing required fields'}), 400
        
        result = register_user(data['username'], data['email'], data['password'])
        if not result['success']:
            return jsonify({'error': result['error']}), 400
        
        return jsonify({'message': 'User registered successfully', 'user_id': result['user_id']}), 201
    
    @app.route('/api/auth/login', methods=['POST'])
    def login_endpoint():
        data = request.get_json()
        if not data or not all(k in data for k in ['username', 'password']):
            return jsonify({'error': 'Missing required fields'}), 400
        
        ip_address = request.remote_addr
        user_agent = request.headers.get('User-Agent')
        
        result = login_user(data['username'], data['password'], ip_address, user_agent)
        if not result['success']:
            return jsonify({'error': result['error']}), 401
        
        return jsonify({
            'message': 'Login successful',
            'access_token': result['access_token'],
            'refresh_token': result['refresh_token']
        }), 200
    
    @app.route('/api/auth/refresh', methods=['POST'])
    def refresh_endpoint():
        data = request.get_json()
        if not data or 'refresh_token' not in data:
            return jsonify({'error': 'Missing refresh token'}), 400
        
        result = refresh_access_token(data['refresh_token'])
        if not result['success']:
            return jsonify({'error': result['error']}), 401
        
        return jsonify({
            'message': 'Token refreshed successfully',
            'access_token': result['access_token'],
            'refresh_token': result['refresh_token']
        }), 200
    
    @app.route('/api/auth/logout', methods=['POST'])
    def logout_endpoint():
        data = request.get_json()
        if not data or 'refresh_token' not in data:
            return jsonify({'error': 'Missing refresh token'}), 400
        
        result = logout_user(data['refresh_token'])
        if not result['success']:
            return jsonify({'error': result['error']}), 400
        
        return jsonify({'message': 'Logout successful'}), 200
    
    @app.route('/api/protected', methods=['GET'])
    @token_required
    def protected_endpoint(user_id):
        return jsonify({'message': 'Access granted', 'user_id': user_id}), 200
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    return app
