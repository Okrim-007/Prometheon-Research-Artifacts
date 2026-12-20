import http.server
import socketserver
from pathlib import Path
from src.handlers import SimpleHTMLHandler

def run_server(host='localhost', port=8000):
    """Start the HTTP server on the specified host and port."""
    with socketserver.TCPServer((host, port), SimpleHTMLHandler) as httpd:
        print(f"Server running at http://{host}:{port}/")
        print("Press Ctrl+C to stop the server")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
