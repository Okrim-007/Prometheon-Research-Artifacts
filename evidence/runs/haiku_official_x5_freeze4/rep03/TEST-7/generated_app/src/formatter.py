import json
from datetime import datetime

def format_api_response(data):
    if isinstance(data, dict):
        return json.dumps(data, indent=2)
    elif isinstance(data, list):
        return json.dumps(data, indent=2)
    else:
        return str(data)

def format_error(error_message):
    return f"[ERROR] {error_message}"

def format_api_source(source_id, name, url, created_at):
    return f"ID: {source_id} | Name: {name} | URL: {url} | Created: {created_at}"
