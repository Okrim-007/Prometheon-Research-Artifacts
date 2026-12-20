import json
from datetime import datetime
from typing import Optional, Dict, Any

def format_api_response(data: Dict[str, Any]) -> str:
    try:
        formatted = json.dumps(data, indent=2)
        return formatted
    except Exception as e:
        return f"Error formatting response: {str(e)}"

def format_error(error_message: str) -> str:
    return f"[ERROR] {error_message}"

def format_api_source(source: Dict[str, Any]) -> str:
    lines = []
    lines.append(f"ID: {source['id']}")
    lines.append(f"Name: {source['name']}")
    lines.append(f"URL: {source['url']}")
    lines.append(f"Created: {source['created_at']}")
    lines.append(f"Updated: {source['updated_at']}")
    return "\n".join(lines)

def format_fetched_data(data: Dict[str, Any]) -> str:
    lines = []
    lines.append(f"Fetched at: {data['fetched_at']}")
    if data['response_data']:
        lines.append("Response:")
        try:
            parsed = json.loads(data['response_data'])
            lines.append(json.dumps(parsed, indent=2))
        except:
            lines.append(data['response_data'])
    if data['error_message']:
        lines.append(format_error(data['error_message']))
    return "\n".join(lines)
