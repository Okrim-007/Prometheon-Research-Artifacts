from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from storage import store_text, get_text
from templates import render_form, render_display

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        html = render_form()
        self.wfile.write(html.encode('utf-8'))

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        params = parse_qs(post_data)
        user_text = params.get('user_text', [''])[0]
        store_text(user_text)

        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        html = render_display(get_text())
        self.wfile.write(html.encode('utf-8'))


def run_server() -> None:
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, SimpleHandler)
    print('Starting server on http://localhost:8000')
    httpd.serve_forever()
