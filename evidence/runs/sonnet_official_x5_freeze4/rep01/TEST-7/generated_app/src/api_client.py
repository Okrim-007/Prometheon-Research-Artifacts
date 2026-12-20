import urllib.request
import urllib.error
import json


class ApiClient:
    """Handles HTTP communication with REST API endpoints using urllib."""
    
    def __init__(self, base_url=None, timeout=10):
        self.base_url = base_url
        self.timeout = timeout
        self.headers = {
            'User-Agent': 'Python-ApiClient/1.0',
            'Accept': 'application/json'
        }
    
    def get(self, url, headers=None):
        """Perform HTTP GET request and return parsed JSON response.
        
        Args:
            url: Full URL or path (if base_url is set)
            headers: Optional dict of additional headers
            
        Returns:
            Parsed JSON response as dict or list
            
        Raises:
            urllib.error.URLError: Network or connection errors
            urllib.error.HTTPError: HTTP protocol errors
            json.JSONDecodeError: Invalid JSON response
        """
        if self.base_url and not url.startswith('http'):
            url = self.base_url.rstrip('/') + '/' + url.lstrip('/')
        
        request_headers = self.headers.copy()
        if headers:
            request_headers.update(headers)
        
        request = urllib.request.Request(url, headers=request_headers)
        
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            data = response.read()
            return json.loads(data.decode('utf-8'))
