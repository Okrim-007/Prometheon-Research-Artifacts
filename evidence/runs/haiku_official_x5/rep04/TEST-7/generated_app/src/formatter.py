import json
from datetime import datetime

def validate_response(response_json):
    try:
        json.loads(response_json)
        return True
    except json.JSONDecodeError:
        return False

def format_response(response_json, api_name):
    try:
        data = json.loads(response_json)
        formatted = f'\n=== {api_name} ===\n'
        formatted += json.dumps(data, indent=2)
        formatted += f'\n(Formatted at {datetime.now().isoformat()})\n'
        return formatted
    except json.JSONDecodeError:
        return f'\n=== {api_name} ===\nError: Invalid JSON response\n'
