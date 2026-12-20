from http.server import HTTPServer
from src.api import AuthAPI
from src.database import init_database
from src.config import SERVER_HOST, SERVER_PORT

def run_server():
    init_database()
    
    server_address = (SERVER_HOST, SERVER_PORT)
    httpd = HTTPServer(server_address, AuthAPI)
    
    print(f"Server running on http://{SERVER_HOST}:{SERVER_PORT}")
    print("Available endpoints:")
    print("  POST /api/register")
    print("  POST /api/login")
    print("  POST /api/refresh")
    print("  POST /api/revoke")
    print("  GET  /api/protected")
    print("\nPress Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.shutdown()
