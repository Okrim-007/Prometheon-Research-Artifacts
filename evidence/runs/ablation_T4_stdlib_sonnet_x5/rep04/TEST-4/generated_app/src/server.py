"""Main HTTP server implementation using http.server from standard library."""
import http.server
import socketserver
from pathlib import Path
from src.handlers import SimpleHTMLHandler

def run_server(host: str = 'localhost', port: int = 8000):
    """Start the HTTP server.
    
    Args:
        host: Host address to bind to (default: localhost)
        port: Port number to listen on (default: 8000)
    """
    server_address = (host, port)
    
    # Create server with reusable address
    with socketserver.TCPServer(server_address, SimpleHTMLHandler) as httpd:
        httpd.allow_reuse_address = True
        print(f"Server running on http://{host}:{port}")
        print("Press Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
