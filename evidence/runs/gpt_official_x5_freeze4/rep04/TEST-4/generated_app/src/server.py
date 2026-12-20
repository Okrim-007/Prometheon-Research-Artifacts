from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from src.ui import render_input_form, render_display_page
from src.model import store_user_input, get_last_user_input

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html = render_input_form()
            self.wfile.write(html.encode('utf-8'))
        else:
            self.send_error(404, 'Not Found')

    def do_POST(self):
        if self.path == '/':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            params = parse_qs(post_data)
            user_text = params.get('user_text', [''])[0]
            store_user_input(user_text)

            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            last_input = get_last_user_input()
            html = render_display_page(last_input)
            self.wfile.write(html.encode('utf-8'))
        else:
            self.send_error(404, 'Not Found')

def run_server(host: str = 'localhost', port: int = 8000) -> None:
    server_address = (host, port)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print(f"Serving HTTP on {host} port {port} (http://{host}:{port}/) ...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    finally:
        httpd.server_close()

if __name__ == '__main__':
    run_server()
