from src.auth_service import AuthService
import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

class AuthAPI(BaseHTTPRequestHandler):
    def _send_json_response(self, status_code: int, data: dict):
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))
    
    def _read_json_body(self) -> dict:
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        try:
            return json.loads(body.decode('utf-8'))
        except:
            return {}
    
    def _get_bearer_token(self) -> str:
        auth_header = self.headers.get('Authorization', '')
        if auth_header.startswith('Bearer '):
            return auth_header[7:]
        return ''
    
    def do_POST(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/register':
            data = self._read_json_body()
            username = data.get('username', '')
            password = data.get('password', '')
            
            if not username or not password:
                self._send_json_response(400, {'error': 'Username and password required'})
                return
            
            result = AuthService.register(username, password)
            if result['success']:
                self._send_json_response(201, {'message': 'User registered', 'user_id': result['user_id']})
            else:
                self._send_json_response(400, {'error': result['error']})
        
        elif path == '/login':
            data = self._read_json_body()
            username = data.get('username', '')
            password = data.get('password', '')
            
            if not username or not password:
                self._send_json_response(400, {'error': 'Username and password required'})
                return
            
            result = AuthService.login(username, password)
            if result['success']:
                self._send_json_response(200, {
                    'access_token': result['access_token'],
                    'refresh_token': result['refresh_token']
                })
            else:
                self._send_json_response(401, {'error': result['error']})
        
        elif path == '/refresh':
            data = self._read_json_body()
            refresh_token = data.get('refresh_token', '')
            
            if not refresh_token:
                self._send_json_response(400, {'error': 'Refresh token required'})
                return
            
            result = AuthService.refresh(refresh_token)
            if result['success']:
                self._send_json_response(200, {
                    'access_token': result['access_token'],
                    'refresh_token': result['refresh_token']
                })
            else:
                self._send_json_response(401, {'error': result['error']})
        
        elif path == '/revoke':
            data = self._read_json_body()
            token = data.get('token', '')
            token_type = data.get('token_type', 'refresh')
            
            if not token:
                self._send_json_response(400, {'error': 'Token required'})
                return
            
            if token_type == 'refresh':
                result = AuthService.revoke_refresh_token(token)
            else:
                result = AuthService.revoke_access_token(token)
            
            if result['success']:
                self._send_json_response(200, {'message': result['message']})
            else:
                self._send_json_response(400, {'error': result['error']})
        
        else:
            self._send_json_response(404, {'error': 'Not found'})
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/protected':
            access_token = self._get_bearer_token()
            
            if not access_token:
                self._send_json_response(401, {'error': 'Access token required'})
                return
            
            result = AuthService.verify_access_token(access_token)
            if result['success']:
                self._send_json_response(200, {
                    'message': 'Access granted',
                    'user_id': result['user_id'],
                    'username': result['username']
                })
            else:
                self._send_json_response(401, {'error': result['error']})
        
        else:
            self._send_json_response(404, {'error': 'Not found'})
    
    def log_message(self, format, *args):
        pass
