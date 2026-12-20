def generate_html_response():
    html_content = """<!DOCTYPE html>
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
    <h1>Prometheon HTTP Server</h1>
    <p>Server is running successfully on localhost:8000</p>
    <p>This is a minimal HTTP server built with Python 3.11 standard library.</p>
</body>
</html>"""
    return html_content.encode('utf-8')
