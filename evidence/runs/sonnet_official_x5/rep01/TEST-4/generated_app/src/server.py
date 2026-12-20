#!/usr/bin/env python3
import http.server
import urllib.parse
from datetime import datetime
from templates import generate_page_html

class TextDisplayHandler(http.server.BaseHTTPRequestHandler):
    displayed_text = ""
    
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        html = generate_page_html(self.displayed_text)
        self.wfile.write(html.encode('utf-8'))
    
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode('utf-8')
        params = urllib.parse.parse_qs(post_data)
        
        if 'text_input' in params:
            TextDisplayHandler.displayed_text = params['text_input'][0]
        
        self.send_response(303)
        self.send_header('Location', '/')
        self.end_headers()
    
    def log_message(self, format, *args):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{timestamp}] {format % args}")

def main():
    port = 8000
    server_address = ('localhost', port)
    httpd = http.server.HTTPServer(server_address, TextDisplayHandler)
    print(f"Server running on http://localhost:{port}")
    print("Press Ctrl+C to stop the server")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
        httpd.shutdown()

if __name__ == '__main__':
    main()
