"""Main HTTP server implementation."""
import http.server
import socketserver
from src.handlers import SimpleHTMLHandler

def run_server(host: str = '127.0.0.1', port: int = 8000):
    """Start the HTTP server.
    
    Args:
        host: Host address to bind to (default: localhost only)
        port: Port number to listen on (default: 8000)
    """
    with socketserver.TCPServer((host, port), SimpleHTMLHandler) as httpd:
        print(f"Server running on http://{host}:{port}")
        print("Press Ctrl+C to stop the server")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == '__main__':
    run_server()
