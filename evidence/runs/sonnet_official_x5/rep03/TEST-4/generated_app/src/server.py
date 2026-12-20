from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import insert_text_entry, get_all_text_entries
from src.templates import render_index_page

class TextInputHandler(BaseHTTPRequestHandler):
    """HTTP request handler for the text input application."""
    
    def do_GET(self):
        """Handle GET requests."""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/' or parsed_path.path == '/index.html':
            entries = get_all_text_entries()
            html_content = render_index_page(entries)
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<html><body><h1>404 Not Found</h1></body></html>')
    
    def do_POST(self):
        """Handle POST requests."""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/submit':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            parsed_data = parse_qs(post_data)
            text_input = parsed_data.get('text_input', [''])[0]
            
            if text_input.strip():
                insert_text_entry(text_input)
            
            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<html><body><h1>404 Not Found</h1></body></html>')
    
    def log_message(self, format, *args):
        """Log HTTP requests to stdout."""
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}")

def run_server(host: str = 'localhost', port: int = 8000) -> None:
    """Start the HTTP server."""
    server_address = (host, port)
    httpd = HTTPServer(server_address, TextInputHandler)
    print(f"Server running on http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.shutdown()
