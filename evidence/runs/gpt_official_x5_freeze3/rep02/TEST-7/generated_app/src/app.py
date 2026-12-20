from src.api_client import fetch_api_data
from src.cache import CacheManager
from src.ui import display_data
from src.models import APIData


def main() -> None:
    cache = CacheManager()
    data = fetch_api_data()
    if data is None:
        print("Failed to fetch data from API. Trying to load from cache...")
        # Try to load from cache with a default id 1
        cached_data = cache.retrieve(1)
        if cached_data is None:
            print("No cached data available.")
            cache.close()
            return
        display_data(cached_data)
    else:
        display_data(data)
        cache.store(data)
    cache.close()


if __name__ == "__main__":
    main()
