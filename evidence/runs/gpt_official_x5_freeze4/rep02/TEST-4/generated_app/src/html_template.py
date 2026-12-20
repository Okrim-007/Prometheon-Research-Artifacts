def render_form() -> str:
    return ("""
    <html>
    <head><title>Submit Text</title></head>
    <body>
      <h1>Submit Text</h1>
      <form method=\"POST\" action=\"/\">
        <textarea name=\"text\" rows=\"4\" cols=\"50\"></textarea><br>
        <input type=\"submit\" value=\"Submit\">
      </form>
    </body>
    </html>
    """)

def render_display(texts: list[str]) -> str:
    escaped_texts = [escape_html(t) for t in texts]
    items = ''.join(f'<li>{line}</li>' for line in escaped_texts)
    return (f"""
    <html>
    <head><title>Submitted Texts</title></head>
    <body>
      <h1>Submitted Texts</h1>
      <ul>
        {items}
      </ul>
      <a href=\"/\">Submit more text</a>
    </body>
    </html>
    """)

def escape_html(text: str) -> str:
    return (text.replace('&', '&amp;')
                .replace('<', '&lt;')
                .replace('>', '&gt;')
                .replace('"', '&quot;')
                .replace("'", '&#39;'))
