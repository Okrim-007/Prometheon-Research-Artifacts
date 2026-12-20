import tkinter as tk
from tkinter import ttk, messagebox


def run_ui(data, on_refresh):
    """Run the Tkinter UI to display data and handle user interactions.

    Args:
        data (list of dict): List of posts to display
        on_refresh (callable): Callback to invoke when user requests data refresh
    """
    root = tk.Tk()
    root.title("API Data Viewer")
    root.geometry("700x500")

    frame = ttk.Frame(root, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    # Treeview for displaying posts
    columns = ("id", "userId", "title", "body")
    tree = ttk.Treeview(frame, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col.capitalize())
        tree.column(col, anchor=tk.W, width=100 if col != "body" else 300)
    tree.pack(fill=tk.BOTH, expand=True, side=tk.TOP)

    # Scrollbar
    scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def populate_tree(data_list):
        tree.delete(*tree.get_children())
        for item in data_list:
            tree.insert("", tk.END, values=(item["id"], item["userId"], item["title"], item["body"]))

    populate_tree(data)

    def refresh_clicked():
        try:
            on_refresh()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to refresh data:\n{e}")

    refresh_button = ttk.Button(frame, text="Refresh Data", command=refresh_clicked)
    refresh_button.pack(side=tk.BOTTOM, pady=10)

    # Provide a method to update data from outside
    def update_data(new_data):
        populate_tree(new_data)

    root.update_data = update_data

    root.mainloop()
