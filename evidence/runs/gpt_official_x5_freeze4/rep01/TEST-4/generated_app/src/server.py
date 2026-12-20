import http.server
import socketserver
import os

PORT = 8000

class SPARequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(os.path.dirname(__file__), 'static'), **kwargs)


def run_server():
    with socketserver.TCPServer(('', PORT), SPARequestHandler) as httpd:
        print(f'Serving at http://localhost:{PORT}')
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nServer stopped by user')
            httpd.server_close()


if __name__ == '__main__':
    run_server()
