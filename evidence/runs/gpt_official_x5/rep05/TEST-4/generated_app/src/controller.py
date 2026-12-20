from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs
from model import UserInput, InputStorage
from view import render_page

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        inputs = InputStorage.get_all_inputs()
        content = render_page(inputs).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self) -> None:
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        params = parse_qs(post_data)
        user_texts = params.get('user_text', [])
        if user_texts:
            user_input = UserInput(user_texts[0])
            InputStorage.add_input(user_input)

        # Redirect to GET after POST
        self.send_response(303)
        self.send_header('Location', '/')
        self.end_headers()
