import sys
from src.api_client import ApiClient
from src.data_display import DataDisplay
import urllib.error
import json


def fetch_and_display(url):
    """Fetch data from API and display it.
    
    Args:
        url: API endpoint URL
        
    Returns:
        0 on success, 1 on error
    """
    client = ApiClient(timeout=15)
    display = DataDisplay(indent=2)
    
    try:
        display.display_success(f"Fetching data from: {url}")
        data = client.get(url)
        display.display(data, title="API Response")
        return 0
        
    except urllib.error.HTTPError as e:
        display.display_error(f"HTTP Error {e.code}: {e.reason}")
        return 1
        
    except urllib.error.URLError as e:
        display.display_error(f"Network Error: {e.reason}")
        return 1
        
    except json.JSONDecodeError as e:
        display.display_error(f"Invalid JSON response: {e.msg}")
        return 1
        
    except Exception as e:
        display.display_error(f"Unexpected error: {str(e)}")
        return 1


def main():
    """Application entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <api_url>")
        print("Example: python -m src.main https://jsonplaceholder.typicode.com/posts/1")
        return 1
    
    url = sys.argv[1]
    return fetch_and_display(url)


if __name__ == "__main__":
    sys.exit(main())
