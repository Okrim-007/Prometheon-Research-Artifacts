#!/usr/bin/env python3
"""HTTP server for text submission form."""

import http.server
import urllib.parse
from templates import generate_page_html


class FormHandler(http.server.BaseHTTPRequestHandler):
    """Handle GET and POST requests for the form application."""
    
    def do_GET(self):
        """Handle GET requests - serve the initial form page."""
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html = generate_page_html()
            self.wfile.write(html.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<html><body><h1>404 Not Found</h1></body></html>')
    
    def do_POST(self):
        """Handle POST requests - process form submission and display result."""
        if self.path == '/':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            # Parse form data
            parsed_data = urllib.parse.parse_qs(post_data)
            submitted_text = parsed_data.get('text_input', [''])[0]
            
            # Send response with submitted text displayed
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html = generate_page_html(submitted_text=submitted_text)
            self.wfile.write(html.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<html><body><h1>404 Not Found</h1></body></html>')
    
    def log_message(self, format, *args):
        """Log server messages to stdout."""
        print(f"{self.address_string()} - {format % args}")


def main():
    """Start the HTTP server."""
    host = 'localhost'
    port = 8000
    
    server_address = (host, port)
    httpd = http.server.HTTPServer(server_address, FormHandler)
    
    print(f"Server running on http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.shutdown()


if __name__ == '__main__':
    main()
