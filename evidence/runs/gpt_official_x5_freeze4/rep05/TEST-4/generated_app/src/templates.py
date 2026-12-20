def render_form() -> str:
    return ("""
<!DOCTYPE html>
<html lang=\"en\">
<head><meta charset=\"UTF-8\"><title>Input Form</title></head>
<body>
  <h1>Submit Text</h1>
  <form method=\"POST\" action=\"/\">
    <textarea name=\"user_text\" rows=\"10\" cols=\"50\"></textarea><br>
    <input type=\"submit\" value=\"Submit\">
  </form>
</body>
</html>
""")


def render_display(text: str) -> str:
    escaped_text = (text.replace('&', '&amp;')
                        .replace('<', '&lt;')
                        .replace('>', '&gt;')
                        .replace('"', '&quot;')
                        .replace("'", '&#39;'))
    return (f"""
<!DOCTYPE html>
<html lang=\"en\">
<head><meta charset=\"UTF-8\"><title>Display Submitted Text</title></head>
<body>
  <h1>Submitted Text</h1>
  <pre>{escaped_text}</pre>
  <a href=\"/\">Back to form</a>
</body>
</html>
""")
