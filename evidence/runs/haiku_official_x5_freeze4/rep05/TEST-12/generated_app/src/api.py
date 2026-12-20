from flask import Flask, request, jsonify
from src.auth_service import (
    register_user, login_user, refresh_access_token,
    logout_user, validate_token, get_current_user, AuthError
)
from src.database import create_tables

def create_app():
    """Create and configure Flask app."""
    app = Flask(__name__)
    create_tables()
    
    @app.route('/api/register', methods=['POST'])
    def register_endpoint():
        try:
            data = request.get_json()
            username = data.get('username')
            password = data.get('password')
            
            if not username or not password:
                return jsonify({"error": "Missing username or password"}), 400
            
            result = register_user(username, password)
            return jsonify(result), 201
        except AuthError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/api/login', methods=['POST'])
    def login_endpoint():
        try:
            data = request.get_json()
            username = data.get('username')
            password = data.get('password')
            
            if not username or not password:
                return jsonify({"error": "Missing username or password"}), 400
            
            ip_address = request.remote_addr
            result = login_user(username, password, ip_address)
            return jsonify(result), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 401
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/api/refresh', methods=['POST'])
    def refresh_endpoint():
        try:
            data = request.get_json()
            refresh_token = data.get('refresh_token')
            
            if not refresh_token:
                return jsonify({"error": "Missing refresh token"}), 400
            
            result = refresh_access_token(refresh_token)
            return jsonify(result), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 401
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/api/logout', methods=['POST'])
    def logout_endpoint():
        try:
            auth_header = request.headers.get('Authorization')
            if not auth_header or not auth_header.startswith('Bearer '):
                return jsonify({"error": "Missing or invalid authorization header"}), 401
            
            token = auth_header[7:]
            logout_user(token)
            return jsonify({"message": "Logged out successfully"}), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 401
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/api/protected', methods=['GET'])
    def protected_endpoint():
        try:
            auth_header = request.headers.get('Authorization')
            if not auth_header or not auth_header.startswith('Bearer '):
                return jsonify({"error": "Missing or invalid authorization header"}), 401
            
            token = auth_header[7:]
            user = get_current_user(token)
            return jsonify({"user_id": user.id, "username": user.username}), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 401
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    return app
