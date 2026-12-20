import sys
from src.api_client import ApiClient
from src.data_display import DataDisplay
import urllib.error
import json


# Default API endpoint - can be overridden via command line
DEFAULT_API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_and_display(url):
    """Fetch data from API and display it.
    
    Args:
        url: API endpoint URL
        
    Returns:
        True if successful, False otherwise
    """
    display = DataDisplay(indent=2)
    client = ApiClient(base_url=url, timeout=15)
    
    try:
        display.display_info(f"Fetching data from: {url}")
        data = client.get()
        display.display(data, title="API Response")
        return True
        
    except urllib.error.HTTPError as e:
        display.display_error(f"HTTP Error {e.code}: {e.reason}")
        return False
        
    except urllib.error.URLError as e:
        display.display_error(f"Network Error: {e.reason}")
        return False
        
    except json.JSONDecodeError as e:
        display.display_error(f"Invalid JSON response: {e.msg}")
        return False
        
    except ValueError as e:
        display.display_error(f"Configuration Error: {str(e)}")
        return False
        
    except Exception as e:
        display.display_error(f"Unexpected Error: {str(e)}")
        return False


def main():
    """Main entry point for the application."""
    display = DataDisplay()
    
    # Get URL from command line or use default
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = DEFAULT_API_URL
        display.display_info(f"No URL provided, using default: {DEFAULT_API_URL}")
        display.display_info("Usage: python -m src.main [URL]")
    
    # Fetch and display data
    success = fetch_and_display(url)
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
