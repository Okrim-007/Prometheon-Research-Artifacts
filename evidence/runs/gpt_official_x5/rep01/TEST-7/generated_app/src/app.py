from api_client import fetch_api_data
from data_model import APIData, DataStore
from ui import display_data
from datetime import datetime
import sys


def main():
    # Example API details (can be changed as needed)
    api_host = "jsonplaceholder.typicode.com"
    api_path = "/todos/1"

    # Initialize data store
    store = DataStore()

    try:
        # Fetch data from API
        raw_data = fetch_api_data(api_host, api_path)

        # Convert raw data to string for storage
        content_str = str(raw_data)

        # Create APIData instance
        data = APIData(id=raw_data.get('id', 0), content=content_str, timestamp=datetime.utcnow())

        # Save to local cache
        store.save_data(data)

        # Load all cached data
        all_data = store.load_all_data()

        # Display data
        display_data(all_data)

    except Exception as e:
        print(f"Error occurred: {e}", file=sys.stderr)
    finally:
        store.close()


if __name__ == "__main__":
    main()
