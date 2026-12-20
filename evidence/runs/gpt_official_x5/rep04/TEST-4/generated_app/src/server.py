from http.server import HTTPServer, SimpleHTTPRequestHandler
import os
import sys

class CustomHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Serve files relative to the 'src/static' directory
        self.directory = os.path.join(os.path.dirname(__file__), 'static')
        super().__init__(*args, directory=self.directory, **kwargs)


def run_server():
    port = 8000
    server_address = ('', port)
    httpd = HTTPServer(server_address, CustomHandler)
    print(f"Serving HTTP on port {port} (http://localhost:{port}/) ...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped by user")
        httpd.server_close()


if __name__ == '__main__':
    run_server()
