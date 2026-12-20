import http.server
import socketserver
from html_response import get_html_content

class CustomHTTPRequestHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        html_content = get_html_content()
        self.wfile.write(html_content.encode('utf-8'))
    
    def log_message(self, format, *args):
        print(f"[{self.client_address[0]}] {format % args}")

def run_server():
    PORT = 8000
    Handler = CustomHTTPRequestHandler
    with socketserver.TCPServer(('localhost', PORT), Handler) as httpd:
        print(f"Server running on http://localhost:{PORT}")
        print("Press Ctrl+C to stop")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped")

if __name__ == '__main__':
    run_server()
