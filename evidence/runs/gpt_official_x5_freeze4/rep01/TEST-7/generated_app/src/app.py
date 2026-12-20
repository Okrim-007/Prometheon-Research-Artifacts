from api_client import fetch_api_data
from database import init_db, store_api_data, retrieve_api_data
from ui import display_data

API_URL = 'https://jsonplaceholder.typicode.com/todos/1'


def main() -> None:
    init_db()
    cached_data = retrieve_api_data(API_URL)
    if cached_data is not None:
        display_data(cached_data)
    else:
        try:
            data = fetch_api_data(API_URL)
            store_api_data(API_URL, data)
            display_data(data)
        except Exception as e:
            print(f'Error fetching API data: {e}')


if __name__ == '__main__':
    main()
