from http.server import BaseHTTPRequestHandler
from src.response import generate_html_response

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        response_body = generate_html_response()
        self.wfile.write(response_body)
    
    def log_message(self, format, *args):
        print(f"[{self.client_address[0]}] {format % args}")
