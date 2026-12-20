import urllib.request
import urllib.error
import json
import time

class APIClient:
    def __init__(self, timeout=10):
        self.timeout = timeout
    
    def fetch_data(self, url):
        try:
            req = urllib.request.Request(url)
            req.add_header('User-Agent', 'APIFetcher/1.0')
            with urllib.request.urlopen(req, timeout=self.timeout) as response:
                status_code = response.status
                body = response.read().decode('utf-8')
                return {'status_code': status_code, 'body': body, 'error': None}
        except urllib.error.HTTPError as e:
            return {'status_code': e.code, 'body': None, 'error': str(e)}
        except urllib.error.URLError as e:
            return {'status_code': None, 'body': None, 'error': str(e)}
        except Exception as e:
            return {'status_code': None, 'body': None, 'error': str(e)}
    
    def validate_response(self, response_dict):
        if response_dict['error']:
            return False, response_dict['error']
        if response_dict['status_code'] != 200:
            return False, f"HTTP {response_dict['status_code']}"
        if not response_dict['body']:
            return False, "Empty response body"
        try:
            json.loads(response_dict['body'])
            return True, None
        except json.JSONDecodeError as e:
            return False, f"Invalid JSON: {str(e)}"
