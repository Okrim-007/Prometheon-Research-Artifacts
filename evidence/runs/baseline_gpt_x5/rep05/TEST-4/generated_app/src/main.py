from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

class SimpleTextDisplayHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        html = ("<html><head><title>Text Display</title></head><body>"
                "<h1>Enter text to display</h1>"
                "<form method='POST'>"
                "<input type='text' name='usertext' size='50' autofocus>"
                "<input type='submit' value='Display'>"
                "</form>"
                "</body></html>")
        self.wfile.write(html.encode('utf-8'))

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        params = urllib.parse.parse_qs(post_data.decode('utf-8'))
        usertext = params.get('usertext', [''])[0]

        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

        safe_text = (usertext.replace('&', '&amp;')
                             .replace('<', '&lt;')
                             .replace('>', '&gt;')
                             .replace('"', '&quot;')
                             .replace("'", '&#39;'))

        html = ("<html><head><title>Text Display</title></head><body>"
                f"<h1>You entered:</h1><p>{safe_text}</p>"
                "<hr>"
                "<a href='/'>Enter another text</a>"
                "</body></html>")
        self.wfile.write(html.encode('utf-8'))


def run(server_class=HTTPServer, handler_class=SimpleTextDisplayHandler):
    server_address = ('', 8000)
    httpd = server_class(server_address, handler_class)
    print('Starting server at http://localhost:8000')
    httpd.serve_forever()


if __name__ == '__main__':
    run()
