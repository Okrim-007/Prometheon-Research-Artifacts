from typing import Optional
from src.models import APIData, UserSettings


def run_ui(api_data: Optional[APIData], user_settings: UserSettings) -> None:
    print("=== User Settings ===")
    for key, value in user_settings.settings.items():
        print(f"{key}: {value}")
    print()

    print("=== API Data ===")
    if api_data is None:
        print("No API data available.")
    else:
        print(api_data.data_json)

    print()
    print("UI run complete.")
