import json
from datetime import datetime

def validate_response(response_body):
    if not response_body or not isinstance(response_body, str):
        return False
    return True

def parse_json_response(response_body):
    try:
        data = json.loads(response_body)
        return data, None
    except json.JSONDecodeError as e:
        return None, f'JSON Parse Error: {str(e)}'
    except Exception as e:
        return None, f'Parse Error: {str(e)}'

def format_for_display(data):
    if isinstance(data, dict):
        lines = []
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                lines.append(f'{key}: {json.dumps(value, indent=2)}')
            else:
                lines.append(f'{key}: {value}')
        return '\n'.join(lines)
    elif isinstance(data, list):
        return json.dumps(data, indent=2)
    else:
        return str(data)
