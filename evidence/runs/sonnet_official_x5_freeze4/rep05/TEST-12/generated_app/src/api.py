import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from typing import Dict, Any, Optional
from src.auth_service import AuthService

class AuthAPI(BaseHTTPRequestHandler):
    """REST API endpoints for authentication."""
    
    auth_service: AuthService = None
    
    def _set_headers(self, status_code: int = 200, content_type: str = 'application/json'):
        """Set response headers."""
        self.send_response(status_code)
        self.send_header('Content-Type', content_type)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()
    
    def _send_json(self, data: Dict[str, Any], status_code: int = 200):
        """Send JSON response."""
        self._set_headers(status_code)
        self.wfile.write(json.dumps(data).encode())
    
    def _read_json(self) -> Optional[Dict[str, Any]]:
        """Read JSON from request body."""
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length == 0:
                return None
            body = self.rfile.read(content_length)
            return json.loads(body.decode())
        except Exception:
            return None
    
    def _get_bearer_token(self) -> Optional[str]:
        """Extract bearer token from Authorization header."""
        auth_header = self.headers.get('Authorization', '')
        if auth_header.startswith('Bearer '):
            return auth_header[7:]
        return None
    
    def do_OPTIONS(self):
        """Handle OPTIONS requests for CORS."""
        self._set_headers(204)
    
    def do_POST(self):
        """Handle POST requests."""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/api/register':
            self._handle_register()
        elif path == '/api/login':
            self._handle_login()
        elif path == '/api/refresh':
            self._handle_refresh()
        elif path == '/api/revoke':
            self._handle_revoke()
        else:
            self._send_json({'error': 'Not found'}, 404)
    
    def do_GET(self):
        """Handle GET requests."""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/api/protected':
            self._handle_protected()
        elif path == '/api/health':
            self._send_json({'status': 'ok'})
        else:
            self._send_json({'error': 'Not found'}, 404)
    
    def _handle_register(self):
        """Handle user registration."""
        data = self._read_json()
        if not data:
            self._send_json({'error': 'Invalid request body'}, 400)
            return
        
        username = data.get('username')
        password = data.get('password')
        
        success, message = self.auth_service.register(username, password)
        if success:
            self._send_json({'message': message}, 201)
        else:
            self._send_json({'error': message}, 400)
    
    def _handle_login(self):
        """Handle user login."""
        data = self._read_json()
        if not data:
            self._send_json({'error': 'Invalid request body'}, 400)
            return
        
        username = data.get('username')
        password = data.get('password')
        
        success, tokens, error = self.auth_service.login(username, password)
        if success:
            self._send_json(tokens, 200)
        else:
            self._send_json({'error': error}, 401)
    
    def _handle_refresh(self):
        """Handle token refresh."""
        data = self._read_json()
        if not data:
            self._send_json({'error': 'Invalid request body'}, 400)
            return
        
        refresh_token = data.get('refresh_token')
        if not refresh_token:
            self._send_json({'error': 'Refresh token required'}, 400)
            return
        
        success, tokens, error = self.auth_service.refresh(refresh_token)
        if success:
            self._send_json(tokens, 200)
        else:
            self._send_json({'error': error}, 401)
    
    def _handle_revoke(self):
        """Handle token revocation."""
        data = self._read_json()
        if not data:
            self._send_json({'error': 'Invalid request body'}, 400)
            return
        
        refresh_token = data.get('refresh_token')
        if not refresh_token:
            self._send_json({'error': 'Refresh token required'}, 400)
            return
        
        success, message = self.auth_service.revoke(refresh_token)
        if success:
            self._send_json({'message': message}, 200)
        else:
            self._send_json({'error': message}, 400)
    
    def _handle_protected(self):
        """Handle protected resource access."""
        access_token = self._get_bearer_token()
        if not access_token:
            self._send_json({'error': 'Authorization header required'}, 401)
            return
        
        success, user_info, error = self.auth_service.verify_access_token(access_token)
        if success:
            self._send_json({
                'message': 'Access granted',
                'user': user_info
            }, 200)
        else:
            self._send_json({'error': error}, 401)
    
    def log_message(self, format, *args):
        """Override to customize logging."""
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}")
