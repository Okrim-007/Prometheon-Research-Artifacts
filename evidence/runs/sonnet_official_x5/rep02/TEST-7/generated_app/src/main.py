#!/usr/bin/env python3
"""Entry point and orchestration for fetching API data and displaying results."""

import sys
from api_client import ApiClient
from data_display import DataDisplay


def main():
    """Main orchestration function."""
    # Default API endpoint - JSONPlaceholder for demonstration
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    
    # Allow URL override from command line
    if len(sys.argv) > 1:
        api_url = sys.argv[1]
    
    print(f"Fetching data from: {api_url}")
    print("-" * 60)
    
    # Initialize client and display
    client = ApiClient(timeout=10)
    display = DataDisplay()
    
    try:
        # Fetch data from API
        data = client.fetch(api_url)
        
        # Display results
        display.show(data)
        
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
