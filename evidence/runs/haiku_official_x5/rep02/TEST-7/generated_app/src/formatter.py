import json
from datetime import datetime

def format_api_response(response_data, source_name):
    if not response_data:
        return f"No data available for {source_name}"
    
    try:
        data = json.loads(response_data) if isinstance(response_data, str) else response_data
        formatted = f"\n=== {source_name} ==="
        formatted += f"\nFetched: {datetime.now().isoformat()}\n"
        formatted += json.dumps(data, indent=2)
        return formatted
    except Exception as e:
        return f"Error formatting response: {str(e)}"

def format_error(error_message, source_name):
    return f"\n=== {source_name} (ERROR) ==="\
           f"\nError: {error_message}\n"

def format_api_source(source):
    return f"[{source['id']}] {source['name']} - {source['url']}"
