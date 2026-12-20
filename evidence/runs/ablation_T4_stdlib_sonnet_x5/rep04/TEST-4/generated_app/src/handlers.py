"""HTTP request routing and HTML response generation."""
import http.server
import urllib.parse
from src.pages import create_home_page, create_error_page, generate_html_page

class SimpleHTMLHandler(http.server.BaseHTTPRequestHandler):
    """Custom HTTP request handler for serving HTML pages."""
    
    def do_GET(self):
        """Handle GET requests and route to appropriate page."""
        # Parse the URL path
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        
        # Route to appropriate handler
        if path == '/' or path == '/index.html':
            self._serve_home()
        elif path == '/about':
            self._serve_about()
        elif path == '/contact':
            self._serve_contact()
        else:
            self._serve_not_found()
    
    def _serve_home(self):
        """Serve the home page."""
        html = create_home_page()
        self._send_html_response(200, html)
    
    def _serve_about(self):
        """Serve the about page."""
        body = """<p>This is a simple HTTP server built with Python's standard library.</p>
        <p>It demonstrates basic request handling and HTML generation.</p>
        <p><a href="/">Back to Home</a></p>"""
        html = generate_html_page("About", body)
        self._send_html_response(200, html)
    
    def _serve_contact(self):
        """Serve the contact page."""
        body = """<p>Contact information:</p>
        <ul>
            <li>Email: example@localhost</li>
            <li>Location: Local Server</li>
        </ul>
        <p><a href="/">Back to Home</a></p>"""
        html = generate_html_page("Contact", body)
        self._send_html_response(200, html)
    
    def _serve_not_found(self):
        """Serve a 404 error page."""
        html = create_error_page(404, "The requested page was not found.")
        self._send_html_response(404, html)
    
    def _send_html_response(self, status_code: int, html: str):
        """Send an HTML response with proper headers.
        
        Args:
            status_code: HTTP status code
            html: HTML content to send
        """
        self.send_response(status_code)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(html.encode('utf-8'))))
        self.end_headers()
        self.wfile.write(html.encode('utf-8'))
    
    def log_message(self, format, *args):
        """Override to customize logging format."""
        print(f"[{self.log_date_time_string()}] {format % args}")
