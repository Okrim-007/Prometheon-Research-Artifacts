def generate_page_html(submitted_text=None):
    """Generate HTML for the form and optional display of submitted text."""
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text Display Application</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            margin-bottom: 20px;
        }
        form {
            margin-bottom: 30px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #555;
        }
        textarea {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-size: 14px;
            font-family: inherit;
            box-sizing: border-box;
        }
        button {
            background-color: #007bff;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }
        button:hover {
            background-color: #0056b3;
        }
        .display-box {
            background-color: #f9f9f9;
            border: 1px solid #ddd;
            border-radius: 4px;
            padding: 15px;
            margin-top: 20px;
        }
        .display-box h2 {
            margin-top: 0;
            color: #333;
            font-size: 18px;
        }
        .display-text {
            white-space: pre-wrap;
            word-wrap: break-word;
            color: #333;
        }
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
'''
    
    if submitted_text is not None:
        html += '''        <div class="display-box">
            <h2>Submitted Text:</h2>
            <div class="display-text">''' + submitted_text + '''</div>
        </div>
'''
    
    html += '''    </div>
</body>
</html>'''
    
    return html
