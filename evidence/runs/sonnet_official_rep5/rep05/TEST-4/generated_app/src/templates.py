def generate_page_html(submitted_text=None):
    """Generate HTML for the form and display page.
    
    Args:
        submitted_text: Optional text to display below the form
    
    Returns:
        Complete HTML page as string
    """
    display_section = ""
    if submitted_text:
        display_section = f"""
        <div style="margin-top: 30px; padding: 20px; background-color: #f0f0f0; border-radius: 5px;">
            <h2>Submitted Text:</h2>
            <p style="white-space: pre-wrap; word-wrap: break-word;">{html_escape(submitted_text)}</p>
        </div>
        """
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text Display Application</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #ffffff;
        }}
        h1 {{
            color: #333;
        }}
        form {{
            margin-top: 20px;
        }}
        textarea {{
            width: 100%;
            min-height: 150px;
            padding: 10px;
            font-size: 14px;
            border: 1px solid #ccc;
            border-radius: 4px;
            box-sizing: border-box;
        }}
        button {{
            margin-top: 10px;
            padding: 10px 20px;
            font-size: 16px;
            background-color: #007bff;
            color: white;
            border: none;
            border-radius: 4px;
            cursor: pointer;
        }}
        button:hover {{
            background-color: #0056b3;
        }}
    </style>
</head>
<body>
    <h1>Text Display Application</h1>
    <form method="POST" action="/">
        <label for="text_input">Enter your text:</label><br>
        <textarea id="text_input" name="text_input" placeholder="Type something here..."></textarea><br>
        <button type="submit">Submit</button>
    </form>
    {display_section}
</body>
</html>
"""
    return html


def html_escape(text):
    """Escape HTML special characters.
    
    Args:
        text: String to escape
    
    Returns:
        Escaped string safe for HTML display
    """
    return (text
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#x27;"))
