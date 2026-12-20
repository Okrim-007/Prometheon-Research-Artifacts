import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Dict, Any


def run_ui(data: List[Dict[str, Any]], refresh_callback) -> None:
    """Run the Tkinter GUI to display data and handle user interactions."""
    root = tk.Tk()
    root.title("API Data Viewer")
    root.geometry("700x500")

    # Frame for buttons
    button_frame = ttk.Frame(root)
    button_frame.pack(fill=tk.X, padx=10, pady=5)

    def on_refresh():
        try:
            refresh_callback()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to refresh data:\n{e}")

    refresh_button = ttk.Button(button_frame, text="Refresh Data", command=on_refresh)
    refresh_button.pack(side=tk.LEFT)

    # Treeview for displaying posts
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

    def populate_treeview(data: List[Dict[str, Any]]) -> None:
        tree.delete(*tree.get_children())
        for item in data:
            tree.insert("", tk.END, values=(item["id"], item["userId"], item["title"], item["body"]))

    populate_treeview(data)

    # Expose a method to update data from outside
    def update_data(new_data: List[Dict[str, Any]]) -> None:
        populate_treeview(new_data)

    # Attach update_data to root for external access
    root.update_data = update_data

    root.mainloop()
