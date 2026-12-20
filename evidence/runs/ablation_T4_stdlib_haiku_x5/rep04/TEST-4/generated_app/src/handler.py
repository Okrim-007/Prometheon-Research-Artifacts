from http.server import BaseHTTPRequestHandler
from src.response import HTMLResponse, get_html_body

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            response = HTMLResponse(200, "text/html; charset=utf-8")
            html_body = get_html_body()
            
            self.send_response(response.status_code)
            self.send_header("Content-Type", response.content_type)
            self.send_header("Content-Length", str(len(html_body.encode('utf-8'))))
            self.end_headers()
            self.wfile.write(html_body.encode('utf-8'))
        else:
            response = HTMLResponse(404, "text/html; charset=utf-8")
            error_body = "<html><body><h1>404 Not Found</h1></body></html>"
            
            self.send_response(response.status_code)
            self.send_header("Content-Type", response.content_type)
            self.send_header("Content-Length", str(len(error_body.encode('utf-8'))))
            self.end_headers()
            self.wfile.write(error_body.encode('utf-8'))
    
    def log_message(self, format, *args):
        print(f"[{self.client_address[0]}] {format % args}")
