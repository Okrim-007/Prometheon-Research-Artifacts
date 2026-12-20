import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from src.auth_service import AuthService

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
            status_code = 201 if result['success'] else 400
            self._send_json_response(status_code, result)
        
        elif path == '/login':
            data = self._read_json_body()
            username = data.get('username', '')
            password = data.get('password', '')
            
            if not username or not password:
                self._send_json_response(400, {'error': 'Username and password required'})
                return
            
            result = AuthService.login(username, password)
            status_code = 200 if result['success'] else 401
            self._send_json_response(status_code, result)
        
        elif path == '/refresh':
            data = self._read_json_body()
            refresh_token = data.get('refresh_token', '')
            
            if not refresh_token:
                self._send_json_response(400, {'error': 'Refresh token required'})
                return
            
            result = AuthService.refresh(refresh_token)
            status_code = 200 if result['success'] else 401
            self._send_json_response(status_code, result)
        
        elif path == '/revoke':
            data = self._read_json_body()
            refresh_token = data.get('refresh_token', '')
            
            if not refresh_token:
                self._send_json_response(400, {'error': 'Refresh token required'})
                return
            
            result = AuthService.revoke_refresh_token(refresh_token)
            self._send_json_response(200, result)
        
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
            status_code = 200 if result['success'] else 401
            
            if result['success']:
                response = {
                    'message': 'Access granted',
                    'user_id': result['user_id'],
                    'username': result['username']
                }
                self._send_json_response(status_code, response)
            else:
                self._send_json_response(status_code, result)
        
        else:
            self._send_json_response(404, {'error': 'Not found'})
    
    def log_message(self, format, *args):
        pass
