from src.api import AuthAPI
from src.database import init_database
from http.server import HTTPServer
from src.config import Config

def run_server(host: str = None, port: int = None):
    if host is None:
        host = Config.HOST
    if port is None:
        port = Config.PORT
    
    init_database()
    
    server_address = (host, port)
    httpd = HTTPServer(server_address, AuthAPI)
    print(f"Server running on http://{host}:{port}")
    print("Available endpoints:")
    print("  POST /register - Register new user")
    print("  POST /login - Login and get tokens")
    print("  POST /refresh - Refresh access token")
    print("  POST /revoke - Revoke token")
    print("  GET /protected - Access protected resource")
    print("\nPress Ctrl+C to stop")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.shutdown()
