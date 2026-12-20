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
    
    def do_POST(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/register':
            try:
                data = self._read_json_body()
                username = data.get('username', '')
                password = data.get('password', '')
                
                if not username or not password:
                    self._send_json_response(400, {"error": "Username and password required"})
                    return
                
                result = AuthService.register(username, password)
                if result["success"]:
                    self._send_json_response(201, result)
                else:
                    self._send_json_response(400, result)
            except Exception as e:
                self._send_json_response(500, {"error": str(e)})
        
        elif path == '/login':
            try:
                data = self._read_json_body()
                username = data.get('username', '')
                password = data.get('password', '')
                
                if not username or not password:
                    self._send_json_response(400, {"error": "Username and password required"})
                    return
                
                result = AuthService.login(username, password)
                if result["success"]:
                    self._send_json_response(200, result)
                else:
                    self._send_json_response(401, result)
            except Exception as e:
                self._send_json_response(500, {"error": str(e)})
        
        elif path == '/refresh':
            try:
                data = self._read_json_body()
                refresh_token = data.get('refresh_token', '')
                
                if not refresh_token:
                    self._send_json_response(400, {"error": "Refresh token required"})
                    return
                
                result = AuthService.refresh(refresh_token)
                if result["success"]:
                    self._send_json_response(200, result)
                else:
                    self._send_json_response(401, result)
            except Exception as e:
                self._send_json_response(500, {"error": str(e)})
        
        elif path == '/revoke':
            try:
                data = self._read_json_body()
                refresh_token = data.get('refresh_token', '')
                
                if not refresh_token:
                    self._send_json_response(400, {"error": "Refresh token required"})
                    return
                
                result = AuthService.revoke(refresh_token)
                if result["success"]:
                    self._send_json_response(200, result)
                else:
                    self._send_json_response(400, result)
            except Exception as e:
                self._send_json_response(500, {"error": str(e)})
        
        else:
            self._send_json_response(404, {"error": "Not found"})
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/protected':
            try:
                auth_header = self.headers.get('Authorization', '')
                if not auth_header.startswith('Bearer '):
                    self._send_json_response(401, {"error": "Authorization header required"})
                    return
                
                access_token = auth_header[7:]
                result = AuthService.verify_access_token(access_token)
                
                if result["success"]:
                    self._send_json_response(200, {
                        "message": "Access granted",
                        "user_id": result["user_id"],
                        "username": result["username"]
                    })
                else:
                    self._send_json_response(401, result)
            except Exception as e:
                self._send_json_response(500, {"error": str(e)})
        else:
            self._send_json_response(404, {"error": "Not found"})
    
    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}")
