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
            req.add_header('User-Agent', 'Prometheon/1.0')
            with urllib.request.urlopen(req, timeout=self.timeout) as response:
                status_code = response.status
                data = response.read().decode('utf-8')
                return {
                    'success': True,
                    'status_code': status_code,
                    'data': data,
                    'error': None
                }
        except urllib.error.HTTPError as e:
            return {
                'success': False,
                'status_code': e.code,
                'data': None,
                'error': f'HTTP Error {e.code}: {e.reason}'
            }
        except urllib.error.URLError as e:
            return {
                'success': False,
                'status_code': None,
                'data': None,
                'error': f'URL Error: {e.reason}'
            }
        except Exception as e:
            return {
                'success': False,
                'status_code': None,
                'data': None,
                'error': f'Error: {str(e)}'
            }
    
    def validate_response(self, response_data):
        try:
            json.loads(response_data)
            return True, None
        except json.JSONDecodeError as e:
            return False, f'Invalid JSON: {str(e)}'
        except Exception as e:
            return False, f'Validation error: {str(e)}'

def fetch_data(url, timeout=10):
    client = APIClient(timeout=timeout)
    return client.fetch_data(url)

def validate_response(response_data):
    client = APIClient()
    return client.validate_response(response_data)
