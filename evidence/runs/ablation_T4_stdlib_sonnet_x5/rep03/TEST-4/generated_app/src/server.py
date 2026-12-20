"""HTTP server implementation using Python standard library."""

import http.server
import socketserver
from urllib.parse import urlparse
from typing import Callable

from html_generator import (
    generate_home_page,
    generate_about_page,
    generate_contact_page,
    generate_404_page
)


class SimpleHTMLHandler(http.server.BaseHTTPRequestHandler):
    """HTTP request handler that serves HTML content."""

    def do_GET(self) -> None:
        """Handle GET requests and route to appropriate content."""
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        # Route mapping
        routes = {
            '/': generate_home_page,
            '/about': generate_about_page,
            '/contact': generate_contact_page
        }

        if path in routes:
            self._send_html_response(200, routes[path]())
        else:
            self._send_html_response(404, generate_404_page())

    def _send_html_response(self, status_code: int, html_content: str) -> None:
        """Send an HTML response with the given status code and content."""
        self.send_response(status_code)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(html_content.encode('utf-8'))))
        self.end_headers()
        self.wfile.write(html_content.encode('utf-8'))

    def log_message(self, format: str, *args) -> None:
        """Log HTTP requests to stdout."""
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}")


def run_server(host: str = 'localhost', port: int = 8000) -> None:
    """Start the HTTP server on the specified host and port."""
    with socketserver.TCPServer((host, port), SimpleHTMLHandler) as httpd:
        print(f"Server running at http://{host}:{port}/")
        print("Press Ctrl+C to stop the server")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
