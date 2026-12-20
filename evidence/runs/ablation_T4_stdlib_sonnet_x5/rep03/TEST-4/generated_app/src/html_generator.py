"""HTML5 content generation module."""

from typing import NamedTuple


class HTMLPage(NamedTuple):
    """Represents an HTML page with title and body content."""
    title: str
    body: str


def generate_home_page() -> str:
    """Generate the home page HTML content."""
    page = HTMLPage(
        title="Home - Simple HTTP Server",
        body="""
        <h1>Welcome to the Simple HTTP Server</h1>
        <p>This is a minimal HTTP server built with Python's standard library.</p>
        <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/about">About</a></li>
            <li><a href="/contact">Contact</a></li>
        </ul>
        """
    )
    return _render_html(page)


def generate_about_page() -> str:
    """Generate the about page HTML content."""
    page = HTMLPage(
        title="About - Simple HTTP Server",
        body="""
        <h1>About This Server</h1>
        <p>This server demonstrates:</p>
        <ul>
            <li>Python 3.11 standard library usage</li>
            <li>HTTP request handling</li>
            <li>Dynamic HTML generation</li>
            <li>Localhost-only binding for security</li>
        </ul>
        <p><a href="/">Back to Home</a></p>
        """
    )
    return _render_html(page)


def generate_contact_page() -> str:
    """Generate the contact page HTML content."""
    page = HTMLPage(
        title="Contact - Simple HTTP Server",
        body="""
        <h1>Contact Information</h1>
        <p>This is a demonstration server with no actual contact functionality.</p>
        <p><a href="/">Back to Home</a></p>
        """
    )
    return _render_html(page)


def generate_404_page() -> str:
    """Generate the 404 error page HTML content."""
    page = HTMLPage(
        title="404 Not Found",
        body="""
        <h1>404 - Page Not Found</h1>
        <p>The requested page does not exist.</p>
        <p><a href="/">Return to Home</a></p>
        """
    )
    return _render_html(page)


def _render_html(page: HTMLPage) -> str:
    """Render an HTMLPage into a complete HTML5 document."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page.title}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            line-height: 1.6;
        }}
        h1 {{
            color: #333;
        }}
        a {{
            color: #0066cc;
            text-decoration: none;
        }}
        a:hover {{
            text-decoration: underline;
        }}
        ul {{
            margin: 20px 0;
        }}
        li {{
            margin: 10px 0;
        }}
    </style>
</head>
<body>
{page.body}
</body>
</html>"""
