from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from storage import store_text, get_text
from html_template import render_form, render_display

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        content = render_form()
        self.wfile.write(content.encode('utf-8'))

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        params = parse_qs(post_data)
        text = params.get('text', [''])[0]
        if text:
            store_text(text)
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        content = render_display(get_text())
        self.wfile.write(content.encode('utf-8'))

def run_server(host: str = 'localhost', port: int = 8000) -> None:
    server_address = (host, port)
    httpd = HTTPServer(server_address, SimpleHandler)
    print(f'Serving HTTP on {host} port {port} ...')
    httpd.serve_forever()

if __name__ == '__main__':
    run_server()
