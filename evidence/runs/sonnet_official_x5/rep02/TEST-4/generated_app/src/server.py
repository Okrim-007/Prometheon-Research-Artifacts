from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import sys

from database import Database, insert_text_entry, get_all_text_entries
from templates import render_form_page, render_display_page

class TextServer(BaseHTTPRequestHandler):
    db = None
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/' or parsed_path.path == '/form':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html = render_form_page()
            self.wfile.write(html.encode('utf-8'))
        
        elif parsed_path.path == '/display':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            entries = get_all_text_entries(self.db)
            html = render_display_page(entries)
            self.wfile.write(html.encode('utf-8'))
        
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b'<h1>404 Not Found</h1>')
    
    def do_POST(self):
        if self.path == '/submit':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            params = parse_qs(post_data)
            
            content = params.get('content', [''])[0]
            
            if content:
                insert_text_entry(self.db, content)
            
            self.send_response(303)
            self.send_header('Location', '/display')
            self.end_headers()
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b'<h1>404 Not Found</h1>')
    
    def log_message(self, format, *args):
        sys.stdout.write(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}\n")

def run_server(db: Database, host: str = 'localhost', port: int = 8000):
    TextServer.db = db
    server_address = (host, port)
    httpd = HTTPServer(server_address, TextServer)
    print(f"Server running on http://{host}:{port}")
    print(f"Press Ctrl+C to stop the server")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.shutdown()
