def render_form():
    return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Submit Text</title>
</head>
<body>
    <h1>Submit Text</h1>
    <form method="post" action="/submit">
        <textarea name="text" rows="10" cols="50" required></textarea><br>
        <button type="submit">Submit</button>
    </form>
</body>
</html>'''


def render_display(text: str):
    escaped_text = (text.replace('&', '&amp;')
                        .replace('<', '&lt;')
                        .replace('>', '&gt;')
                        .replace('"', '&quot;')
                        .replace("'", '&#39;'))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Display Text</title>
</head>
<body>
    <h1>Submitted Text</h1>
    <pre>{escaped_text}</pre>
    <a href="/">Back to form</a>
</body>
</html>'''
