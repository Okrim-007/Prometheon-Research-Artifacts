import http.server
import urllib.parse
from src.pages import create_home_page, create_error_page

class SimpleHTMLHandler(http.server.BaseHTTPRequestHandler):
    """Custom HTTP request handler for serving HTML pages."""
    
    def do_GET(self):
        """Handle GET requests."""
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        
        if path == '/' or path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html_content = create_home_page()
            self.wfile.write(html_content.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html_content = create_error_page(404, 'Page not found')
            self.wfile.write(html_content.encode('utf-8'))
    
    def do_POST(self):
        """Handle POST requests - return 405 Method Not Allowed."""
        self.send_error(405, 'Method Not Allowed')
    
    def do_PUT(self):
        """Handle PUT requests - return 405 Method Not Allowed."""
        self.send_error(405, 'Method Not Allowed')
    
    def do_DELETE(self):
        """Handle DELETE requests - return 405 Method Not Allowed."""
        self.send_error(405, 'Method Not Allowed')
    
    def log_message(self, format, *args):
        """Log HTTP requests to stdout."""
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}")
