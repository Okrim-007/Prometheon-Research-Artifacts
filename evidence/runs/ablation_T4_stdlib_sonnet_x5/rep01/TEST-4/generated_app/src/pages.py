def generate_html_page(title, body_content):
    """Generate a complete HTML page with given title and body content."""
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
        h1 {{
            color: #333;
        }}
        .content {{
            background-color: white;
            padding: 20px;
            border-radius: 5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }}
    </style>
</head>
<body>
    <div class="content">
        {body_content}
    </div>
</body>
</html>"""

def create_home_page():
    """Create the home page HTML."""
    body = """<h1>Welcome to Simple HTTP Server</h1>
    <p>This is a minimal HTTP server built with Python's standard library.</p>
    <p>Server is running successfully on localhost.</p>"""
    return generate_html_page("Home - Simple HTTP Server", body)

def create_error_page(status_code, message):
    """Create an error page HTML."""
    body = f"""<h1>Error {status_code}</h1>
    <p>{message}</p>"""
    return generate_html_page(f"Error {status_code}", body)
