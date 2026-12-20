from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse
import json

class TextDisplayHandler(BaseHTTPRequestHandler):
    stored_text = ""
    
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            html = f'''<!DOCTYPE html>
<html>
<head>
    <title>Text Display</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
        }}
        #textInput {{
            width: 100%;
            height: 100px;
            padding: 10px;
            font-size: 16px;
            margin-bottom: 10px;
        }}
        #submitBtn {{
            padding: 10px 20px;
            font-size: 16px;
            background-color: #4CAF50;
            color: white;
            border: none;
            cursor: pointer;
        }}
        #submitBtn:hover {{
            background-color: #45a049;
        }}
        #displayArea {{
            margin-top: 30px;
            padding: 20px;
            border: 1px solid #ddd;
            min-height: 100px;
            background-color: #f9f9f9;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
    </style>
</head>
<body>
    <h1>Text Display Application</h1>
    <textarea id="textInput" placeholder="Enter your text here..."></textarea>
    <br>
    <button id="submitBtn" onclick="submitText()">Display Text</button>
    
    <h2>Displayed Text:</h2>
    <div id="displayArea">{TextDisplayHandler.stored_text}</div>
    
    <script>
        function submitText() {{
            const text = document.getElementById('textInput').value;
            fetch('/submit', {{
                method: 'POST',
                headers: {{
                    'Content-Type': 'application/json'
                }},
                body: JSON.stringify({{text: text}})
            }})
            .then(response => response.json())
            .then(data => {{
                document.getElementById('displayArea').textContent = data.text;
            }})
            .catch(error => console.error('Error:', error));
        }}
    </script>
</body>
</html>'''
            self.wfile.write(html.encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/submit':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode())
            TextDisplayHandler.stored_text = data.get('text', '')
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = json.dumps({'text': TextDisplayHandler.stored_text})
            self.wfile.write(response.encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        pass

if __name__ == '__main__':
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, TextDisplayHandler)
    print('Server running on http://localhost:8000')
    print('Press Ctrl+C to stop the server')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped')
        httpd.shutdown()
