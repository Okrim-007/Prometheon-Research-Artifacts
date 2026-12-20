from api_client import fetch_api_data
from database import init_db, store_api_data, retrieve_api_data
from ui import display_data


def main():
    init_db()
    data = retrieve_api_data()
    if data is None:
        try:
            data = fetch_api_data()
            store_api_data(data)
        except Exception as e:
            print(f"Error fetching data from API: {e}")
            data = []
    display_data(data)


if __name__ == "__main__":
    main()
