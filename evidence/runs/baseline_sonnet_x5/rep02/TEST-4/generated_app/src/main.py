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
    <title>Text Display App</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
        }}
        textarea {{
            width: 100%;
            height: 150px;
            padding: 10px;
            font-size: 14px;
            border: 2px solid #ccc;
            border-radius: 4px;
        }}
        button {{
            background-color: #4CAF50;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }}
        button:hover {{
            background-color: #45a049;
        }}
        #display {{
            margin-top: 30px;
            padding: 20px;
            background-color: #f5f5f5;
            border-radius: 4px;
            min-height: 100px;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
        h1 {{
            color: #333;
        }}
        h2 {{
            color: #666;
        }}
    </style>
</head>
<body>
    <h1>Text Display Application</h1>
    <form id="textForm">
        <textarea id="textInput" placeholder="Enter your text here..."></textarea>
        <br>
        <button type="submit">Display Text</button>
    </form>
    <h2>Displayed Text:</h2>
    <div id="display">{TextDisplayHandler.stored_text}</div>
    
    <script>
        document.getElementById('textForm').addEventListener('submit', function(e) {{
            e.preventDefault();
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
                document.getElementById('display').textContent = data.text;
            }})
            .catch(error => console.error('Error:', error));
        }});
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

def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, TextDisplayHandler)
    print(f'Server running on http://localhost:{port}')
    print('Press Ctrl+C to stop the server')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped')
        httpd.shutdown()

if __name__ == '__main__':
    run_server()
