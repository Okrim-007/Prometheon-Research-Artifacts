from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from src.ui import render_form, render_display

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(render_form().encode('utf-8'))
        else:
            self.send_error(404, 'Not Found')

    def do_POST(self):
        if self.path == '/submit':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            params = parse_qs(post_data)
            text = params.get('text', [''])[0]

            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(render_display(text).encode('utf-8'))
        else:
            self.send_error(404, 'Not Found')


def run_server(host: str = 'localhost', port: int = 8000) -> None:
    server_address = (host, port)
    httpd = HTTPServer(server_address, RequestHandler)
    print(f'Serving HTTP on {host} port {port} (http://{host}:{port}/) ...')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped by user')
    finally:
        httpd.server_close()


if __name__ == '__main__':
    run_server()
