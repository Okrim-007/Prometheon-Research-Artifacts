from flask import Flask, request, jsonify
from src.auth_service import register_user, login_user, refresh_access_token, logout_user, validate_token
from src.middleware import token_required

def create_app():
    """Create and configure Flask application."""
    app = Flask(__name__)
    
    @app.route('/auth/register', methods=['POST'])
    def register():
        """Register new user."""
        data = request.get_json()
        if not data or not data.get('username') or not data.get('password'):
            return jsonify({'error': 'Missing username or password'}), 400
        
        try:
            result = register_user(data['username'], data['password'])
            return jsonify(result), 201
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
    
    @app.route('/auth/login', methods=['POST'])
    def login():
        """Authenticate user and issue tokens."""
        data = request.get_json()
        if not data or not data.get('username') or not data.get('password'):
            return jsonify({'error': 'Missing username or password'}), 400
        
        try:
            result = login_user(data['username'], data['password'])
            return jsonify(result), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 401
    
    @app.route('/auth/refresh', methods=['POST'])
    def refresh():
        """Issue new access token using refresh token."""
        data = request.get_json()
        if not data or not data.get('refresh_token'):
            return jsonify({'error': 'Missing refresh token'}), 400
        
        try:
            result = refresh_access_token(data['refresh_token'])
            return jsonify(result), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 401
    
    @app.route('/auth/logout', methods=['POST'])
    @token_required
    def logout():
        """Logout user by blacklisting token."""
        auth_header = request.headers.get('Authorization')
        token = auth_header.split()[1] if auth_header else None
        
        try:
            logout_user(token)
            return jsonify({'message': 'Logged out successfully'}), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
    
    @app.route('/auth/validate', methods=['GET'])
    @token_required
    def validate():
        """Validate access token."""
        auth_header = request.headers.get('Authorization')
        token = auth_header.split()[1] if auth_header else None
        
        try:
            payload = validate_token(token)
            return jsonify({'valid': True, 'user_id': payload.get('user_id')}), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 401
    
    return app

app = create_app()
