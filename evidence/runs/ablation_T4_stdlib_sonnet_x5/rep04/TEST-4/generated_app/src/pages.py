"""HTML page generation utilities."""

def generate_html_page(title: str, body_content: str) -> str:
    """Generate a complete HTML page with proper structure.
    
    Args:
        title: Page title for <title> and <h1>
        body_content: HTML content to insert in body
    
    Returns:
        Complete HTML document as string
    """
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
    <h1>{title}</h1>
    <div class="content">
        {body_content}
    </div>
</body>
</html>"""

def create_home_page() -> str:
    """Create the home page HTML.
    
    Returns:
        Complete HTML document for home page
    """
    body = """<p>Welcome to the simple HTTP server!</p>
    <p>This server is running on localhost using Python's standard library.</p>
    <ul>
        <li><a href="/">Home</a></li>
        <li><a href="/about">About</a></li>
        <li><a href="/contact">Contact</a></li>
    </ul>"""
    return generate_html_page("Home", body)

def create_error_page(status_code: int, message: str) -> str:
    """Create an error page HTML.
    
    Args:
        status_code: HTTP status code
        message: Error message to display
    
    Returns:
        Complete HTML document for error page
    """
    body = f"""<p><strong>Error {status_code}</strong></p>
    <p>{message}</p>
    <p><a href="/">Return to Home</a></p>"""
    return generate_html_page(f"Error {status_code}", body)
