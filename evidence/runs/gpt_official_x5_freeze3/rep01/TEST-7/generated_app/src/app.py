from datetime import datetime
from src.api_client import fetch_api_data
from src.data_model import APIData, DataStore
from src.ui import display_data


API_URL = "https://jsonplaceholder.typicode.com/posts"  # Example public API


def main() -> None:
    # Initialize data store with SQLite caching enabled
    store = DataStore(use_sqlite=True)

    try:
        # Fetch data from API
        raw_data = fetch_api_data(API_URL)

        # Parse and store data
        for item in raw_data:
            # Expecting each item to have 'id' and 'body' or 'title' as content
            id_ = item.get('id')
            content = item.get('body') or item.get('title') or str(item)
            timestamp = datetime.utcnow()
            api_data = APIData(id=id_, content=content, timestamp=timestamp)
            store.add(api_data)

        # Retrieve all stored data
        all_data = store.get_all()

        # Display data
        display_data(all_data)

    finally:
        store.close()


if __name__ == "__main__":
    main()
