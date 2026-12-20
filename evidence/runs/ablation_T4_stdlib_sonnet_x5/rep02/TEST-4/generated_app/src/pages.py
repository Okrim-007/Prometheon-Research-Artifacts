"""HTML page generation module."""

from datetime import datetime


def build_html_document(title: str, body_content: str) -> str:
    """Build a complete HTML document with consistent structure."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            border-bottom: 2px solid #007bff;
            padding-bottom: 10px;
        }}
        .timestamp {{
            color: #666;
            font-size: 0.9em;
            margin-top: 20px;
        }}
        a {{
            color: #007bff;
            text-decoration: none;
        }}
        a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <div class="container">
        {body_content}
    </div>
</body>
</html>"""


def generate_home_page() -> str:
    """Generate the home page HTML."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = f"""<h1>Welcome to the Simple HTTP Server</h1>
    <p>This is a minimal HTTP server built with Python's standard library.</p>
    <p>Server is running and responding to requests.</p>
    <div class="timestamp">Generated at: {timestamp}</div>"""
    return build_html_document("Home - Simple HTTP Server", body)


def generate_404_page(path: str) -> str:
    """Generate a 404 error page."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = f"""<h1>404 - Page Not Found</h1>
    <p>The requested path <code>{path}</code> was not found on this server.</p>
    <p><a href="/">Return to home page</a></p>
    <div class="timestamp">Generated at: {timestamp}</div>"""
    return build_html_document("404 Not Found", body)
