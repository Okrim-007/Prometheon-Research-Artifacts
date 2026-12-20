import threading
from api_client import fetch_api_data
from database import init_db, store_api_data, retrieve_api_data
from ui import run_ui


def main():
    init_db()

    def fetch_callback(cached_only=False):
        if cached_only:
            return retrieve_api_data()
        # Try to fetch fresh data
        try:
            data = fetch_api_data()
            store_api_data(data)
            return data
        except Exception:
            # On failure, fallback to cache
            return retrieve_api_data()

    run_ui(fetch_callback)


if __name__ == "__main__":
    main()
