import threading
import tkinter as tk

from api_client import fetch_api_data
from database import init_db, store_api_data, retrieve_api_data
from ui import run_ui


def main():
    init_db()

    # Load cached data initially
    cached_data = retrieve_api_data()

    # We need a way to update the UI from the refresh thread
    # We'll run the UI in the main thread and use a thread-safe queue or direct calls

    # Create a container for the UI root to access update_data
    ui_root_container = {}

    def on_refresh():
        def worker():
            try:
                fresh_data = fetch_api_data()
                store_api_data(fresh_data)
                # Update UI in main thread
                def update_ui():
                    if 'root' in ui_root_container:
                        ui_root_container['root'].update_data(fresh_data)
                # Schedule update_ui in main thread
                ui_root_container['root'].after(0, update_ui)
            except Exception as e:
                # Show error in UI thread
                def show_error():
                    tk.messagebox.showerror("Error", f"Failed to fetch data:\n{e}")
                ui_root_container['root'].after(0, show_error)

        threading.Thread(target=worker, daemon=True).start()

    # Run UI with cached data
    def run():
        # Patch run_ui to store root in container
        import tkinter as tk
        root = tk.Tk()
        root.destroy()  # We just want a root to store
        ui_root_container['root'] = None

        # We will monkey patch run_ui to capture root
        # Instead, we modify run_ui to assign root to container

    # Instead of monkey patching, we modify run_ui to assign root to container
    # So we create a wrapper here

    def run_ui_wrapper(data, on_refresh_cb):
        import ui
        # Patch ui.run_ui to assign root to container
        # We redefine run_ui here
        root = tk.Tk()
        root.title("API Data Viewer")
        root.geometry("700x500")

        frame = tk.ttk.Frame(root, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)

        columns = ("id", "userId", "title", "body")
        tree = tk.ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col.capitalize())
            tree.column(col, anchor=tk.W, width=100 if col != "body" else 300)
        tree.pack(fill=tk.BOTH, expand=True, side=tk.TOP)

        scrollbar = tk.ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        def populate_tree(data_list):
            tree.delete(*tree.get_children())
            for item in data_list:
                tree.insert("", tk.END, values=(item["id"], item["userId"], item["title"], item["body"]))

        populate_tree(data)

        def refresh_clicked():
            try:
                on_refresh_cb()
            except Exception as e:
                tk.messagebox.showerror("Error", f"Failed to refresh data:\n{e}")

        refresh_button = tk.ttk.Button(frame, text="Refresh Data", command=refresh_clicked)
        refresh_button.pack(side=tk.BOTTOM, pady=10)

        def update_data(new_data):
            populate_tree(new_data)

        root.update_data = update_data
        ui_root_container['root'] = root

        root.mainloop()

    run_ui_wrapper(cached_data, on_refresh)
