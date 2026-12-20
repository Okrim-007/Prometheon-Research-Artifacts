from model import UserInput
from typing import List

_HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>User Input Form</title>
</head>
<body>
    <h1>Enter Text</h1>
    {form}
    <h2>Previous Inputs</h2>
    {display}
</body>
</html>
'''

_FORM_TEMPLATE = '''
<form method="POST" action="/">
    <input type="text" name="user_text" required />
    <button type="submit">Submit</button>
</form>
'''

_DISPLAY_TEMPLATE = '''
<ul>
{items}
</ul>
'''

_ITEM_TEMPLATE = '<li>{text}</li>'

def render_form() -> str:
    return _FORM_TEMPLATE

def render_display(inputs: List[UserInput]) -> str:
    items = ''.join(_ITEM_TEMPLATE.format(text=input.text) for input in inputs)
    return _DISPLAY_TEMPLATE.format(items=items)

def render_page(inputs: List[UserInput]) -> str:
    form_html = render_form()
    display_html = render_display(inputs)
    return _HTML_TEMPLATE.format(form=form_html, display=display_html)
