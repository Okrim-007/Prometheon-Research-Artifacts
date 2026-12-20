"""Main HTTP server implementation using http.server from stdlib."""

import http.server
import socketserver
from urllib.parse import urlparse
from datetime import datetime
import sys

from pages import generate_home_page, generate_404_page


class SimpleHTMLHandler(http.server.BaseHTTPRequestHandler):
    """Custom HTTP request handler for serving HTML pages."""

    def do_GET(self):
        """Handle GET requests."""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Log the request
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] GET {path} from {self.client_address[0]}")
        
        # Route handling
        if path == '/' or path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html_content = generate_home_page()
            self.wfile.write(html_content.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html_content = generate_404_page(path)
            self.wfile.write(html_content.encode('utf-8'))

    def log_message(self, format, *args):
        """Override to suppress default logging (we handle it in do_GET)."""
        pass


def run_server(port: int = 8000, host: str = 'localhost'):
    """Start the HTTP server."""
    handler = SimpleHTMLHandler
    
    try:
        with socketserver.TCPServer((host, port), handler) as httpd:
            print(f"Server started at http://{host}:{port}/")
            print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("Press Ctrl+C to stop the server\n")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped by user")
        sys.exit(0)
    except OSError as e:
        print(f"Error starting server: {e}")
        sys.exit(1)


if __name__ == '__main__':
    # Parse command line arguments for port if provided
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port number: {sys.argv[1]}")
            print("Usage: python server.py [port]")
            sys.exit(1)
    
    run_server(port=port)
