import asyncio
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlparse, parse_qs
from src.auth_service import authenticate_user, refresh_tokens, blacklist_token, verify_token

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status_code=200, content_type="application/json"):
        self.send_response(status_code)
        self.send_header("Content-type", content_type)
        self.end_headers()

    def _parse_json_body(self):
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length == 0:
            return None
        body = self.rfile.read(content_length)
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            return None

    def do_POST(self):
        parsed_path = urlparse(self.path)
        if parsed_path.path == "/login":
            asyncio.run(self.login_endpoint())
        elif parsed_path.path == "/refresh":
            asyncio.run(self.refresh_token_endpoint())
        elif parsed_path.path == "/logout":
            asyncio.run(self.logout_endpoint())
        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({"error": "Not found"}).encode())

    async def login_endpoint(self):
        data = self._parse_json_body()
        if not data or "username" not in data or "password" not in data:
            self._set_headers(400)
            self.wfile.write(json.dumps({"error": "Missing username or password"}).encode())
            return

        tokens = await authenticate_user(data["username"], data["password"])
        if tokens is None:
            self._set_headers(401)
            self.wfile.write(json.dumps({"error": "Invalid credentials"}).encode())
            return

        self._set_headers(200)
        self.wfile.write(json.dumps(tokens).encode())

    async def refresh_token_endpoint(self):
        data = self._parse_json_body()
        if not data or "refresh_token" not in data:
            self._set_headers(400)
            self.wfile.write(json.dumps({"error": "Missing refresh_token"}).encode())
            return

        tokens = await refresh_tokens(data["refresh_token"])
        if tokens is None:
            self._set_headers(401)
            self.wfile.write(json.dumps({"error": "Invalid or expired refresh token"}).encode())
            return

        self._set_headers(200)
        self.wfile.write(json.dumps(tokens).encode())

    async def logout_endpoint(self):
        data = self._parse_json_body()
        if not data or "token" not in data:
            self._set_headers(400)
            self.wfile.write(json.dumps({"error": "Missing token"}).encode())
            return

        await blacklist_token(data["token"])
        self._set_headers(200)
        self.wfile.write(json.dumps({"message": "Token blacklisted successfully"}).encode())


def run(server_class=HTTPServer, handler_class=SimpleHTTPRequestHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting httpd on port {port}...')
    httpd.serve_forever()

if __name__ == '__main__':
    import src.persistence as persistence
    asyncio.run(persistence.initialize_database())
    run()
