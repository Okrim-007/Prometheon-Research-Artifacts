from flask import Flask, request, jsonify
from src.auth_service import (
    register_user, login_user, refresh_access_token,
    logout_user, validate_token
)
from src.middleware import require_auth, get_current_user
from src.models import UserModel

def create_app():
    app = Flask(__name__)
    
    @app.route('/api/auth/register', methods=['POST'])
    def register_endpoint():
        data = request.get_json() or {}
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        if not all([username, email, password]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        result = register_user(username, email, password)
        if result['success']:
            return jsonify({'message': 'User registered successfully', 'user_id': result['user_id']}), 201
        return jsonify({'error': result['error']}), 400
    
    @app.route('/api/auth/login', methods=['POST'])
    def login_endpoint():
        data = request.get_json() or {}
        username = data.get('username')
        password = data.get('password')
        
        if not all([username, password]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        ip_address = request.remote_addr
        user_agent = request.headers.get('User-Agent')
        
        result = login_user(username, password, ip_address, user_agent)
        if result['success']:
            return jsonify({
                'access_token': result['access_token'],
                'refresh_token': result['refresh_token'],
                'user_id': result['user_id']
            }), 200
        return jsonify({'error': result['error']}), 401
    
    @app.route('/api/auth/refresh', methods=['POST'])
    def refresh_endpoint():
        data = request.get_json() or {}
        refresh_token = data.get('refresh_token')
        
        if not refresh_token:
            return jsonify({'error': 'Missing refresh token'}), 400
        
        result = refresh_access_token(refresh_token)
        if result['success']:
            return jsonify({
                'access_token': result['access_token'],
                'refresh_token': result['refresh_token']
            }), 200
        return jsonify({'error': result['error']}), 401
    
    @app.route('/api/auth/logout', methods=['POST'])
    def logout_endpoint():
        data = request.get_json() or {}
        refresh_token = data.get('refresh_token')
        
        if not refresh_token:
            return jsonify({'error': 'Missing refresh token'}), 400
        
        result = logout_user(refresh_token)
        if result['success']:
            return jsonify({'message': 'Logged out successfully'}), 200
        return jsonify({'error': result['error']}), 400
    
    @app.route('/api/auth/validate', methods=['GET'])
    @require_auth
    def protected_endpoint():
        user_id = get_current_user()
        user = UserModel.get_by_id(user_id)
        if user:
            return jsonify({
                'user_id': user['id'],
                'username': user['username'],
                'email': user['email']
            }), 200
        return jsonify({'error': 'User not found'}), 404
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    return app
