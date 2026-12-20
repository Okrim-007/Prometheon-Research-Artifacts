from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import parse_qs

from service.auth_service import authenticate_user, refresh_tokens, revoke_token, is_token_blacklisted


class AuthHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status_code=200, content_type='application/json'):
        self.send_response(status_code)
        self.send_header('Content-type', content_type)
        self.end_headers()

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length).decode('utf-8')
        try:
            data = json.loads(body)
        except Exception:
            self._set_headers(400)
            self.wfile.write(json.dumps({'error': 'Invalid JSON'}).encode('utf-8'))
            return

        if self.path == '/login':
            self.login_endpoint(data)
        elif self.path == '/refresh':
            self.refresh_token_endpoint(data)
        elif self.path == '/logout':
            self.logout_endpoint(data)
        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({'error': 'Not found'}).encode('utf-8'))

    def login_endpoint(self, data):
        username = data.get('username')
        password = data.get('password')
        if not username or not password:
            self._set_headers(400)
            self.wfile.write(json.dumps({'error': 'Username and password required'}).encode('utf-8'))
            return
        tokens = authenticate_user(username, password)
        if not tokens:
            self._set_headers(401)
            self.wfile.write(json.dumps({'error': 'Invalid credentials'}).encode('utf-8'))
            return
        access_token, refresh_token = tokens
        self._set_headers(200)
        self.wfile.write(json.dumps({'access_token': access_token, 'refresh_token': refresh_token}).encode('utf-8'))

    def refresh_token_endpoint(self, data):
        refresh_token = data.get('refresh_token')
        if not refresh_token:
            self._set_headers(400)
            self.wfile.write(json.dumps({'error': 'Refresh token required'}).encode('utf-8'))
            return
        tokens = refresh_tokens(refresh_token)
        if not tokens:
            self._set_headers(401)
            self.wfile.write(json.dumps({'error': 'Invalid or revoked refresh token'}).encode('utf-8'))
            return
        access_token, new_refresh_token = tokens
        self._set_headers(200)
        self.wfile.write(json.dumps({'access_token': access_token, 'refresh_token': new_refresh_token}).encode('utf-8'))

    def logout_endpoint(self, data):
        token = data.get('token')
        if not token:
            self._set_headers(400)
            self.wfile.write(json.dumps({'error': 'Token required'}).encode('utf-8'))
            return
        revoke_token(token)
        self._set_headers(200)
        self.wfile.write(json.dumps({'message': 'Token revoked'}).encode('utf-8'))


def run(server_class=HTTPServer, handler_class=AuthHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting httpd on port {port}...')
    httpd.serve_forever()


if __name__ == '__main__':
    run()
