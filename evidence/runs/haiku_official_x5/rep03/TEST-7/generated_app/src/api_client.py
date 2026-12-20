import urllib.request
import urllib.error
import json
from datetime import datetime

class APIClient:
    def __init__(self, timeout=10):
        self.timeout = timeout

    def fetch_data(self, url, method='GET', headers=None):
        try:
            headers = headers or {}
            req = urllib.request.Request(url, method=method, headers=headers)
            with urllib.request.urlopen(req, timeout=self.timeout) as response:
                body = response.read().decode('utf-8')
                return validate_response(body)
        except urllib.error.URLError as e:
            return None, f"URL Error: {str(e)}"
        except urllib.error.HTTPError as e:
            return None, f"HTTP Error {e.code}: {e.reason}"
        except json.JSONDecodeError as e:
            return None, f"JSON Decode Error: {str(e)}"
        except Exception as e:
            return None, f"Unexpected error: {str(e)}"

def validate_response(body):
    try:
        data = json.loads(body)
        return body, None
    except json.JSONDecodeError as e:
        return None, f"Invalid JSON response: {str(e)}"

def fetch_data(url, method='GET', headers=None):
    client = APIClient()
    return client.fetch_data(url, method, headers)
