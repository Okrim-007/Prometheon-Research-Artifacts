import threading
import tkinter as tk
from api_client import fetch_api_data
from database import init_db, store_api_data, retrieve_api_data
from ui import run_ui


def main():
    init_db()

    # Load cached data initially
    cached_data = retrieve_api_data()

    # We need a way to refresh data and update UI
    # Because Tkinter mainloop blocks, we run UI in main thread and do fetch in background thread

    # Container to hold the root window reference
    root_container = {}

    def refresh_data():
        def worker():
            try:
                fresh_data = fetch_api_data()
                store_api_data(fresh_data)
                # Update UI in main thread
                root = root_container.get("root")
                if root:
                    root.after(0, lambda: root.update_data(fresh_data))
            except Exception as e:
                # Could log or handle error here
                pass

        threading.Thread(target=worker, daemon=True).start()

    # Run UI with cached data
    # We patch run_ui to capture root window
    def patched_run_ui(data, refresh_callback):
        # We create a subclass of Tk to capture root
        class RootTk(tk.Tk):
            def __init__(self):
                super().__init__()

        root = RootTk()
        root_container["root"] = root

        # Setup UI elements same as ui.run_ui but adapted here
        root.title("API Data Viewer")
        root.geometry("700x500")

        import tkinter.ttk as ttk
        from tkinter import messagebox

        button_frame = ttk.Frame(root)
        button_frame.pack(fill=tk.X, padx=10, pady=5)

        def on_refresh():
            try:
                refresh_callback()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to refresh data:\n{e}")

        refresh_button = ttk.Button(button_frame, text="Refresh Data", command=on_refresh)
        refresh_button.pack(side=tk.LEFT)

        columns = ("id", "userId", "title", "body")
        tree = ttk.Treeview(root, columns=columns, show="headings")
        tree.heading("id", text="ID")
        tree.heading("userId", text="User ID")
        tree.heading("title", text="Title")
        tree.heading("body", text="Body")

        tree.column("id", width=50, anchor=tk.CENTER)
        tree.column("userId", width=70, anchor=tk.CENTER)
        tree.column("title", width=200, anchor=tk.W)
        tree.column("body", width=350, anchor=tk.W)

        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        def populate_treeview(data):
            tree.delete(*tree.get_children())
            for item in data:
                tree.insert("", tk.END, values=(item["id"], item["userId"], item["title"], item["body"]))

        populate_treeview(data)

        def update_data(new_data):
            populate_treeview(new_data)

        root.update_data = update_data

        root.mainloop()

    patched_run_ui(cached_data, refresh_data)


if __name__ == "__main__":
    main()
