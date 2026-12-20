from flask import Flask, request, jsonify
from functools import wraps
from src.auth_service import (
    register_user, login_user, refresh_access_token,
    logout_user, validate_token, get_current_user, AuthError
)
from src.database import create_tables

def create_app():
    """Create and configure Flask app."""
    app = Flask(__name__)
    create_tables()
    
    def token_required(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            token = None
            if 'Authorization' in request.headers:
                auth_header = request.headers['Authorization']
                try:
                    token = auth_header.split(" ")[1]
                except IndexError:
                    return jsonify({"error": "Invalid authorization header"}), 401
            
            if not token:
                return jsonify({"error": "Token is missing"}), 401
            
            try:
                validate_token(token)
            except AuthError as e:
                return jsonify({"error": str(e)}), 401
            
            return f(*args, **kwargs)
        return decorated
    
    @app.route('/register', methods=['POST'])
    def register_endpoint():
        try:
            data = request.get_json()
            username = data.get('username')
            password = data.get('password')
            result = register_user(username, password)
            return jsonify(result), 201
        except AuthError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/login', methods=['POST'])
    def login_endpoint():
        try:
            data = request.get_json()
            username = data.get('username')
            password = data.get('password')
            result = login_user(username, password)
            return jsonify(result), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 401
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/refresh', methods=['POST'])
    def refresh_endpoint():
        try:
            data = request.get_json()
            refresh_token = data.get('refresh_token')
            result = refresh_access_token(refresh_token)
            return jsonify(result), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 401
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/logout', methods=['POST'])
    @token_required
    def logout_endpoint():
        try:
            token = request.headers['Authorization'].split(" ")[1]
            result = logout_user(token)
            return jsonify(result), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    @app.route('/protected', methods=['GET'])
    @token_required
    def protected_endpoint():
        try:
            token = request.headers['Authorization'].split(" ")[1]
            user = get_current_user(token)
            return jsonify({"user_id": user.id, "username": user.username}), 200
        except AuthError as e:
            return jsonify({"error": str(e)}), 401
        except Exception as e:
            return jsonify({"error": "Internal server error"}), 500
    
    return app
