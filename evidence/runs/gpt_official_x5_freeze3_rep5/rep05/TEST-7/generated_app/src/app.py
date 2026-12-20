import threading
import time
from api_client import fetch_api_data
from database import init_db, save_api_data, load_api_data, save_user_settings, load_user_settings
from ui import run_app


class AppController:
    def __init__(self):
        init_db()
        self.settings = load_user_settings()
        self.refresh_interval = int(self.settings.get('refresh_interval', '300'))  # default 5 minutes
        self.data, self.fetched_at = load_api_data()
        self.ui = None
        self.root = None
        self._stop_event = threading.Event()

    def refresh_data(self):
        data = fetch_api_data()
        save_api_data(data)
        self.data = data
        self.fetched_at = None
        # Reload to get timestamp
        _, fetched_at = load_api_data()
        self.fetched_at = fetched_at
        if self.ui:
            self.ui.update_data_display(self.data, self.fetched_at)

    def start_periodic_refresh(self):
        def periodic():
            while not self._stop_event.is_set():
                try:
                    self.refresh_data()
                except Exception:
                    pass  # ignore errors in background
                time.sleep(self.refresh_interval)

        threading.Thread(target=periodic, daemon=True).start()

    def stop(self):
        self._stop_event.set()


def main():
    controller = AppController()

    def refresh_callback():
        controller.refresh_data()

    root, ui = run_app(refresh_callback, controller.data, controller.fetched_at)
    controller.ui = ui
    controller.root = root

    controller.start_periodic_refresh()

    root.protocol("WM_DELETE_WINDOW", lambda: (controller.stop(), root.destroy()))
    root.mainloop()


if __name__ == "__main__":
    main()
