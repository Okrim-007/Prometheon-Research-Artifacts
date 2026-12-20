from http.server import HTTPServer
from src.api import AuthAPI
from src.auth_service import AuthService
from src.database import init_database

def run_server(host: str, port: int, jwt_secret: str, db_path, access_expiry: int, refresh_expiry: int):
    """Initialize and run the HTTP server."""
    # Initialize database
    init_database(db_path)
    
    # Create auth service
    auth_service = AuthService(jwt_secret, access_expiry, refresh_expiry)
    
    # Set auth service on handler class
    AuthAPI.auth_service = auth_service
    
    # Create and start server
    server = HTTPServer((host, port), AuthAPI)
    print(f"Server running on http://{host}:{port}")
    print(f"Database: {db_path}")
    print("\nAvailable endpoints:")
    print("  POST /api/register - Register new user")
    print("  POST /api/login - Login and get tokens")
    print("  POST /api/refresh - Refresh access token")
    print("  POST /api/revoke - Revoke refresh token")
    print("  GET  /api/protected - Access protected resource")
    print("  GET  /api/health - Health check")
    print("\nPress Ctrl+C to stop the server")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.shutdown()
