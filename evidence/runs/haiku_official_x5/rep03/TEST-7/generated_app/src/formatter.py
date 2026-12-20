import json
import textwrap

def format_api_response(response_body):
    try:
        data = json.loads(response_body)
        formatted = json.dumps(data, indent=2)
        return formatted
    except json.JSONDecodeError:
        return response_body

def format_error_message(error_msg):
    return f"ERROR: {error_msg}"

def render_display(response_body=None, error_message=None):
    if error_message:
        return format_error_message(error_message)
    if response_body:
        return format_api_response(response_body)
    return "No data available"
