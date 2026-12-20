import json
from datetime import datetime

def format_api_response(data, source_name):
    lines = []
    lines.append(f"\n=== {source_name} ===")
    lines.append(f"Fetched at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("-" * 40)
    
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                lines.append(f"{key}: {json.dumps(value, indent=2)}")
            else:
                lines.append(f"{key}: {value}")
    elif isinstance(data, list):
        for i, item in enumerate(data[:10]):
            if isinstance(item, dict):
                lines.append(f"[{i}] {json.dumps(item, indent=2)}")
            else:
                lines.append(f"[{i}] {item}")
        if len(data) > 10:
            lines.append(f"... and {len(data) - 10} more items")
    else:
        lines.append(str(data))
    
    lines.append("-" * 40)
    return "\n".join(lines)

def format_error(error_message):
    return f"\n[ERROR] {error_message}\n"

def format_api_source(source_id, name, url, created_at):
    return f"[{source_id}] {name}\n    URL: {url}\n    Created: {created_at}"
