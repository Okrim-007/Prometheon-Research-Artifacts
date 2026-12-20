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
            req.add_header('User-Agent', 'APIFetcher/1.0')
            with urllib.request.urlopen(req, timeout=self.timeout) as response:
                data = response.read().decode('utf-8')
                return self.validate_response(data)
        except urllib.error.URLError as e:
            return {'error': f'URL Error: {str(e)}'}
        except urllib.error.HTTPError as e:
            return {'error': f'HTTP Error {e.code}: {e.reason}'}
        except Exception as e:
            return {'error': f'Request failed: {str(e)}'}
    
    def validate_response(self, data):
        try:
            parsed = json.loads(data)
            return {'success': True, 'data': parsed}
        except json.JSONDecodeError as e:
            return {'error': f'Invalid JSON: {str(e)}'}
