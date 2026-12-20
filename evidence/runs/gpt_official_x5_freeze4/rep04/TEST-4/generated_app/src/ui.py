from typing import Optional
from src.model import UserInput

def render_input_form() -> str:
    return ("""
<!DOCTYPE html>
<html lang=\"en\">
<head><meta charset=\"UTF-8\"><title>User Input</title></head>
<body>
  <h1>Enter Text</h1>
  <form method=\"post\">
    <textarea name=\"user_text\" rows=\"4\" cols=\"50\"></textarea><br>
    <input type=\"submit\" value=\"Submit\">
  </form>
</body>
</html>
""")

def render_display_page(user_input: Optional[UserInput]) -> str:
    text_display = user_input.text if user_input else "<i>No input submitted yet.</i>"
    return f"""
<!DOCTYPE html>
<html lang=\"en\">
<head><meta charset=\"UTF-8\"><title>Display Input</title></head>
<body>
  <h1>Submitted Text</h1>
  <div style=\"white-space: pre-wrap; border: 1px solid #ccc; padding: 10px;\">{text_display}</div>
  <a href=\"/\">Back to input form</a>
</body>
</html>
"""
