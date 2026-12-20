import urllib.request
import urllib.error
import json


class ApiClient:
    """Handles HTTP requests to external API endpoints using urllib."""
    
    def __init__(self, timeout=10):
        self.timeout = timeout
    
    def fetch(self, url):
        """Fetch data from the given URL and return parsed JSON.
        
        Args:
            url: The URL to fetch data from
            
        Returns:
            Parsed JSON data as Python dict/list
            
        Raises:
            urllib.error.URLError: On network errors
            json.JSONDecodeError: On invalid JSON response
        """
        request = urllib.request.Request(url)
        request.add_header('User-Agent', 'Prometheon-ApiClient/1.0')
        
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            data = response.read().decode('utf-8')
            return json.loads(data)
