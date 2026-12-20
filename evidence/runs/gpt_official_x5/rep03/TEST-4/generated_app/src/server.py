import http.server
import socketserver
import urllib.parse
import json
import threading

PORT = 8000

# In-memory runtime state for the current text input
runtime_state = {
    "text": ""
}

class SPARequestHandler(http.server.SimpleHTTPRequestHandler):
    # Serve files from ./static for /static/*
    def translate_path(self, path):
        if path.startswith('/static/'):
            # Serve from ./static directory
            local_path = path[len('/static/'):]
            return f'src/static/{local_path}'
        elif path == '/' or path == '/index.html':
            return 'src/static/index.html'
        else:
            # For other paths, serve normally (404 if not found)
            return super().translate_path(path)

    def do_GET(self):
        if self.path == '/api/text':
            # Return current text as JSON
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {"text": runtime_state["text"]}
            self.wfile.write(json.dumps(response).encode('utf-8'))
        else:
            # Serve static files or index.html
            super().do_GET()

    def do_POST(self):
        if self.path == '/api/text':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body)
                text = data.get('text', '')
                if not isinstance(text, str):
                    raise ValueError
            except Exception:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"error": "Invalid JSON or missing 'text' string"}).encode('utf-8'))
                return

            # Update runtime state
            runtime_state["text"] = text

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()


def run_server():
    with socketserver.TCPServer(("", PORT), SPARequestHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("Server stopped by user")
            httpd.server_close()
