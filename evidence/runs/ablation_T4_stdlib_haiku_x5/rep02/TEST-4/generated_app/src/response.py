class HTMLResponse:
    def __init__(self, status_code, content_type, body):
        self.status_code = status_code
        self.content_type = content_type
        self.body = body

def get_html_body():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Prometheon HTTP Server</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        h1 { color: #333; }
        p { color: #666; line-height: 1.6; }
        .info { background-color: #e8f4f8; padding: 15px; border-radius: 5px; }
    </style>
</head>
<body>
    <h1>Prometheon HTTP Server</h1>
    <div class="info">
        <p>Server is running successfully on localhost:8000</p>
        <p>This is a minimal HTTP server built with Python 3.11 standard library.</p>
    </div>
</body>
</html>"""
