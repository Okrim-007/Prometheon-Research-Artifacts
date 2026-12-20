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
        return json.loads(body.decode('utf-8'))
    
    def _get_bearer_token(self) -> str:
        auth_header = self.headers.get('Authorization', '')
        if auth_header.startswith('Bearer '):
            return auth_header[7:]
        return ''
    
    def do_POST(self):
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
            self._send_json_response(404, {'error': 'Not found'})
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/api/protected':
            self._handle_protected()
        else:
            self._send_json_response(404, {'error': 'Not found'})
    
    def _handle_register(self):
        try:
            data = self._read_json_body()
            username = data.get('username', '').strip()
            password = data.get('password', '')
            
            if not username or not password:
                self._send_json_response(400, {'error': 'Username and password required'})
                return
            
            result = AuthService.register(username, password)
            
            if result['success']:
                self._send_json_response(201, {
                    'message': 'User registered successfully',
                    'user_id': result['user_id'],
                    'username': result['username']
                })
            else:
                self._send_json_response(400, {'error': result['error']})
        except Exception as e:
            self._send_json_response(500, {'error': str(e)})
    
    def _handle_login(self):
        try:
            data = self._read_json_body()
            username = data.get('username', '').strip()
            password = data.get('password', '')
            
            if not username or not password:
                self._send_json_response(400, {'error': 'Username and password required'})
                return
            
            result = AuthService.login(username, password)
            
            if result['success']:
                self._send_json_response(200, {
                    'access_token': result['access_token'],
                    'refresh_token': result['refresh_token'],
                    'user_id': result['user_id'],
                    'username': result['username']
                })
            else:
                self._send_json_response(401, {'error': result['error']})
        except Exception as e:
            self._send_json_response(500, {'error': str(e)})
    
    def _handle_refresh(self):
        try:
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
        except Exception as e:
            self._send_json_response(500, {'error': str(e)})
    
    def _handle_revoke(self):
        try:
            data = self._read_json_body()
            refresh_token = data.get('refresh_token', '')
            
            if not refresh_token:
                self._send_json_response(400, {'error': 'Refresh token required'})
                return
            
            result = AuthService.revoke(refresh_token)
            
            if result['success']:
                self._send_json_response(200, {'message': result['message']})
            else:
                self._send_json_response(400, {'error': result['error']})
        except Exception as e:
            self._send_json_response(500, {'error': str(e)})
    
    def _handle_protected(self):
        try:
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
        except Exception as e:
            self._send_json_response(500, {'error': str(e)})
    
    def log_message(self, format, *args):
        pass
