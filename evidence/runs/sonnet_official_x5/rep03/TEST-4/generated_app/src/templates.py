from typing import List, Tuple
import html

def render_index_page(entries: List[Tuple[int, str, str]]) -> str:
    """Render the main index page with the text input form and list of entries."""
    entries_html = ""
    for entry_id, content, created_at in entries:
        escaped_content = html.escape(content)
        entries_html += f"""
        <div class="entry">
            <div class="entry-meta">ID: {entry_id} | Created: {created_at}</div>
            <div class="entry-content">{escaped_content}</div>
        </div>
        """
    
    if not entries_html:
        entries_html = '<p class="no-entries">No entries yet. Submit some text above!</p>'
    
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text Input Application</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f5f5f5;
            padding: 20px;
            line-height: 1.6;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            margin-bottom: 30px;
            text-align: center;
        }}
        .form-section {{
            margin-bottom: 40px;
            padding: 20px;
            background-color: #f9f9f9;
            border-radius: 6px;
        }}
        label {{
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #555;
        }}
        textarea {{
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-family: inherit;
            font-size: 14px;
            resize: vertical;
            min-height: 100px;
        }}
        textarea:focus {{
            outline: none;
            border-color: #4CAF50;
        }}
        button {{
            background-color: #4CAF50;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }}
        button:hover {{
            background-color: #45a049;
        }}
        .entries-section {{
            margin-top: 20px;
        }}
        .entries-section h2 {{
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #4CAF50;
        }}
        .entry {{
            background-color: #fff;
            border: 1px solid #e0e0e0;
            border-radius: 4px;
            padding: 15px;
            margin-bottom: 15px;
        }}
        .entry-meta {{
            font-size: 12px;
            color: #888;
            margin-bottom: 8px;
        }}
        .entry-content {{
            color: #333;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
        .no-entries {{
            text-align: center;
            color: #999;
            padding: 40px;
            font-style: italic;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Text Input Application</h1>
        
        <div class="form-section">
            <form method="POST" action="/submit">
                <label for="text_input">Enter your text:</label>
                <textarea id="text_input" name="text_input" required></textarea>
                <button type="submit">Submit</button>
            </form>
        </div>
        
        <div class="entries-section">
            <h2>Submitted Entries</h2>
            {entries_html}
        </div>
    </div>
</body>
</html>
    """
    return html_content
