class HTMLResponse:
    def __init__(self, status_code=200, content_type="text/html; charset=utf-8"):
        self.status_code = status_code
        self.content_type = content_type
    
    def get_status_line(self):
        status_messages = {
            200: "OK",
            404: "Not Found",
            500: "Internal Server Error"
        }
        return f"HTTP/1.1 {self.status_code} {status_messages.get(self.status_code, 'Unknown')}"

def get_html_body():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Prometheon HTTP Server</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        .container {
            text-align: center;
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
        }
        h1 {
            color: #333;
            margin: 0 0 10px 0;
        }
        p {
            color: #666;
            margin: 10px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Prometheon HTTP Server</h1>
        <p>Server is running successfully</p>
        <p>Listening on 127.0.0.1:8000</p>
    </div>
</body>
</html>"""
