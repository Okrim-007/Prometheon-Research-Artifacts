from flask import Flask, request, jsonify
from src.services import register_user, login_user, refresh_tokens, revoke_tokens, authorize_request
import json

def create_app():
    app = Flask(__name__)
    
    @app.route('/api/register', methods=['POST'])
    def register():
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        result = register_user(username, password)
        
        if result['success']:
            return jsonify({
                'success': True,
                'user_id': result['user_id'],
                'username': result['username']
            }), 201
        else:
            return jsonify({'success': False, 'error': result['error']}), 400
    
    @app.route('/api/login', methods=['POST'])
    def login():
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        result = login_user(username, password)
        
        if result['success']:
            return jsonify({
                'success': True,
                'access_token': result['access_token'],
                'refresh_token': result['refresh_token'],
                'user_id': result['user_id'],
                'username': result['username']
            }), 200
        else:
            return jsonify({'success': False, 'error': result['error']}), 401
    
    @app.route('/api/refresh', methods=['POST'])
    def refresh():
        data = request.get_json()
        refresh_token = data.get('refresh_token')
        
        result = refresh_tokens(refresh_token)
        
        if result['success']:
            return jsonify({
                'success': True,
                'access_token': result['access_token'],
                'refresh_token': result['refresh_token']
            }), 200
        else:
            return jsonify({'success': False, 'error': result['error']}), 401
    
    @app.route('/api/revoke', methods=['POST'])
    def revoke():
        auth_header = request.headers.get('Authorization')
        
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'error': 'Authorization header required'}), 401
        
        access_token = auth_header[7:]
        auth_result = authorize_request(access_token)
        
        if not auth_result['success']:
            return jsonify({'success': False, 'error': auth_result['error']}), 401
        
        user_id = auth_result['user_id']
        result = revoke_tokens(user_id, access_token)
        
        return jsonify(result), 200
    
    @app.route('/api/protected', methods=['GET'])
    def protected():
        auth_header = request.headers.get('Authorization')
        
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'error': 'Authorization header required'}), 401
        
        access_token = auth_header[7:]
        result = authorize_request(access_token)
        
        if result['success']:
            return jsonify({
                'success': True,
                'message': 'Access granted',
                'user_id': result['user_id'],
                'username': result['username']
            }), 200
        else:
            return jsonify({'success': False, 'error': result['error']}), 401
    
    return app
