import http.server
import socketserver
import threading
import json
import urllib.parse

PORT = 8000

# In-memory state to hold the latest text input
latest_text = ""

class SPARequestHandler(http.server.SimpleHTTPRequestHandler):
    # Serve files from src/static
    def translate_path(self, path):
        # Serve from src/static directory
        if path == '/':
            path = '/index.html'
        return 'src/static' + path

    def do_GET(self):
        if self.path == '/text':
            # Return the latest text as JSON
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            response = {'text': latest_text}
            self.wfile.write(json.dumps(response).encode('utf-8'))
        else:
            # Serve static files
            super().do_GET()

    def do_POST(self):
        if self.path == '/text':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            try:
                data = json.loads(body)
                text = data.get('text', '')
                global latest_text
                latest_text = text
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'ok'}).encode('utf-8'))
            except Exception:
                self.send_response(400)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()

def run_server():
    with socketserver.TCPServer(('', PORT), SPARequestHandler) as httpd:
        print(f'Serving at http://localhost:{PORT}')
        httpd.serve_forever()

if __name__ == '__main__':
    run_server()
