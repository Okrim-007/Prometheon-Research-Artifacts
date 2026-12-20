import json
from datetime import datetime

def format_api_response(response_data):
    try:
        parsed = json.loads(response_data)
        if isinstance(parsed, dict):
            lines = ["API Response (JSON Object):"]
            for key, value in parsed.items():
                if isinstance(value, (dict, list)):
                    lines.append(f"  {key}: {json.dumps(value, indent=2)}")
                else:
                    lines.append(f"  {key}: {value}")
            return "\n".join(lines)
        elif isinstance(parsed, list):
            lines = [f"API Response (Array with {len(parsed)} items):"]
            for i, item in enumerate(parsed[:10]):
                if isinstance(item, dict):
                    lines.append(f"  [{i}]: {json.dumps(item)}")
                else:
                    lines.append(f"  [{i}]: {item}")
            if len(parsed) > 10:
                lines.append(f"  ... and {len(parsed) - 10} more items")
            return "\n".join(lines)
        else:
            return f"API Response: {parsed}"
    except Exception as e:
        return f"Error formatting response: {str(e)}"

def format_error(error_message):
    return f"Error: {error_message}"

def format_api_source(source_id, name, url, created_at):
    return f"[{source_id}] {name}\n    URL: {url}\n    Created: {created_at}"
