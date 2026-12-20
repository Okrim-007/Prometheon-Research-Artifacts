"""HTTP client for fetching data from REST API endpoints."""

import urllib.request
import urllib.error
import json


class ApiClient:
    """Simple HTTP client for REST API calls."""
    
    def __init__(self, timeout=10):
        """Initialize the API client.
        
        Args:
            timeout: Request timeout in seconds (default: 10)
        """
        self.timeout = timeout
    
    def fetch(self, url):
        """Fetch JSON data from the specified URL.
        
        Args:
            url: The API endpoint URL
            
        Returns:
            Parsed JSON data as Python dict/list
            
        Raises:
            urllib.error.URLError: Network or connection errors
            json.JSONDecodeError: Invalid JSON response
            ValueError: Invalid URL or response
        """
        if not url:
            raise ValueError("URL cannot be empty")
        
        try:
            # Create request with timeout
            request = urllib.request.Request(
                url,
                headers={
                    'User-Agent': 'Prometheon-ApiClient/1.0',
                    'Accept': 'application/json'
                }
            )
            
            # Perform HTTP request
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                # Read response body
                body = response.read().decode('utf-8')
                
                # Parse JSON
                data = json.loads(body)
                
                return data
                
        except urllib.error.HTTPError as e:
            raise urllib.error.URLError(f"HTTP {e.code}: {e.reason}")
        except urllib.error.URLError as e:
            raise urllib.error.URLError(f"Network error: {e.reason}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"Invalid JSON response: {e.msg}", e.doc, e.pos)
