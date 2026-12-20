from src.api import AuthAPI
from src.database import init_database
from http.server import HTTPServer
from src.config import SERVER_HOST, SERVER_PORT

def run_server():
    init_database()
    server_address = (SERVER_HOST, SERVER_PORT)
    httpd = HTTPServer(server_address, AuthAPI)
    print(f"Server running on http://{SERVER_HOST}:{SERVER_PORT}")
    print("Available endpoints:")
    print("  POST /register - Register new user")
    print("  POST /login - Login and get tokens")
    print("  POST /refresh - Refresh access token")
    print("  POST /revoke - Revoke refresh token")
    print("  GET /protected - Access protected resource")
    httpd.serve_forever()
