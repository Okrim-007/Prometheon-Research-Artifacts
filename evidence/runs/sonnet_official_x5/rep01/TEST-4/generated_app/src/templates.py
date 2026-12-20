def generate_page_html(displayed_text=""):
    escaped_text = displayed_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    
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
            margin-top: 0;
        }}
        form {{
            margin-bottom: 30px;
        }}
        label {{
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #555;
        }}
        textarea {{
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-size: 14px;
            font-family: inherit;
            box-sizing: border-box;
            resize: vertical;
        }}
        button {{
            background-color: #007bff;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            font-size: 16px;
            cursor: pointer;
            margin-top: 10px;
        }}
        button:hover {{
            background-color: #0056b3;
        }}
        .display-area {{
            background-color: #f9f9f9;
            padding: 20px;
            border-radius: 4px;
            border: 1px solid #e0e0e0;
            min-height: 100px;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
        .display-label {{
            font-weight: bold;
            color: #555;
            margin-bottom: 10px;
        }}
        .empty-message {{
            color: #999;
            font-style: italic;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Text Display Application</h1>
        
        <form method="POST" action="/">
            <label for="text_input">Enter your text:</label>
            <textarea id="text_input" name="text_input" rows="6" placeholder="Type something here..."></textarea>
            <button type="submit">Submit</button>
        </form>
        
        <div class="display-label">Displayed Text:</div>
        <div class="display-area">
            {escaped_text if escaped_text else '<span class="empty-message">No text submitted yet</span>'}
        </div>
    </div>
</body>
</html>"""
    return html
