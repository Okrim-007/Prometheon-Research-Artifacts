import threading
import traceback
from api_client import fetch_api_data
from database import init_db, store_api_data, get_cached_data
from ui import UserInterface

API_URL = 'https://api.publicapis.org/entries'


def main() -> None:
    init_db()

    ui = UserInterface(on_refresh_callback=lambda: threading.Thread(target=refresh_data, args=(ui,), daemon=True).start())

    # Load cached data initially
    cached = get_cached_data()
    if cached is not None:
        ui.update_display(format_data(cached))
    else:
        # If no cached data, fetch fresh data
        threading.Thread(target=refresh_data, args=(ui,), daemon=True).start()

    ui.run()


def refresh_data(ui: UserInterface) -> None:
    try:
        data = fetch_api_data(API_URL)
        store_api_data(data)
        ui.root.after(0, lambda: ui.update_display(format_data(data)))
    except Exception as e:
        err_msg = f'Error fetching data:\n{traceback.format_exc()}'
        ui.root.after(0, lambda: ui.update_display(err_msg))


def format_data(data: dict) -> str:
    # Format the API data nicely for display
    if not data or 'entries' not in data:
        return 'No data available.'
    lines = []
    for entry in data['entries'][:20]:  # limit to first 20 entries
        lines.append(f"API: {entry.get('API', 'N/A')}")
        lines.append(f"Description: {entry.get('Description', 'N/A')}")
        lines.append(f"Auth: {entry.get('Auth', 'N/A')}")
        lines.append(f"HTTPS: {entry.get('HTTPS', 'N/A')}")
        lines.append(f"Cors: {entry.get('Cors', 'N/A')}")
        lines.append(f"Link: {entry.get('Link', 'N/A')}")
        lines.append('')
    return '\n'.join(lines)


if __name__ == '__main__':
    main()
