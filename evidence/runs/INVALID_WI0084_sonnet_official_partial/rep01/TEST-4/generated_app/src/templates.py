def generate_page_html(submitted_text=None):
    """Generate HTML for the form and display page."""
    display_section = ""
    if submitted_text:
        display_section = f"""
        <div style="margin-top: 30px; padding: 20px; background-color: #f0f0f0; border-radius: 5px;">
            <h2>Submitted Text:</h2>
            <p style="white-space: pre-wrap; word-wrap: break-word;">{html_escape(submitted_text)}</p>
        </div>
        """
    
    html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Text Display Application</title>
    <meta charset="UTF-8">
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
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
            background-color: #007bff;
            color: white;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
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
    """Escape HTML special characters."""
    return (text
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#x27;"))
