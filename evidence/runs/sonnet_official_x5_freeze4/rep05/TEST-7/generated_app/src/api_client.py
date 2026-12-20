import urllib.request
import urllib.error
import json


class ApiClient:
    """Handles HTTP communication with REST API endpoints using urllib."""
    
    def __init__(self, timeout=10):
        self.timeout = timeout
        self.headers = {
            'User-Agent': 'Python-ApiClient/1.0',
            'Accept': 'application/json'
        }
    
    def get(self, url):
        """Perform HTTP GET request and return parsed JSON response.
        
        Args:
            url: The URL to fetch
            
        Returns:
            Parsed JSON data as dict or list
            
        Raises:
            urllib.error.URLError: Network or connection errors
            urllib.error.HTTPError: HTTP protocol errors
            json.JSONDecodeError: Invalid JSON response
        """
        request = urllib.request.Request(url, headers=self.headers)
        
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            data = response.read().decode('utf-8')
            return json.loads(data)
