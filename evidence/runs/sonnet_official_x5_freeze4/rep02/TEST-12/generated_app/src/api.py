import http.server
import json
from urllib.parse import urlparse, parse_qs
from src.auth_service import AuthService
from src.database import init_database

class AuthAPIHandler(http.server.BaseHTTPRequestHandler):
    def _send_json_response(self, status_code: int, data: dict):
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def _get_json_body(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        return json.loads(body.decode())
    
    def _get_bearer_token(self):
        auth_header = self.headers.get('Authorization', '')
        if auth_header.startswith('Bearer '):
            return auth_header[7:]
        return None
    
    def do_POST(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/register':
            try:
                data = self._get_json_body()
                username = data.get('username')
                password = data.get('password')
                
                if not username or not password:
                    self._send_json_response(400, {'error': 'Username and password required'})
                    return
                
                result = AuthService.register(username, password)
                
                if result['success']:
                    self._send_json_response(201, result)
                else:
                    self._send_json_response(400, result)
            except Exception as e:
                self._send_json_response(500, {'error': str(e)})
        
        elif path == '/login':
            try:
                data = self._get_json_body()
                username = data.get('username')
                password = data.get('password')
                
                if not username or not password:
                    self._send_json_response(400, {'error': 'Username and password required'})
                    return
                
                result = AuthService.login(username, password)
                
                if result['success']:
                    self._send_json_response(200, result)
                else:
                    self._send_json_response(401, result)
            except Exception as e:
                self._send_json_response(500, {'error': str(e)})
        
        elif path == '/refresh':
            try:
                data = self._get_json_body()
                refresh_token = data.get('refresh_token')
                
                if not refresh_token:
                    self._send_json_response(400, {'error': 'Refresh token required'})
                    return
                
                result = AuthService.refresh(refresh_token)
                
                if result['success']:
                    self._send_json_response(200, result)
                else:
                    self._send_json_response(401, result)
            except Exception as e:
                self._send_json_response(500, {'error': str(e)})
        
        elif path == '/logout':
            try:
                access_token = self._get_bearer_token()
                
                if not access_token:
                    self._send_json_response(400, {'error': 'Access token required'})
                    return
                
                result = AuthService.logout(access_token)
                
                if result['success']:
                    self._send_json_response(200, result)
                else:
                    self._send_json_response(400, result)
            except Exception as e:
                self._send_json_response(500, {'error': str(e)})
        
        else:
            self._send_json_response(404, {'error': 'Not found'})
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/verify':
            try:
                access_token = self._get_bearer_token()
                
                if not access_token:
                    self._send_json_response(400, {'error': 'Access token required'})
                    return
                
                result = AuthService.verify_access_token(access_token)
                
                if result['success']:
                    self._send_json_response(200, result)
                else:
                    self._send_json_response(401, result)
            except Exception as e:
                self._send_json_response(500, {'error': str(e)})
        else:
            self._send_json_response(404, {'error': 'Not found'})
    
    def log_message(self, format, *args):
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}")

def run_server(host='127.0.0.1', port=8000):
    server_address = (host, port)
    httpd = http.server.HTTPServer(server_address, AuthAPIHandler)
    print(f"Server running on http://{host}:{port}")
    print("Available endpoints:")
    print("  POST /register - Register new user")
    print("  POST /login - Login and get tokens")
    print("  POST /refresh - Refresh access token")
    print("  POST /logout - Logout and revoke tokens")
    print("  GET /verify - Verify access token")
    httpd.serve_forever()
