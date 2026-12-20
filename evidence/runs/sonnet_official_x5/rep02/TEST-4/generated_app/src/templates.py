from typing import List, Tuple

def render_form_page() -> str:
    html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Text Entry Form</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
        }
        textarea {
            width: 100%;
            height: 200px;
            padding: 10px;
            font-size: 14px;
            border: 1px solid #ccc;
            border-radius: 4px;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }
        button:hover {
            background-color: #45a049;
        }
        a {
            display: inline-block;
            margin-top: 20px;
            color: #2196F3;
            text-decoration: none;
        }
        a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <h1>Submit Text Entry</h1>
    <form method="POST" action="/submit">
        <textarea name="content" placeholder="Enter your text here..." required></textarea>
        <br>
        <button type="submit">Submit</button>
    </form>
    <a href="/display">View All Entries</a>
</body>
</html>"""
    return html

def render_display_page(entries: List[Tuple[int, str, str]]) -> str:
    entries_html = ""
    for entry_id, content, timestamp in entries:
        entries_html += f"""<div class="entry">
            <div class="timestamp">{timestamp}</div>
            <div class="content">{content}</div>
        </div>"""
    
    if not entries_html:
        entries_html = "<p>No entries yet.</p>"
    
    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Text Entries</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
        }}
        .entry {{
            border: 1px solid #ddd;
            padding: 15px;
            margin-bottom: 15px;
            border-radius: 4px;
            background-color: #f9f9f9;
        }}
        .timestamp {{
            color: #666;
            font-size: 12px;
            margin-bottom: 8px;
        }}
        .content {{
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
        a {{
            display: inline-block;
            margin-bottom: 20px;
            color: #2196F3;
            text-decoration: none;
        }}
        a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <h1>All Text Entries</h1>
    <a href="/">Submit New Entry</a>
    {entries_html}
</body>
</html>"""
    return html
