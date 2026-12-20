from src.api_client import fetch_api_data
from src.database import init_db, store_api_data, get_api_data, store_user_settings, get_user_settings
from src.ui import run_ui
from src.models import APIData, UserSettings

API_URL = 'https://jsonplaceholder.typicode.com/todos/1'


def main() -> None:
    init_db()

    # Fetch data from API
    try:
        raw_data = fetch_api_data(API_URL)
    except Exception as e:
        print(f"Failed to fetch API data: {e}")
        raw_data = None

    if raw_data is not None:
        import json
        data_json = json.dumps(raw_data)
        api_data = APIData(data_json)
        store_api_data(api_data)
    else:
        api_data = get_api_data()

    # Load user settings or create default
    user_settings = get_user_settings()
    if not user_settings.settings:
        user_settings = UserSettings({'theme': 'light', 'refresh_interval': '60'})
        store_user_settings(user_settings)

    # Run UI
    run_ui(api_data, user_settings)


if __name__ == "__main__":
    main()
