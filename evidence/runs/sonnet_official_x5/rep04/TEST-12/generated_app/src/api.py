import json
from flask import Flask, request, jsonify
from src.services import register_user, login_user, refresh_tokens, logout_user, validate_access
from src.database import init_database

def create_app():
    app = Flask(__name__)
    
    @app.route('/register', methods=['POST'])
    def register():
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON'}), 400
        
        username = data.get('username')
        password = data.get('password')
        
        result = register_user(username, password)
        
        if result['success']:
            return jsonify({
                'user_id': result['user_id'],
                'username': result['username']
            }), 201
        else:
            return jsonify({'error': result['error']}), 400
    
    @app.route('/login', methods=['POST'])
    def login():
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON'}), 400
        
        username = data.get('username')
        password = data.get('password')
        
        result = login_user(username, password)
        
        if result['success']:
            return jsonify({
                'access_token': result['access_token'],
                'refresh_token': result['refresh_token'],
                'user_id': result['user_id'],
                'username': result['username']
            }), 200
        else:
            return jsonify({'error': result['error']}), 401
    
    @app.route('/refresh', methods=['POST'])
    def refresh():
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON'}), 400
        
        refresh_token = data.get('refresh_token')
        
        result = refresh_tokens(refresh_token)
        
        if result['success']:
            return jsonify({
                'access_token': result['access_token'],
                'refresh_token': result['refresh_token']
            }), 200
        else:
            return jsonify({'error': result['error']}), 401
    
    @app.route('/logout', methods=['POST'])
    def logout():
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Missing or invalid Authorization header'}), 401
        
        access_token = auth_header[7:]
        
        result = logout_user(access_token)
        
        if result['success']:
            return jsonify({'message': result['message']}), 200
        else:
            return jsonify({'error': result['error']}), 401
    
    @app.route('/protected', methods=['GET'])
    def protected():
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Missing or invalid Authorization header'}), 401
        
        access_token = auth_header[7:]
        
        result = validate_access(access_token)
        
        if result['success']:
            return jsonify({
                'message': 'Access granted',
                'user_id': result['user_id'],
                'username': result['username']
            }), 200
        else:
            return jsonify({'error': result['error']}), 401
    
    return app

app = create_app()
