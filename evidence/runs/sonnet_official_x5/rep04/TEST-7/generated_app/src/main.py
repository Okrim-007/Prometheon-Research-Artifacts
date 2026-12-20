import sys
from src.api_client import ApiClient
from src.data_display import DataDisplay
import urllib.error
import json


def main():
    """Application entry point orchestrating API fetch and display workflow."""
    
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <url>")
        print("Example: python -m src.main https://api.github.com/users/github")
        sys.exit(1)
    
    url = sys.argv[1]
    
    client = ApiClient(timeout=15)
    display = DataDisplay(indent=2)
    
    try:
        print(f"Fetching data from: {url}")
        data = client.get(url)
        print("\nResponse:")
        display.display(data)
        
    except urllib.error.HTTPError as e:
        display.display_error(f"HTTP error {e.code}: {e.reason}")
        sys.exit(1)
        
    except urllib.error.URLError as e:
        display.display_error(f"Network error: {e.reason}")
        sys.exit(1)
        
    except json.JSONDecodeError as e:
        display.display_error(f"Invalid JSON response: {e.msg}")
        sys.exit(1)
        
    except Exception as e:
        display.display_error(f"Unexpected error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
