import http.server
import socketserver
import os

PORT = 8000

class SPARequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(os.path.dirname(__file__), 'static'), **kwargs)

    def do_GET(self):
        # Serve index.html for root or unknown paths to support SPA routing
        if self.path == '/' or not self.path.startswith('/static/'):
            self.path = '/index.html'
        return super().do_GET()

def run_server():
    with socketserver.TCPServer(('', PORT), SPARequestHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("Server stopped by user")
            httpd.server_close()

if __name__ == '__main__':
    run_server()
