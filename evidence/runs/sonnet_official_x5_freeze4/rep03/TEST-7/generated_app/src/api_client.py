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
    
    def get(self, url=None, additional_headers=None):
        """Perform HTTP GET request and return parsed JSON response.
        
        Args:
            url: Full URL to request. If None, uses self.base_url
            additional_headers: Optional dict of additional headers
            
        Returns:
            Parsed JSON response as dict or list
            
        Raises:
            urllib.error.URLError: Network errors
            urllib.error.HTTPError: HTTP errors
            json.JSONDecodeError: Invalid JSON response
        """
        target_url = url if url else self.base_url
        if not target_url:
            raise ValueError("No URL provided")
        
        headers = self.headers.copy()
        if additional_headers:
            headers.update(additional_headers)
        
        request = urllib.request.Request(target_url, headers=headers)
        
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            data = response.read()
            return json.loads(data.decode('utf-8'))
