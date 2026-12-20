import sys
from src.api_client import ApiClient
from src.data_display import DataDisplay
import urllib.error
import json


def fetch_and_display(url):
    """Fetch data from API and display it.
    
    Args:
        url: The API endpoint URL
        
    Returns:
        0 on success, 1 on error
    """
    client = ApiClient(timeout=15)
    display = DataDisplay()
    
    try:
        print(f"Fetching data from: {url}")
        print("-" * 60)
        
        data = client.get(url)
        
        print("\nData Summary:")
        display.print_summary(data)
        
        print("\nFull Response:")
        display.print_json(data)
        
        return 0
        
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.reason}", file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(f"Network Error: {e.reason}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as e:
        print(f"JSON Parse Error: {e.msg} at line {e.lineno}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected Error: {type(e).__name__}: {e}", file=sys.stderr)
        return 1


def main():
    """Application entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <API_URL>")
        print("Example: python -m src.main https://jsonplaceholder.typicode.com/posts/1")
        return 1
    
    url = sys.argv[1]
    return fetch_and_display(url)


if __name__ == "__main__":
    sys.exit(main())
