from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs
import html
from templates import generate_page_html


class TextDisplayHandler(BaseHTTPRequestHandler):
    """Request handler that processes form submissions and generates HTML responses."""
    
    def do_GET(self):
        """Handle GET requests by serving the form page."""
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            page_html = generate_page_html()
            self.wfile.write(page_html.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<html><body><h1>404 Not Found</h1></body></html>')
    
    def do_POST(self):
        """Handle POST requests by processing form data and displaying submitted text."""
        if self.path == '/':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            parsed_data = parse_qs(post_data)
            submitted_text = parsed_data.get('text_input', [''])[0]
            
            escaped_text = html.escape(submitted_text)
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            page_html = generate_page_html(escaped_text if escaped_text else None)
            self.wfile.write(page_html.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<html><body><h1>404 Not Found</h1></body></html>')
    
    def log_message(self, format, *args):
        """Log HTTP requests to stdout."""
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}")
