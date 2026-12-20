from http.server import SimpleHTTPRequestHandler
from src.response import HTMLResponse, get_html_body

class CustomHTTPRequestHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            response = HTMLResponse(200, 'text/html', get_html_body())
            self.send_response(response.status_code)
            self.send_header('Content-type', response.content_type)
            self.end_headers()
            self.wfile.write(response.body.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b'<html><body><h1>404 Not Found</h1></body></html>')
    
    def log_message(self, format, *args):
        print(f"[{self.client_address[0]}] {format % args}")
