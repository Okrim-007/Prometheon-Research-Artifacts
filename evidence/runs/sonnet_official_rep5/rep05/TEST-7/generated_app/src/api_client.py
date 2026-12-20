import urllib.request
import urllib.error
import json


class ApiClient:
    """Handles HTTP communication with REST API endpoints."""
    
    def __init__(self, base_url="https://jsonplaceholder.typicode.com", timeout=10):
        self.base_url = base_url
        self.timeout = timeout
        self.headers = {
            'User-Agent': 'Prometheon-ApiClient/1.0',
            'Accept': 'application/json'
        }
    
    def fetch(self, endpoint):
        """Fetch data from the specified endpoint.
        
        Args:
            endpoint: API endpoint path (e.g., '/posts/1')
            
        Returns:
            Parsed JSON response as Python dict/list
            
        Raises:
            urllib.error.URLError: Network or connection errors
            urllib.error.HTTPError: HTTP protocol errors
            json.JSONDecodeError: Invalid JSON response
        """
        url = f"{self.base_url}{endpoint}"
        request = urllib.request.Request(url, headers=self.headers)
        
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            data = response.read()
            return json.loads(data.decode('utf-8'))
