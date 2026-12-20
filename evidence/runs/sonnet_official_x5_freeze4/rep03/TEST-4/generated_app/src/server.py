#!/usr/bin/env python3
"""HTTP server implementation for text display application."""

import http.server
import urllib.parse
from datetime import datetime
from templates import generate_page_html


class TextDisplayHandler(http.server.BaseHTTPRequestHandler):
    """Handler for GET and POST requests."""

    def do_GET(self):
        """Handle GET requests - serve the initial page."""
        if self.path == '/' or self.path == '/index.html':
            html_content = generate_page_html()
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))
        else:
            self.send_error(404, 'File Not Found')

    def do_POST(self):
        """Handle POST requests - process form submission."""
        if self.path == '/' or self.path == '/index.html':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            # Parse form data
            params = urllib.parse.parse_qs(post_data)
            user_text = params.get('user_text', [''])[0]
            
            # Generate page with submitted text
            html_content = generate_page_html(submitted_text=user_text)
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))
        else:
            self.send_error(404, 'File Not Found')

    def log_message(self, format, *args):
        """Log requests with timestamp."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{timestamp}] {self.address_string()} - {format % args}")


def main(port=8000):
    """Start the HTTP server."""
    server_address = ('localhost', port)
    httpd = http.server.HTTPServer(server_address, TextDisplayHandler)
    print(f"Server running on http://localhost:{port}")
    print("Press Ctrl+C to stop the server")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.shutdown()


if __name__ == '__main__':
    main()
