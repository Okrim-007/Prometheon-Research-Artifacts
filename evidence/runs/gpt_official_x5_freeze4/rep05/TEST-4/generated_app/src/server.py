from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from src.storage import store_text, get_text
from src.templates import render_form, render_display

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        user_input = get_text()
        if user_input is None:
            content = render_form()
        else:
            content = render_display(user_input.text)
        self.wfile.write(content.encode('utf-8'))

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        params = parse_qs(post_data)
        user_text_list = params.get('user_text', [])
        if user_text_list:
            store_text(user_text_list[0])
        self.send_response(303)
        self.send_header('Location', '/')
        self.end_headers()


def run_server(host: str = 'localhost', port: int = 8000) -> None:
    server_address = (host, port)
    httpd = HTTPServer(server_address, RequestHandler)
    print(f"Serving HTTP on {host} port {port} (http://{host}:{port}/) ...")
    httpd.serve_forever()


if __name__ == '__main__':
    run_server()
