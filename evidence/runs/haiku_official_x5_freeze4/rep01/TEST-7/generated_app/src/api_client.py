import urllib.request
import urllib.error
import json
from datetime import datetime
from typing import Optional, Dict, Any

class APIClient:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout
    
    def fetch_data(self, url: str) -> tuple[Optional[Dict[str, Any]], Optional[str]]:
        try:
            req = urllib.request.Request(url)
            req.add_header('User-Agent', 'APIFetcher/1.0')
            with urllib.request.urlopen(req, timeout=self.timeout) as response:
                data = response.read().decode('utf-8')
                return self.validate_response(data)
        except urllib.error.URLError as e:
            return None, f"URL Error: {str(e)}"
        except urllib.error.HTTPError as e:
            return None, f"HTTP Error {e.code}: {e.reason}"
        except json.JSONDecodeError as e:
            return None, f"JSON Decode Error: {str(e)}"
        except Exception as e:
            return None, f"Unexpected error: {str(e)}"
    
    def validate_response(self, data: str) -> tuple[Optional[Dict[str, Any]], Optional[str]]:
        try:
            parsed = json.loads(data)
            if isinstance(parsed, dict):
                return parsed, None
            else:
                return None, "Response is not a JSON object"
        except json.JSONDecodeError as e:
            return None, f"Invalid JSON: {str(e)}"

def fetch_data(url: str, timeout: int = 10) -> tuple[Optional[Dict[str, Any]], Optional[str]]:
    client = APIClient(timeout)
    return client.fetch_data(url)

def validate_response(data: str) -> tuple[Optional[Dict[str, Any]], Optional[str]]:
    client = APIClient()
    return client.validate_response(data)
