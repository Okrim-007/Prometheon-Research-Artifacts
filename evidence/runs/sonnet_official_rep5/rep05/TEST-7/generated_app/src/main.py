import sys
from src.api_client import ApiClient
from src.data_display import DataDisplay
import urllib.error
import json


def main():
    """Application entry point."""
    try:
        # Initialize API client
        client = ApiClient()
        display = DataDisplay()
        
        # Fetch sample data from JSONPlaceholder API
        print("Fetching data from API...")
        
        # Fetch a single post
        post = client.fetch("/posts/1")
        display.print_data(post, "Post #1")
        
        # Fetch multiple posts
        posts = client.fetch("/posts?_limit=3")
        display.print_data(posts, "First 3 Posts")
        
        print("Data fetch completed successfully.")
        return 0
        
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}", file=sys.stderr)
        return 1
        
    except urllib.error.URLError as e:
        print(f"Network Error: {e.reason}", file=sys.stderr)
        return 1
        
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error: {e.msg}", file=sys.stderr)
        return 1
        
    except Exception as e:
        print(f"Unexpected Error: {type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
