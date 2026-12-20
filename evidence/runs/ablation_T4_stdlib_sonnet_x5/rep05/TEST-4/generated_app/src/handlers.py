"""Custom HTTP request handler."""
import http.server
from src.content import generate_html_page, generate_404_page

class SimpleHTMLHandler(http.server.BaseHTTPRequestHandler):
    """Custom HTTP request handler that routes requests and generates HTML responses."""
    
    def do_GET(self):
        """Handle GET requests with deterministic routing."""
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            content = """<p>Welcome to the simple HTTP server!</p>
            <p>Available pages:</p>
            <ul>
                <li><a href="/">Home</a></li>
                <li><a href="/about">About</a></li>
                <li><a href="/contact">Contact</a></li>
            </ul>"""
            html = generate_html_page("Home", content)
            self.wfile.write(html.encode('utf-8'))
        
        elif self.path == '/about':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            content = """<p>This is a simple HTTP server built with Python's standard library.</p>
            <p>It demonstrates basic routing and HTML generation.</p>
            <p><a href="/">Back to home</a></p>"""
            html = generate_html_page("About", content)
            self.wfile.write(html.encode('utf-8'))
        
        elif self.path == '/contact':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            content = """<p>Contact information:</p>
            <ul>
                <li>Email: example@localhost</li>
                <li>Location: Local machine</li>
            </ul>
            <p><a href="/">Back to home</a></p>"""
            html = generate_html_page("Contact", content)
            self.wfile.write(html.encode('utf-8'))
        
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html = generate_404_page()
            self.wfile.write(html.encode('utf-8'))
    
    def do_POST(self):
        """Reject POST requests with 405 Method Not Allowed."""
        self.send_response(405)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        content = "<p>POST method is not allowed on this server.</p>"
        html = generate_html_page("405 - Method Not Allowed", content)
        self.wfile.write(html.encode('utf-8'))
    
    def do_PUT(self):
        """Reject PUT requests with 405 Method Not Allowed."""
        self.send_response(405)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        content = "<p>PUT method is not allowed on this server.</p>"
        html = generate_html_page("405 - Method Not Allowed", content)
        self.wfile.write(html.encode('utf-8'))
    
    def do_DELETE(self):
        """Reject DELETE requests with 405 Method Not Allowed."""
        self.send_response(405)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        content = "<p>DELETE method is not allowed on this server.</p>"
        html = generate_html_page("405 - Method Not Allowed", content)
        self.wfile.write(html.encode('utf-8'))
    
    def log_message(self, format, *args):
        """Log HTTP requests to stdout."""
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}")
