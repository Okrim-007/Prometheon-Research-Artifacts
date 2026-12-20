"""HTML template generation for the text display application."""


def generate_page_html(submitted_text=None):
    """Generate the complete HTML page.
    
    Args:
        submitted_text: Optional text that was submitted via the form
        
    Returns:
        Complete HTML page as a string
    """
    display_section = ''
    if submitted_text:
        # Escape HTML special characters
        escaped_text = (
            submitted_text
            .replace('&', '&amp;')
            .replace('<', '&lt;')
            .replace('>', '&gt;')
            .replace('"', '&quot;')
            .replace("'", '&#x27;')
        )
        display_section = f'''
        <div class="display-area">
            <h2>Submitted Text:</h2>
            <div class="text-content">{escaped_text}</div>
        </div>
        '''
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text Display Application</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }}
        
        .container {{
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
            padding: 40px;
            max-width: 600px;
            width: 100%;
        }}
        
        h1 {{
            color: #333;
            margin-bottom: 30px;
            text-align: center;
            font-size: 28px;
        }}
        
        .form-group {{
            margin-bottom: 20px;
        }}
        
        label {{
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: 600;
        }}
        
        textarea {{
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            font-family: inherit;
            resize: vertical;
            min-height: 120px;
            transition: border-color 0.3s;
        }}
        
        textarea:focus {{
            outline: none;
            border-color: #667eea;
        }}
        
        button {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 5px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: transform 0.2s, box-shadow 0.2s;
        }}
        
        button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }}
        
        button:active {{
            transform: translateY(0);
        }}
        
        .display-area {{
            margin-top: 30px;
            padding-top: 30px;
            border-top: 2px solid #eee;
        }}
        
        .display-area h2 {{
            color: #333;
            margin-bottom: 15px;
            font-size: 20px;
        }}
        
        .text-content {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 5px;
            border-left: 4px solid #667eea;
            color: #333;
            line-height: 1.6;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Text Display Application</h1>
        <form method="POST" action="/">
            <div class="form-group">
                <label for="user_text">Enter your text:</label>
                <textarea id="user_text" name="user_text" placeholder="Type something here..." required></textarea>
            </div>
            <button type="submit">Submit</button>
        </form>
        {display_section}
    </div>
</body>
</html>
'''
    return html
