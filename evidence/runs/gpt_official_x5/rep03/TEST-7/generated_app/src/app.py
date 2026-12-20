import json
import threading
import tkinter as tk
from api_client import fetch_api_data
from database import init_db, store_api_data, get_cached_data
from ui import UserInterface


def main():
    init_db()

    root = tk.Tk()

    def refresh_data():
        try:
            data = fetch_api_data()
            data_str = json.dumps(data, indent=2)
            store_api_data(data_str)
            # Update UI in main thread
            root.after(0, lambda: ui.update_display(data_str))
        except Exception as e:
            # On error, try to show cached data or error message
            cached = get_cached_data()
            if cached:
                root.after(0, lambda: ui.update_display(f"Error fetching new data:\n{e}\n\nShowing cached data:\n" + cached))
            else:
                root.after(0, lambda: ui.update_display(f"Error fetching data and no cache available:\n{e}"))

    def on_refresh():
        # Run refresh_data in a separate thread
        threading.Thread(target=refresh_data, daemon=True).start()

    ui = UserInterface(root, on_refresh)

    # On startup, load cached data if available
    cached = get_cached_data()
    if cached:
        ui.update_display(cached)
    else:
        ui.update_display("No cached data available. Please click 'Refresh Data' to fetch.")

    root.mainloop()
