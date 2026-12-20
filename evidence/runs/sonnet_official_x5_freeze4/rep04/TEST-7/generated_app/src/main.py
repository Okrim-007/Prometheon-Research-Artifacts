import sys
import urllib.error
import json
from src.api_client import ApiClient
from src.data_display import DataDisplay


def main():
    """Application entry point orchestrating fetch and display flow."""
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <url>")
        sys.exit(1)
    
    url = sys.argv[1]
    
    api_client = ApiClient(timeout=10)
    display = DataDisplay()
    
    try:
        data = api_client.fetch(url)
        display.display(data)
        return 0
    except urllib.error.HTTPError as e:
        display.display_error(f"HTTP error {e.code}: {e.reason}")
        return 1
    except urllib.error.URLError as e:
        display.display_error(f"Network error: {e.reason}")
        return 1
    except json.JSONDecodeError as e:
        display.display_error(f"Invalid JSON response: {e.msg}")
        return 1
    except Exception as e:
        display.display_error(f"Unexpected error: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
