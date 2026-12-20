import tkinter as tk
from tkinter import ttk, messagebox
from src.api_client import fetch_api_data
from src.database import store_api_data, retrieve_api_data


def run_ui():
    root = tk.Tk()
    root.title("API Data Viewer")
    root.geometry("700x500")

    frame = ttk.Frame(root, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    # Treeview to display posts
    columns = ("id", "userId", "title")
    tree = ttk.Treeview(frame, columns=columns, show="headings")
    tree.heading("id", text="ID")
    tree.heading("userId", text="User ID")
    tree.heading("title", text="Title")
    tree.column("id", width=50, anchor=tk.CENTER)
    tree.column("userId", width=70, anchor=tk.CENTER)
    tree.column("title", width=500, anchor=tk.W)
    tree.pack(fill=tk.BOTH, expand=True, side=tk.TOP)

    # Text widget to show body of selected post
    body_label = ttk.Label(frame, text="Post Body:")
    body_label.pack(anchor=tk.W, pady=(10, 0))
    body_text = tk.Text(frame, height=8, wrap=tk.WORD)
    body_text.pack(fill=tk.BOTH, expand=False, side=tk.TOP)
    body_text.config(state=tk.DISABLED)

    def load_data_to_tree():
        tree.delete(*tree.get_children())
        data = retrieve_api_data()
        for item in data:
            tree.insert("", tk.END, values=(item['id'], item['userId'], item['title']), tags=(str(item['id']),))

    def on_fetch_click():
        fetch_button.config(state=tk.DISABLED)
        try:
            data = fetch_api_data()
            store_api_data(data)
            load_data_to_tree()
            messagebox.showinfo("Success", f"Fetched and stored {len(data)} posts.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch data: {e}")
        finally:
            fetch_button.config(state=tk.NORMAL)

    def on_tree_select(event):
        selected = tree.selection()
        if not selected:
            return
        item_id = tree.item(selected[0])['values'][0]
        data = retrieve_api_data()
        body_text.config(state=tk.NORMAL)
        body_text.delete(1.0, tk.END)
        for item in data:
            if item['id'] == item_id:
                body_text.insert(tk.END, item['body'])
                break
        body_text.config(state=tk.DISABLED)

    fetch_button = ttk.Button(frame, text="Fetch Data", command=on_fetch_click)
    fetch_button.pack(pady=10, side=tk.BOTTOM)

    tree.bind("<<TreeviewSelect>>", on_tree_select)

    # Load cached data on start
    load_data_to_tree()

    root.mainloop()
