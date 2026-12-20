import tkinter as tk
from tkinter import messagebox, ttk
from typing import List, Dict, Any
import threading
import queue

import database
import api_client


def run_gui():
    root = tk.Tk()
    root.title("API Data Viewer")
    root.geometry("700x500")

    frame = ttk.Frame(root, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    tree = ttk.Treeview(frame, columns=("userId", "title"), show="headings")
    tree.heading("userId", text="User ID")
    tree.heading("title", text="Title")
    tree.column("userId", width=80, anchor=tk.CENTER)
    tree.column("title", width=580, anchor=tk.W)
    tree.pack(fill=tk.BOTH, expand=True, side=tk.TOP)

    scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    status_var = tk.StringVar(value="Ready")
    status_label = ttk.Label(root, textvariable=status_var, relief=tk.SUNKEN, anchor=tk.W)
    status_label.pack(fill=tk.X, side=tk.BOTTOM)

    def load_data_from_db():
        status_var.set("Loading cached data...")
        data = database.retrieve_api_data()
        update_tree(data)
        status_var.set(f"Loaded {len(data)} items from cache.")

    def update_tree(data: List[Dict[str, Any]]) -> None:
        tree.delete(*tree.get_children())
        for item in data:
            tree.insert("", tk.END, values=(item["userId"], item["title"]))

    def fetch_and_store():
        status_var.set("Fetching data from API...")
        try:
            data = api_client.fetch_api_data()
            database.store_api_data(data)
            update_tree(data)
            status_var.set(f"Fetched and cached {len(data)} items.")
        except Exception as e:
            status_var.set("Error fetching data.")
            messagebox.showerror("Error", f"Failed to fetch data from API:\n{e}")

    def on_refresh():
        # Run fetch_and_store in a thread to avoid blocking GUI
        threading.Thread(target=fetch_and_store, daemon=True).start()

    refresh_button = ttk.Button(root, text="Refresh Data", command=on_refresh)
    refresh_button.pack(pady=5)

    # Initialize DB and load cached data
    database.init_db()
    load_data_from_db()

    root.mainloop()
