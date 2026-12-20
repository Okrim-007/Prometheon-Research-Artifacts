from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

class SPARequestHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(os.path.dirname(__file__), 'static'), **kwargs)

    def do_GET(self):
        # Serve index.html for root or any path that does not map to a file
        if self.path == '/' or not os.path.exists(os.path.join(self.directory, self.path.lstrip('/'))):
            self.path = '/index.html'
        return super().do_GET()


def run_server(host='127.0.0.1', port=8000):
    server_address = (host, port)
    httpd = HTTPServer(server_address, SPARequestHandler)
    print(f"Serving HTTP on {host} port {port} (http://{host}:{port}/) ...")
    httpd.serve_forever()


if __name__ == '__main__':
    run_server()
