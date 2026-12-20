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
        print(f"Fetching data from: {url}")
        data = client.get()
        
        display.display_summary(data)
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
        display.display_error(f"Unexpected Error: {type(e).__name__}: {str(e)}")
        return False


def main():
    """Main entry point for the application."""
    # Get URL from command line or use default
    if len(sys.argv) > 1:
        api_url = sys.argv[1]
    else:
        api_url = DEFAULT_API_URL
    
    print("API Data Fetcher")
    print("=" * 60)
    
    success = fetch_and_display(api_url)
    
    if success:
        print("\nOperation completed successfully.")
        sys.exit(0)
    else:
        print("\nOperation failed. Please check the error message above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
