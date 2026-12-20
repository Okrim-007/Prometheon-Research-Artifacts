import urllib.request
import urllib.error
import json
from datetime import datetime

class APIClient:
    def __init__(self, timeout=10):
        self.timeout = timeout
    
    def fetch_data(self, url):
        try:
            req = urllib.request.Request(url)
            req.add_header('User-Agent', 'Mozilla/5.0')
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
    
    def validate_response(self, data):
        try:
            parsed = json.loads(data)
            if isinstance(parsed, (dict, list)):
                return json.dumps(parsed), None
            else:
                return None, "Response is not valid JSON object or array"
        except json.JSONDecodeError as e:
            return None, f"Invalid JSON: {str(e)}"
