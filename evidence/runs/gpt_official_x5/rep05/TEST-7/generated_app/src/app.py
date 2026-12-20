import threading
import tkinter as tk
import json
import traceback

from api_client import fetch_api_data
from database import init_db, store_api_data, retrieve_api_data
from ui import UserInterface


def main() -> None:
    init_db()

    root = tk.Tk()

    def fetch_and_update(url: str) -> None:
        try:
            # Try to get cached data first
            cached = retrieve_api_data(url)
            if cached is not None:
                # Update UI with cached data in main thread
                root.after(0, lambda: ui.display_data(json.dumps(cached, indent=2)))
            else:
                # Show loading message
                root.after(0, lambda: ui.display_data('Fetching data...'))

            # Fetch fresh data from API
            data = fetch_api_data(url)

            # Store fresh data in DB
            store_api_data(url, data)

            # Update UI with fresh data
            root.after(0, lambda: ui.display_data(json.dumps(data, indent=2)))

        except Exception as e:
            err_msg = f'Failed to fetch or update data:\n{e}\n{traceback.format_exc()}'
            root.after(0, lambda: ui.display_error(err_msg))
        finally:
            root.after(0, lambda: ui.set_fetching_state(False))

    def on_fetch(url: str) -> None:
        fetch_and_update(url)

    ui = UserInterface(root, on_fetch)

    root.mainloop()
