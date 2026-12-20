"""HTML content generation functions."""

def generate_html_page(title: str, content: str) -> str:
    """Generate a valid HTML5 page with the given title and content.
    
    Args:
        title: Page title for <title> and <h1> tags
        content: HTML content to include in the body
    
    Returns:
        Complete HTML5 document as string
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
            margin: 0 auto;
            padding: 20px;
            line-height: 1.6;
        }}
        h1 {{
            color: #333;
        }}
    </style>
</head>
<body>
    <h1>{title}</h1>
    {content}
</body>
</html>"""

def generate_404_page() -> str:
    """Generate a 404 error page.
    
    Returns:
        Complete HTML5 404 error page as string
    """
    content = """<p>The requested page could not be found.</p>
    <p><a href="/">Return to home page</a></p>"""
    return generate_html_page("404 - Page Not Found", content)
