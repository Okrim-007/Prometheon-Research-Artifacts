import http.server
import socketserver
import urllib.parse
import json
from pathlib import Path

PORT = 8000
STORAGE_FILE = Path('text_storage.json')

def load_texts():
    if STORAGE_FILE.exists():
        with open(STORAGE_FILE, 'r') as f:
            return json.load(f)
    return []

def save_texts(texts):
    with open(STORAGE_FILE, 'w') as f:
        json.dump(texts, f)

def get_html():
    texts = load_texts()
    text_items = ''.join(f'<li>{text}</li>' for text in texts)
    return f'''<!DOCTYPE html>
<html>
<head>
    <title>Text Display App</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 50px auto;
            padding: 20px;
        }}
        input {{
            width: 100%;
            padding: 10px;
            font-size: 16px;
            box-sizing: border-box;
        }}
        button {{
            padding: 10px 20px;
            font-size: 16px;
            cursor: pointer;
            margin-top: 10px;
        }}
        ul {{
            margin-top: 30px;
            list-style-type: none;
            padding: 0;
        }}
        li {{
            background: #f0f0f0;
            padding: 10px;
            margin: 5px 0;
            border-radius: 4px;
        }}
    </style>
</head>
<body>
    <h1>Text Display App</h1>
    <form method="POST">
        <input type="text" name="text" placeholder="Enter text here" required>
        <button type="submit">Add Text</button>
    </form>
    <h2>Submitted Texts:</h2>
    <ul>
        {text_items}
    </ul>
</body>
</html>'''

class TextHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(get_html().encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode()
        params = urllib.parse.parse_qs(body)
        
        if 'text' in params:
            text = params['text'][0]
            if text.strip():
                texts = load_texts()
                texts.append(text)
                save_texts(texts)
        
        self.send_response(303)
        self.send_header('Location', '/')
        self.end_headers()

    def log_message(self, format, *args):
        print(f'[{self.log_date_time_string()}] {format % args}')

if __name__ == '__main__':
    with socketserver.TCPServer(('', PORT), TextHandler) as httpd:
        print(f'Server running at http://localhost:{PORT}/')
        print('Press Ctrl+C to stop')
        httpd.serve_forever()
