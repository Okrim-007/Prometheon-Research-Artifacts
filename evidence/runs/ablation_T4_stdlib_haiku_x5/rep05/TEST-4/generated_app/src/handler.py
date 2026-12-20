from http.server import SimpleHTTPRequestHandler
from src.response import create_html_response

class RequestHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        response = create_html_response(200, """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Prometheon HTTP Server</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        h1 { color: #333; }
        p { color: #666; line-height: 1.6; }
    </style>
</head>
<body>
    <h1>Welcome to Prometheon HTTP Server</h1>
    <p>Server is running and ready to handle requests.</p>
    <p>Path: {}</p>
</body>
</html>""".format(self.path))
        
        self.send_response(response.status_code)
        self.send_header("Content-type", response.content_type)
        self.send_header("Content-Length", len(response.body))
        self.end_headers()
        self.wfile.write(response.body.encode("utf-8"))
    
    def log_message(self, format, *args):
        print("[HTTP] %s" % (format % args))
